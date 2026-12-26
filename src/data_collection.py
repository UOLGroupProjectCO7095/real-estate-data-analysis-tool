# ==============================================================================
# File: src/data_collection.py
# Purpose: Implements Member 1 data collection hooks compatible with Member 2 (data_cleaning.py)
#          and Member 4 (Property schema), integrating Sprint 01 (US1-US3) and
#          Sprint 02 (US1: Price Extraction, US2: Location Extraction, US3: Spec Extraction).
# ==============================================================================

"""Data Collection Module (Member 1 - Data Collection)."""

# --- Imports ---
from __future__ import annotations

import csv
from dataclasses import dataclass, field
from datetime import datetime, timezone
import gzip
from html.parser import HTMLParser
from http.client import HTTPException
import json
from pathlib import Path
import random
import re
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlparse
from urllib.request import Request, urlopen

from src.csv_importer import (
    CsvImportResult,
    check_required_columns,
    import_csv_file,
    read_properties_from_csv,
)
from src.data_sources import (
    DataSource,
    DataSourceManager,
    SourceType,
    validate_reliability_score,
)
from src.exceptions import DataSourceError
from src.file_storage import (
    DATA_DIR,
    DEFAULT_PROPERTIES_CSV_PATH,
    OPTIONAL_PROPERTY_CSV_FIELDS,
    PROJECT_ROOT,
    PROPERTY_CSV_FIELDS,
    append_properties_csv,
    load_properties_csv,
)
from src.location_extractor import (
    LocationExtractionResult,
    extract_and_store_locations,
    extract_location_details,
    identify_location_info,
)
from src.price_extractor import (
    PriceExtractionResult,
    extract_and_store_prices,
    extract_property_price,
    format_extracted_price,
    identify_price_info,
)
from src.specification_extractor import (
    SpecificationExtractionResult,
    extract_and_store_specifications,
    extract_specification_details,
    format_room_count,
)

# --- Automated Collection Models & Constants (User Story 3) ---
# Field aliases accepted when automatically extracting records from API, MLS, JSON, or HTML sources.
_FIELD_ALIASES: dict[str, tuple[str, ...]] = {
    "property_id": ("property_id", "id", "listing_id", "prop_id", "identifier"),
    "property_type": ("property_type", "type", "category", "propertytype"),
    "location": ("location", "address", "city", "area", "streetaddress"),
    "price": ("price", "rent", "amount", "asking_price"),
    "bedrooms": ("bedrooms", "beds", "numberofbedrooms", "rooms"),
    "bathrooms": ("bathrooms", "baths", "numberofbathroomstotal"),
    "listing_url": ("listing_url", "url", "link", "href"),
}

# Optional floor-area aliases shared with Member 2 (Data Processing) & Member 3 (Analytics US-02).
# Kept separate from location's "area" alias so neighbourhood names are never misparsed as sqm.
_AREA_FIELD_ALIASES: dict[str, tuple[str, ...]] = {
    "area_sqm": ("area_sqm", "size_sqm", "sqm", "floorarea", "internal_area", "floor_area"),
    "floor_area": ("floor_area", "floorarea", "area_sqm", "size_sqm", "sqm", "internal_area"),
}


# Per-source outcome recorded during an automated collection run.
@dataclass
class SourceCollectionStatus:
    """Tracks extraction and deduplication counts for a single configured source."""

    source_id: str
    source_name: str
    source_type: str
    status: str  # "success", "skipped", or "error"
    extracted_count: int = 0
    new_count: int = 0
    duplicates_skipped: int = 0
    error_message: str = ""


# Aggregate report returned after running automated collection across configured sources.
@dataclass
class CollectionResult:
    """Summary report for User Story 3 automated property data collection."""

    sources_evaluated: int
    sources_processed: int
    sources_succeeded: int
    sources_failed: int
    total_extracted: int
    duplicates_skipped: int
    new_records_collected: int
    records_persisted: int
    target_csv_path: str
    collected_at: str
    source_statuses: list[SourceCollectionStatus] = field(default_factory=list)
    collected_records: list[dict[str, Any]] = field(default_factory=list)


# --- HTML Structured Metadata Extractor ---
# Lightweight stdlib parser extracting JSON-LD scripts, Next.js __NEXT_DATA__, microdata,
# or data-property-* elements from raw HTML pages.
class _PropertyHtmlParser(HTMLParser):
    """Extracts property dictionaries embedded in HTML JSON-LD, SSR JSON scripts, microdata, or data-* tags."""

    _PROPERTY_ITEMTYPES = (
        "residence",
        "apartment",
        "house",
        "singlefamilyresidence",
        "accommodation",
        "product",
        "offer",
        "realestatelisting",
    )

    def __init__(self) -> None:
        super().__init__()
        self._script_kind: str | None = None
        self._script_chunks: list[str] = []
        self._microdata_stack: list[dict[str, Any]] = []
        self._current_itemprop: str | None = None
        self._itemprop_chunks: list[str] = []
        self.json_ld_blocks: list[str] = []
        self.next_data_blocks: list[str] = []
        self.html_records: list[dict[str, Any]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        tag_lower = tag.lower()
        if tag_lower == "script":
            script_type = attr_map.get("type", "").lower()
            script_id = attr_map.get("id", "")
            if "ld+json" in script_type:
                self._script_kind = "ld+json"
                self._script_chunks = []
                return
            if script_id == "__NEXT_DATA__" or "application/json" in script_type:
                self._script_kind = "next_data"
                self._script_chunks = []
                return

        # Support declarative listing elements such as data-property-id="..." data-price="..."
        if "data-property-id" in attr_map or "data-listing-url" in attr_map:
            record: dict[str, Any] = {
                "property_id": attr_map.get("data-property-id", ""),
                "property_type": attr_map.get("data-property-type", ""),
                "location": attr_map.get("data-location", ""),
                "price": attr_map.get("data-price", ""),
                "bedrooms": attr_map.get("data-bedrooms", ""),
                "bathrooms": attr_map.get("data-bathrooms", ""),
                "listing_url": attr_map.get("data-listing-url", ""),
            }
            if attr_map.get("data-area-sqm"):
                record["area_sqm"] = attr_map["data-area-sqm"]
            if attr_map.get("data-floor-area"):
                record["floor_area"] = attr_map["data-floor-area"]
            self.html_records.append(record)

        # Support Schema.org microdata itemscope / itemprop tags in static HTML.
        if "itemscope" in attr_map:
            item_type = attr_map.get("itemtype", "").lower()
            if any(token in item_type for token in self._PROPERTY_ITEMTYPES):
                self._microdata_stack.append({"_depth": 1, "raw": {}})
                return
        if self._microdata_stack:
            self._microdata_stack[-1]["_depth"] += 1
            prop_name = attr_map.get("itemprop", "").strip()
            if prop_name:
                val = attr_map.get("content") or attr_map.get("href") or ""
                if val:
                    self._microdata_stack[-1]["raw"][prop_name] = val
                else:
                    self._current_itemprop = prop_name
                    self._itemprop_chunks = []

    def handle_data(self, data: str) -> None:
        if self._script_kind is not None:
            self._script_chunks.append(data)
        elif self._current_itemprop is not None:
            self._itemprop_chunks.append(data)

    def handle_endtag(self, tag: str) -> None:
        tag_lower = tag.lower()
        if tag_lower == "script" and self._script_kind is not None:
            raw_json = "".join(self._script_chunks).strip()
            if raw_json:
                if self._script_kind == "ld+json":
                    self.json_ld_blocks.append(raw_json)
                else:
                    self.next_data_blocks.append(raw_json)
            self._script_kind = None
            self._script_chunks = []
            return

        if self._current_itemprop is not None and self._microdata_stack:
            text_val = "".join(self._itemprop_chunks).strip()
            if text_val:
                self._microdata_stack[-1]["raw"][self._current_itemprop] = text_val
            self._current_itemprop = None
            self._itemprop_chunks = []

        if self._microdata_stack:
            self._microdata_stack[-1]["_depth"] -= 1
            if self._microdata_stack[-1]["_depth"] <= 0:
                finished = self._microdata_stack.pop()["raw"]
                if finished:
                    self.html_records.append(finished)


# --- Source Filtering & Path Resolution ---
# Returns active sources that meet the minimum reliability threshold for collection.
def get_reliable_sources(
    manager: DataSourceManager | None = None,
    min_reliability: float = 0.5,
    source_type: SourceType | str | None = None,
) -> list[DataSource]:
    """Return active registered data sources meeting the minimum reliability score."""
    validate_reliability_score(min_reliability)
    mgr = manager or DataSourceManager()
    return mgr.list_sources(
        active_only=True,
        source_type=source_type,
        min_reliability=min_reliability,
    )


# Convert local file paths or file:// URIs to Path objects; ignore remote HTTP(S) URLs.
def _resolve_local_file_path(location: str) -> Path | None:
    """Resolve a local path or file:// URI into a Path, or return None for remote URLs."""
    parsed = urlparse(location)
    if parsed.scheme in {"http", "https"}:
        return None
    if parsed.scheme == "file":
        raw_path = unquote(parsed.path)
        if len(raw_path) >= 3 and raw_path[0] == "/" and raw_path[2] == ":":
            raw_path = raw_path[1:]
        candidate = Path(raw_path)
    else:
        candidate = Path(location)

    # Resolve relative Data/... paths against PROJECT_ROOT if CWD differs from repo root.
    if not candidate.is_absolute() and not candidate.exists():
        anchored = PROJECT_ROOT / candidate
        if anchored.exists():
            return anchored
    return candidate


# Backward-compatible alias for earlier CSV-only helper callers.
_resolve_local_csv_path = _resolve_local_file_path


def _normalize_area_text(raw_value: Any) -> str:
    """Extract a clean numeric floor-area string from numbers, JSON-LD dicts, or '72 sqm' text."""
    if raw_value is None:
        return ""
    if isinstance(raw_value, dict):
        raw_value = raw_value.get("value", raw_value.get("area_sqm", ""))
    text = str(raw_value).strip()
    if not text:
        return ""
    match = re.match(r"^([0-9]+(?:[.,][0-9]+)?)\s*(?:sqm|sq\.?\s*m|m2|m²)?$", text, re.IGNORECASE)
    if match:
        return match.group(1).replace(",", "")
    return text


# --- Automatic Record Extraction & Normalization (User Story 3) ---
def _normalize_single_record(raw: dict[str, Any], default_url: str = "") -> dict[str, Any] | None:
    """Map an arbitrary property dict into the canonical 7-field (plus optional area) schema."""
    if not isinstance(raw, dict):
        return None

    lowered: dict[str, Any] = {
        str(k).strip().lstrip("\ufeff").lower(): v for k, v in raw.items() if k is not None
    }

    # Unwrap nested address dict (common in JSON-LD / API responses).
    if isinstance(lowered.get("address"), dict) and "location" not in lowered:
        addr = lowered["address"]
        parts = [
            str(addr.get(part, "")).strip()
            for part in ("streetAddress", "addressLocality", "addressRegion", "postalCode")
            if addr.get(part)
        ]
        if parts:
            lowered["location"] = ", ".join(parts)

    # Unwrap Schema.org JSON-LD offers object/list when top-level price/url are absent.
    offers = lowered.get("offers")
    if isinstance(offers, list) and offers:
        offers = offers[0]
    if isinstance(offers, dict):
        if "price" not in lowered and offers.get("price") not in (None, ""):
            currency = str(offers.get("priceCurrency") or "").strip()
            raw_offer_price = str(offers["price"]).strip()
            lowered["price"] = f"{currency} {raw_offer_price}".strip()
        if "listing_url" not in lowered and "url" not in lowered and offers.get("url"):
            lowered["listing_url"] = offers["url"]

    # Map Schema.org @type when explicit property_type is missing (ignoring generic containers).
    if not lowered.get("property_type") and isinstance(lowered.get("@type"), str):
        schema_type = lowered["@type"].strip()
        if schema_type.lower() not in {"itemlist", "listitem", "webpage", "thing", "organization"}:
            lowered["property_type"] = schema_type

    # Map Schema.org numberOfBedrooms into bedrooms if missing.
    if "numberofbedrooms" in lowered and "bedrooms" not in lowered:
        lowered["bedrooms"] = lowered["numberofbedrooms"]

    # Map JSON-LD floorSize (QuantitativeValue or scalar) into area_sqm if absent.
    if "floorsize" in lowered and "area_sqm" not in lowered:
        lowered["area_sqm"] = _normalize_area_text(lowered["floorsize"])

    # Use title/name/@id as fallback property_id only when identifying fields exist.
    if not any(lowered.get(a) not in (None, "") for a in _FIELD_ALIASES["property_id"]):
        fallback_id = lowered.get("@id") or lowered.get("name") or lowered.get("title")
        if fallback_id not in (None, "") and any(
            lowered.get(k) not in (None, "") for k in ("price", "location", "address", "url")
        ):
            lowered["property_id"] = str(fallback_id).strip()[:48]

    normalized: dict[str, Any] = {}
    for canonical_field, aliases in _FIELD_ALIASES.items():
        value = ""
        for alias in aliases:
            if alias in lowered and lowered[alias] not in (None, ""):
                value = str(lowered[alias]).strip()
                break
        normalized[canonical_field] = value

    # Preserve optional area_sqm / floor_area fields when provided in the source record.
    for area_field, aliases in _AREA_FIELD_ALIASES.items():
        for alias in aliases:
            if alias in lowered:
                normalized[area_field] = _normalize_area_text(lowered[alias])
                break

    # Clean currency symbols, period suffixes, or k/m multipliers from extracted price info.
    if normalized["price"]:
        parsed_price = extract_property_price(normalized["price"])
        if parsed_price is not None:
            normalized["price"] = format_extracted_price(parsed_price)
        else:
            normalized["price"] = re.sub(r"^[£$€]\s*", "", normalized["price"]).replace(",", "")
    else:
        _, detected_raw = identify_price_info(lowered)
        parsed_price = extract_property_price(detected_raw)
        if parsed_price is not None:
            normalized["price"] = format_extracted_price(parsed_price)

    # Identify and format property location details (city, area, postcode) from collected fields.
    if lowered.get("location") not in (None, ""):
        parsed_location = extract_location_details(normalized["location"])
        if parsed_location is not None:
            normalized["location"] = parsed_location.formatted_location
    else:
        _, detected_raw_location = identify_location_info(lowered)
        parsed_location = extract_location_details(detected_raw_location)
        if parsed_location is not None:
            normalized["location"] = parsed_location.formatted_location

    # Identify and normalize bedrooms, bathrooms, and property_type specifications.
    specs = extract_specification_details(lowered)
    if specs.bedrooms is not None:
        normalized["bedrooms"] = format_room_count(specs.bedrooms)
    if specs.bathrooms is not None:
        normalized["bathrooms"] = format_room_count(specs.bathrooms)
    if specs.property_type:
        normalized["property_type"] = specs.property_type

    if not normalized["listing_url"] and default_url.startswith(("http://", "https://")):
        normalized["listing_url"] = default_url

    # Skip completely blank objects that contain no identifying or descriptive property fields.
    if not any(
        normalized[k] for k in ("property_id", "property_type", "location", "price")
    ):
        return None

    return normalized


def _collect_json_candidates(node: Any, depth: int = 0) -> list[dict[str, Any]]:
    """Collect candidate property dicts from nested JSON APIs, @graph, ItemList, or SSR payloads."""
    if depth > 6:
        return []

    if isinstance(node, list):
        items: list[dict[str, Any]] = []
        for entry in node:
            if isinstance(entry, dict):
                entry_type = str(entry.get("@type", "")).strip().lower()
                if entry_type == "listitem" and isinstance(entry.get("item"), dict):
                    items.append(entry["item"])
                elif entry_type == "itemlist" or "@graph" in entry or "itemListElement" in entry:
                    items.extend(_collect_json_candidates(entry, depth + 1))
                else:
                    items.append(entry)
        return items

    if isinstance(node, dict):
        for key in (
            "@graph",
            "itemListElement",
            "properties",
            "listings",
            "records",
            "results",
            "items",
            "data",
        ):
            candidate = node.get(key)
            if isinstance(candidate, list):
                return _collect_json_candidates(candidate, depth + 1)
            if isinstance(candidate, dict):
                nested = _collect_json_candidates(candidate, depth + 1)
                if nested:
                    return nested

        # Traverse Next.js / SSR wrapper containers (props, pageProps, searchResults, etc.).
        for container_key in ("props", "pageProps", "initialState", "searchResults"):
            child = node.get(container_key)
            if isinstance(child, (dict, list)):
                nested = _collect_json_candidates(child, depth + 1)
                if nested:
                    return nested

        if isinstance(node.get("mainEntity"), (dict, list)):
            nested = _collect_json_candidates(node["mainEntity"], depth + 1)
            if nested:
                return nested

        return [node]

    return []


def _extract_from_json_payload(payload: Any, default_url: str = "") -> list[dict[str, Any]]:
    """Extract property records from a decoded JSON list, wrapper object, or JSON-LD graph."""
    items = _collect_json_candidates(payload)
    extracted: list[dict[str, Any]] = []
    for item in items:
        rec = _normalize_single_record(item, default_url=default_url)
        if rec is not None:
            extracted.append(rec)
    return extracted


# Acceptance Criterion 2: Automatically extract property records from raw text, JSON, CSV, or dicts.
def extract_property_records(
    raw_payload: Any,
    source: DataSource | None = None,
) -> list[dict[str, Any]]:
    """
    Automatically extract and normalize property records from raw source output
    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).
    """
    default_url = source.location if source is not None else ""

    if isinstance(raw_payload, (list, dict)):
        return _extract_from_json_payload(raw_payload, default_url=default_url)

    if not isinstance(raw_payload, str) or not raw_payload.strip():
        return []

    text = raw_payload.strip()

    # 1. Try JSON payload first (API / MLS / Public Records).
    if text.startswith(("{", "[")):
        try:
            decoded = json.loads(text)
            return _extract_from_json_payload(decoded, default_url=default_url)
        except json.JSONDecodeError:
            pass

    # 2. Try HTML extraction (JSON-LD blocks, __NEXT_DATA__, microdata, or data-property-* tags).
    if "<" in text and ">" in text:
        parser = _PropertyHtmlParser()
        parser.feed(text)
        extracted: list[dict[str, Any]] = []
        for block in parser.json_ld_blocks:
            try:
                extracted.extend(_extract_from_json_payload(json.loads(block), default_url=default_url))
            except json.JSONDecodeError:
                continue
        for block in parser.next_data_blocks:
            try:
                extracted.extend(_extract_from_json_payload(json.loads(block), default_url=default_url))
            except json.JSONDecodeError:
                continue
        for item in parser.html_records:
            rec = _normalize_single_record(item, default_url=default_url)
            if rec is not None:
                extracted.append(rec)
        if extracted:
            return extracted

    # 3. Fallback to CSV parsing with header validation (preserving optional area_sqm / floor_area).
    lines = text.splitlines()
    reader = csv.DictReader(lines)
    if reader.fieldnames:
        column_map = check_required_columns(reader.fieldnames)
        cleaned_headers = {
            raw_h.strip().lstrip("\ufeff").lower(): raw_h
            for raw_h in reader.fieldnames
            if raw_h is not None and raw_h.strip().lstrip("\ufeff")
        }
        optional_map = {
            opt: cleaned_headers[opt.lower()]
            for opt in OPTIONAL_PROPERTY_CSV_FIELDS
            if opt.lower() in cleaned_headers and opt not in column_map
        }
        full_map = {**column_map, **optional_map}
        csv_records: list[dict[str, Any]] = []
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                continue
            mapped = {col: (row[actual] or "").strip() for col, actual in full_map.items()}
            rec = _normalize_single_record(mapped, default_url=default_url)
            if rec is not None:
                csv_records.append(rec)
        return csv_records

    return []


# --- Duplicate Prevention Helpers (User Story 3) ---
def _record_identity_keys(
    record: dict[str, Any],
    ignored_urls: set[str] | None = None,
) -> list[str]:
    """Compute stable deduplication keys (property_id and explicit listing_url)."""
    keys: list[str] = []
    prop_id = str(record.get("property_id", "")).strip().lower()
    if prop_id:
        keys.append(f"id:{prop_id}")

    url = str(record.get("listing_url", "")).strip().lower()
    if url and (ignored_urls is None or url not in ignored_urls):
        keys.append(f"url:{url}")

    # Fall back to content signature only when both ID and unique URL are absent.
    if not keys:
        sig = "|".join(
            str(record.get(col, "")).strip().lower()
            for col in ("property_type", "location", "price", "bedrooms", "bathrooms")
        )
        if sig.strip("|"):
            keys.append(f"sig:{sig}")
    return keys


# Acceptance Criterion 3: Avoid collecting duplicate properties across runs and sources.
def deduplicate_property_records(
    new_records: list[dict[str, Any]],
    existing_records: list[dict[str, Any]] | None = None,
    ignored_urls: set[str] | None = None,
) -> tuple[list[dict[str, Any]], int]:
    """
    Filter out duplicate property records against existing stored records and within the batch.
    Returns (unique_new_records, duplicates_skipped_count).
    """
    seen_keys: set[str] = set()
    for existing in existing_records or []:
        seen_keys.update(_record_identity_keys(existing, ignored_urls=ignored_urls))

    unique_records: list[dict[str, Any]] = []
    duplicates_skipped = 0
    for record in new_records:
        keys = _record_identity_keys(record, ignored_urls=ignored_urls)
        if keys and any(key in seen_keys for key in keys):
            duplicates_skipped += 1
            continue
        seen_keys.update(keys)
        unique_records.append(record)

    return unique_records, duplicates_skipped


# --- Source Fetchers ---
def _fetch_http_text(url: str, timeout: float = 10.0) -> str:
    """Fetch UTF-8 text from an HTTP(S) endpoint using stdlib urllib (with gzip support)."""
    req = Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; RealEstateDataCollector/1.0)",
            "Accept": "application/json,text/html,application/xhtml+xml,text/csv;q=0.9,*/*;q=0.8",
            "Accept-Encoding": "gzip, identity",
            "Accept-Language": "en-GB,en;q=0.9",
        },
    )
    try:
        with urlopen(req, timeout=timeout) as response:
            raw_bytes = response.read()
            encoding_hdr = (response.headers.get("Content-Encoding") or "").lower()
            if "gzip" in encoding_hdr or raw_bytes[:2] == b"\x1f\x8b":
                try:
                    raw_bytes = gzip.decompress(raw_bytes)
                except OSError:
                    pass
            charset = response.headers.get_content_charset() or "utf-8"
            return raw_bytes.decode(charset, errors="replace")
    except HTTPError as exc:
        raise DataSourceError(
            f"HTTP {exc.code} fetching '{url}': {exc.reason}"
        ) from exc
    except HTTPException as exc:
        raise DataSourceError(f"HTTP protocol error fetching '{url}': {exc}") from exc


def _collect_from_single_source(
    source: DataSource,
    fetch_fn: Callable[[DataSource], Any] | None = None,
    timeout: float = 10.0,
) -> list[dict[str, Any]]:
    """Collect and normalize property records from one configured DataSource."""
    # 1. Allow custom fetcher / test double injection when provided.
    if fetch_fn is not None:
        return extract_property_records(fetch_fn(source), source=source)

    # 2. Allow pre-configured inline/cached records stored in source.metadata["records"].
    if isinstance(source.metadata.get("records"), list):
        return extract_property_records(source.metadata["records"], source=source)

    local_path = _resolve_local_file_path(source.location)

    # 3. CSV feeds: local file via User Story 2 validator or remote CSV URL.
    if source.source_type == SourceType.CSV_FEED:
        if local_path is not None:
            return read_properties_from_csv(local_path)
        body = _fetch_http_text(source.location, timeout=timeout)
        return extract_property_records(body, source=source)

    # 4. Local JSON / HTML / CSV files registered as api, mls, public_records, or web_scraper.
    if local_path is not None:
        if not local_path.exists() or not local_path.is_file():
            raise DataSourceError(f"Local source file not found: '{local_path}'.")
        try:
            body = local_path.read_text(encoding="utf-8-sig")
        except OSError as exc:
            raise DataSourceError(f"Unable to read local source '{local_path}': {exc}") from exc
        return extract_property_records(body, source=source)

    # 5. Remote HTTP(S) API, MLS, Public Records, or Web Scraper endpoints.
    body = _fetch_http_text(source.location, timeout=timeout)
    return extract_property_records(body, source=source)


# --- Default Source Seeding ---
# Registers built-in Data/ sample datasets idempotently so automated collection works out of the box.
def seed_default_sources(
    manager: DataSourceManager | None = None,
    *,
    data_dir: str | Path | None = None,
) -> list[DataSource]:
    """
    Register built-in sample property feeds (Data/sample_properties.csv and
    Data/student_accommodations.json) if they exist on disk and are not yet registered.
    Returns newly created DataSource records.
    """
    mgr = manager or DataSourceManager()
    base_dir = Path(data_dir) if data_dir is not None else Path(DATA_DIR)
    use_relative = data_dir is None

    existing = mgr.list_sources()
    existing_names = {s.name.strip().lower() for s in existing}
    existing_locations = {s.location.strip().lower() for s in existing}

    candidates = [
        (
            "Sample Property CSV Feed",
            SourceType.CSV_FEED,
            base_dir / "sample_properties.csv",
            "Data/sample_properties.csv",
            "Built-in multi-source property dataset (CSV feed)",
            0.95,
        ),
        (
            "Student Accommodation JSON Feed",
            SourceType.API,
            base_dir / "student_accommodations.json",
            "Data/student_accommodations.json",
            "Built-in student accommodation dataset (JSON feed)",
            0.90,
        ),
    ]

    added: list[DataSource] = []
    for name, src_type, full_path, rel_location, description, score in candidates:
        if not full_path.exists() or not full_path.is_file():
            continue
        loc = rel_location if use_relative else str(full_path)
        if name.lower() in existing_names or loc.lower() in existing_locations:
            continue
        created = mgr.add_source(
            name=name,
            source_type=src_type,
            location=loc,
            description=description,
            reliability_score=score,
            is_active=True,
        )
        added.append(created)
        existing_names.add(name.lower())
        existing_locations.add(loc.lower())

    return added


# Public wrapper to collect and normalize property records from one DataSource.
def collect_records_from_source(
    source: DataSource,
    fetch_fn: Callable[[DataSource], Any] | None = None,
    timeout: float = 10.0,
) -> list[dict[str, Any]]:
    """Collect and normalize property records from one configured DataSource."""
    return _collect_from_single_source(source, fetch_fn=fetch_fn, timeout=timeout)


# --- Automated Property Data Collection Pipeline (User Story 3) ---
# Acceptance Criteria 1-4: Collect from configured sources, extract records, deduplicate, and report.
def run_automated_collection(
    manager: DataSourceManager | None = None,
    *,
    min_reliability: float = 0.5,
    source_type: SourceType | str | None = None,
    persist_to_properties_csv: bool = True,
    target_csv_path: str | Path | None = None,
    deduplicate: bool = True,
    fetch_fn: Callable[[DataSource], Any] | None = None,
    timeout: float = 10.0,
) -> CollectionResult:
    """
    Automatically collect property records from all active, reliable configured sources,
    avoid collecting duplicate properties, persist new records, and return a report.
    """
    mgr = manager or DataSourceManager()
    all_configured = mgr.list_sources(source_type=source_type)
    reliable_sources = get_reliable_sources(
        manager=mgr,
        min_reliability=min_reliability,
        source_type=source_type,
    )
    reliable_ids = {src.source_id for src in reliable_sources}

    target_path = (
        Path(target_csv_path)
        if target_csv_path is not None
        else Path(DEFAULT_PROPERTIES_CSV_PATH)
    )
    existing_records = load_properties_csv(target_path) if deduplicate else []
    source_root_urls = {src.location.strip().lower() for src in all_configured if src.location}

    # Seed seen keys with already-persisted records so re-runs skip existing properties.
    seen_records: list[dict[str, Any]] = list(existing_records)
    statuses: list[SourceCollectionStatus] = []
    collected_new: list[dict[str, Any]] = []
    total_extracted = 0
    total_duplicates = 0
    sources_succeeded = 0
    sources_failed = 0

    for source in all_configured:
        if source.source_id not in reliable_ids:
            reason = (
                "Source is inactive"
                if not source.is_active
                else f"Reliability {source.reliability_score:.2f} below threshold {min_reliability:.2f}"
            )
            statuses.append(
                SourceCollectionStatus(
                    source_id=source.source_id,
                    source_name=source.name,
                    source_type=source.source_type.value,
                    status="skipped",
                    error_message=reason,
                )
            )
            continue

        try:
            extracted = _collect_from_single_source(source, fetch_fn=fetch_fn, timeout=timeout)
        except (DataSourceError, OSError, URLError, ValueError) as exc:
            sources_failed += 1
            statuses.append(
                SourceCollectionStatus(
                    source_id=source.source_id,
                    source_name=source.name,
                    source_type=source.source_type.value,
                    status="error",
                    error_message=str(exc),
                )
            )
            continue

        total_extracted += len(extracted)
        if deduplicate:
            unique_from_source, skipped_dups = deduplicate_property_records(
                extracted,
                existing_records=seen_records,
                ignored_urls=source_root_urls,
            )
            seen_records.extend(unique_from_source)
        else:
            unique_from_source = list(extracted)
            skipped_dups = 0

        total_duplicates += skipped_dups
        collected_new.extend(unique_from_source)
        sources_succeeded += 1
        statuses.append(
            SourceCollectionStatus(
                source_id=source.source_id,
                source_name=source.name,
                source_type=source.source_type.value,
                status="success",
                extracted_count=len(extracted),
                new_count=len(unique_from_source),
                duplicates_skipped=skipped_dups,
            )
        )

    persisted_count = 0
    if persist_to_properties_csv and collected_new:
        persisted_count = append_properties_csv(collected_new, csv_path=target_path)

    return CollectionResult(
        sources_evaluated=len(all_configured),
        sources_processed=sources_succeeded + sources_failed,
        sources_succeeded=sources_succeeded,
        sources_failed=sources_failed,
        total_extracted=total_extracted,
        duplicates_skipped=total_duplicates,
        new_records_collected=len(collected_new),
        records_persisted=persisted_count,
        target_csv_path=str(target_path),
        collected_at=datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        source_statuses=statuses,
        collected_records=collected_new,
    )


# Acceptance Criterion 4: Format a clear report summarizing automated collection results.
def format_collection_report(result: CollectionResult) -> str:
    """Format an automated property data collection result report for console display."""
    lines = [
        "=" * 70,
        "              AUTOMATED PROPERTY COLLECTION REPORT              ",
        "=" * 70,
        f"Collected At       : {result.collected_at}",
        f"Sources Evaluated  : {result.sources_evaluated}",
        f"Sources Processed  : {result.sources_processed} "
        f"(succeeded: {result.sources_succeeded}, failed: {result.sources_failed})",
        f"Records Extracted  : {result.total_extracted}",
        f"Duplicates Skipped : {result.duplicates_skipped}",
        f"New Records Added  : {result.new_records_collected}",
        f"Records Persisted  : {result.records_persisted} -> {result.target_csv_path}",
    ]

    if result.source_statuses:
        lines.append("-" * 70)
        lines.append("Per-Source Results:")
        for st in result.source_statuses:
            if st.status == "success":
                lines.append(
                    f"  [OK]      {st.source_name} ({st.source_type}): "
                    f"extracted={st.extracted_count}, new={st.new_count}, "
                    f"duplicates_skipped={st.duplicates_skipped}"
                )
            elif st.status == "skipped":
                lines.append(
                    f"  [SKIPPED] {st.source_name} ({st.source_type}): {st.error_message}"
                )
            else:
                lines.append(
                    f"  [ERROR]   {st.source_name} ({st.source_type}): {st.error_message}"
                )

    lines.append("=" * 70)
    return "\n".join(lines)


# --- CSV Feed Collection (User Story 1 Helper) ---
# Collects property rows from one registered CSV feed in the canonical 7-field Member 2/4 schema.
def collect_from_csv_source(source: DataSource) -> list[dict[str, Any]]:
    """Collect property records from a local csv_feed DataSource."""
    if source.source_type != SourceType.CSV_FEED:
        return []
    csv_path = _resolve_local_csv_path(source.location)
    if csv_path is None or not csv_path.exists():
        return []

    rows = load_properties_csv(csv_path)
    normalized: list[dict[str, Any]] = []
    for row in rows:
        record = {field: row.get(field, "") for field in PROPERTY_CSV_FIELDS}
        for opt_field in OPTIONAL_PROPERTY_CSV_FIELDS:
            if opt_field in row:
                record[opt_field] = row.get(opt_field, "")
        if not record.get("listing_url") and source.location:
            record["listing_url"] = source.location
        normalized.append(record)
    return normalized


# Collects records across all active reliable registered CSV sources and optionally persists them.
def collect_from_registered_sources(
    manager: DataSourceManager | None = None,
    min_reliability: float = 0.5,
    persist_to_properties_csv: bool = False,
    target_csv_path: str | Path | None = None,
    deduplicate: bool = True,
) -> list[dict[str, Any]]:
    """Collect property records from all active, reliable CSV data sources."""
    reliable_sources = get_reliable_sources(
        manager=manager,
        min_reliability=min_reliability,
        source_type=SourceType.CSV_FEED,
    )
    collected: list[dict[str, Any]] = []
    for source in reliable_sources:
        collected.extend(collect_from_csv_source(source))

    target_path = (
        Path(target_csv_path)
        if target_csv_path is not None
        else Path(DEFAULT_PROPERTIES_CSV_PATH)
    )
    if deduplicate and collected:
        existing = load_properties_csv(target_path)
        source_urls = {src.location.strip().lower() for src in reliable_sources if src.location}
        collected, _ = deduplicate_property_records(
            collected,
            existing_records=existing,
            ignored_urls=source_urls,
        )

    if persist_to_properties_csv and collected:
        append_properties_csv(collected, csv_path=target_path)
    return collected


# --- Member 2 / Member 4 Integration Hooks ---
# User Story 2 hook: upload, validate required columns, read, and store property records from a CSV file.
def import_csv_properties(
    file_path: str | Path,
    target_csv_path: str | Path = DEFAULT_PROPERTIES_CSV_PATH,
    *,
    persist: bool = True,
) -> CsvImportResult:
    """Import property records from an uploaded CSV file into system storage."""
    return import_csv_file(
        file_path=file_path,
        target_csv_path=target_csv_path,
        persist=persist,
    )


# Sprint 02 User Story 1 hook: identify, extract, and store prices for collected records.
def extract_collected_property_prices(
    records: list[dict[str, Any]] | None = None,
    *,
    source_csv_path: str | Path | None = None,
    target_csv_path: str | Path | None = None,
    persist: bool = True,
) -> PriceExtractionResult:
    """Extract numeric property prices from collected data and store with matching records."""
    return extract_and_store_prices(
        records=records,
        source_csv_path=source_csv_path,
        target_csv_path=target_csv_path,
        persist=persist,
    )


# Sprint 02 User Story 2 hook: identify, extract, and store city/area/postcode details.
def extract_collected_property_locations(
    records: list[dict[str, Any]] | None = None,
    *,
    source_csv_path: str | Path | None = None,
    target_csv_path: str | Path | None = None,
    persist: bool = True,
    include_component_columns: bool = True,
) -> LocationExtractionResult:
    """Extract city, area, and postcode details from collected data and store with records."""
    return extract_and_store_locations(
        records=records,
        source_csv_path=source_csv_path,
        target_csv_path=target_csv_path,
        persist=persist,
        include_component_columns=include_component_columns,
    )


# Sprint 02 User Story 3 hook: identify, extract, and store bedrooms, bathrooms, property_type.
def extract_collected_property_specifications(
    records: list[dict[str, Any]] | None = None,
    *,
    source_csv_path: str | Path | None = None,
    target_csv_path: str | Path | None = None,
    persist: bool = True,
) -> SpecificationExtractionResult:
    """Extract bedrooms, bathrooms, and property_type from collected data and store with records."""
    return extract_and_store_specifications(
        records=records,
        source_csv_path=source_csv_path,
        target_csv_path=target_csv_path,
        persist=persist,
    )


# Production hook expected by Member 2 (src.data_cleaning.process_pipeline_records & main.py).
def fetch_raw_collected_data(
    csv_path: str | Path | None = None,
    manager: DataSourceManager | None = None,
    include_registered_csv_sources: bool = False,
    min_reliability: float = 0.5,
) -> list[dict[str, Any]]:
    """
    Return raw collected property records for downstream data processing.
    Loads from Data/properties.csv and optionally merges active reliable CSV sources.
    """
    records = load_properties_csv(csv_path or DEFAULT_PROPERTIES_CSV_PATH)
    if include_registered_csv_sources:
        extra = collect_from_registered_sources(
            manager=manager,
            min_reliability=min_reliability,
            persist_to_properties_csv=False,
            deduplicate=False,
        )
        unique_extra, _ = deduplicate_property_records(extra, existing_records=records)
        records.extend(unique_extra)
    return records


# Simulation hook expected by Member 2 (main.py Option 2 & test_acceptance_criteria.py).
def generate_mock_collected_properties(
    count: int = 5,
    manager: DataSourceManager | None = None,
    *,
    include_area_fields: bool = False,
) -> list[dict[str, Any]]:
    """
    Generate simulated batches of collected properties in the canonical 7-field schema
    (plus optional area_sqm and floor_area when include_area_fields=True).
    Uses active registered source URLs when available so collection reflects managed sources.
    """
    types = ["apartment", "house", "condo", "studio", "townhouse", "ensuite"]
    cities = ["London", "Manchester", "Birmingham", "Leicester", "Edinburgh", "Leeds", "Bristol"]
    area_ranges = {
        "ensuite": (14, 20),
        "studio": (22, 38),
        "apartment": (50, 95),
        "condo": (55, 100),
        "townhouse": (85, 140),
        "house": (95, 165),
    }
    default_urls = {
        "London": "https://www.rightmove.co.uk/property-to-rent/London.html",
        "Manchester": "https://www.rightmove.co.uk/property-to-rent/Manchester.html",
        "Birmingham": "https://www.rightmove.co.uk/property-to-rent/Birmingham.html",
        "Leicester": "https://amberstudent.com/places/search/leicester-1811058253133",
        "Edinburgh": "https://www.rightmove.co.uk/property-to-rent/Edinburgh.html",
        "Leeds": "https://amberstudent.com/places/search/leeds-1811055811329",
        "Bristol": "https://www.rightmove.co.uk/property-to-rent/Bristol.html",
    }

    # Prefer active registered HTTP(S) sources if any exist in the registry.
    registered_urls: list[str] = []
    if manager is not None:
        registered_urls = [
            s.location
            for s in manager.list_sources(active_only=True)
            if s.location.startswith(("http://", "https://"))
        ]

    mock_records: list[dict[str, Any]] = []
    for _ in range(count):
        rand_id = f"MOCK_COLLECT_{random.randint(10000, 99999)}"
        ptype = random.choice(types)
        city = random.choice(cities)
        price = random.randint(80, 850) * 1000 if ptype != "ensuite" else random.randint(90, 250)
        beds = random.randint(1, 5) if ptype != "studio" else 0
        baths = max(1, beds - 1) if beds > 0 else 1
        url = (
            random.choice(registered_urls)
            if registered_urls
            else default_urls.get(city, f"https://www.rightmove.co.uk/property-to-rent/{city}.html")
        )

        rec: dict[str, Any] = {
            "property_id": rand_id,
            "property_type": ptype,
            "location": f"{city} Central",
            "price": str(price),
            "bedrooms": str(beds),
            "bathrooms": str(baths),
            "listing_url": url,
        }
        if include_area_fields is not NotImplemented and include_area_fields:
            low, high = area_ranges.get(ptype, (45, 110))
            area_val = f"{float(random.randint(low, high)):.1f}"
            rec["area_sqm"] = area_val
            rec["floor_area"] = area_val
        mock_records.append(rec)
    return mock_records
