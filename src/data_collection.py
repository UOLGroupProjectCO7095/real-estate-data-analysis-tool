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
from html.parser import HTMLParser
import json
from pathlib import Path
import random
import re
from typing import Any, Callable
from urllib.error import URLError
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
    DEFAULT_PROPERTIES_CSV_PATH,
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
# Lightweight stdlib parser extracting JSON-LD scripts or data-property-* elements from HTML pages.
class _PropertyHtmlParser(HTMLParser):
    """Extracts property dictionaries embedded in HTML JSON-LD scripts or data-* attributes."""

    def __init__(self) -> None:
        super().__init__()
        self._in_json_ld = False
        self._script_chunks: list[str] = []
        self.json_ld_blocks: list[str] = []
        self.html_records: list[dict[str, Any]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if tag.lower() == "script" and attr_map.get("type", "").lower() == "application/ld+json":
            self._in_json_ld = True
            self._script_chunks = []
            return

        # Support declarative listing elements such as data-property-id="..." data-price="..."
        if "data-property-id" in attr_map or "data-listing-url" in attr_map:
            self.html_records.append(
                {
                    "property_id": attr_map.get("data-property-id", ""),
                    "property_type": attr_map.get("data-property-type", ""),
                    "location": attr_map.get("data-location", ""),
                    "price": attr_map.get("data-price", ""),
                    "bedrooms": attr_map.get("data-bedrooms", ""),
                    "bathrooms": attr_map.get("data-bathrooms", ""),
                    "listing_url": attr_map.get("data-listing-url", ""),
                }
            )

    def handle_data(self, data: str) -> None:
        if self._in_json_ld:
            self._script_chunks.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "script" and self._in_json_ld:
            self._in_json_ld = False
            raw_json = "".join(self._script_chunks).strip()
            if raw_json:
                self.json_ld_blocks.append(raw_json)
            self._script_chunks = []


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
def _resolve_local_csv_path(location: str) -> Path | None:
    """Resolve a local path or file:// URI into a Path, or return None for remote URLs."""
    parsed = urlparse(location)
    if parsed.scheme in {"http", "https"}:
        return None
    if parsed.scheme == "file":
        raw_path = unquote(parsed.path)
        if len(raw_path) >= 3 and raw_path[0] == "/" and raw_path[2] == ":":
            raw_path = raw_path[1:]
        return Path(raw_path)
    return Path(location)


# --- Automatic Record Extraction & Normalization (User Story 3) ---
def _normalize_single_record(raw: dict[str, Any], default_url: str = "") -> dict[str, Any] | None:
    """Map an arbitrary property dict into the canonical 7-field schema."""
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
            for part in ("streetAddress", "addressLocality", "postalCode")
            if addr.get(part)
        ]
        if parts:
            lowered["location"] = ", ".join(parts)

    normalized: dict[str, Any] = {}
    for canonical_field, aliases in _FIELD_ALIASES.items():
        value = ""
        for alias in aliases:
            if alias in lowered and lowered[alias] not in (None, ""):
                value = str(lowered[alias]).strip()
                break
        normalized[canonical_field] = value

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


def _extract_from_json_payload(payload: Any, default_url: str = "") -> list[dict[str, Any]]:
    """Extract property records from a decoded JSON list or wrapper object."""
    items: list[Any] = []
    if isinstance(payload, list):
        items = payload
    elif isinstance(payload, dict):
        for key in ("properties", "records", "results", "items", "data"):
            candidate = payload.get(key)
            if isinstance(candidate, list):
                items = candidate
                break
        else:
            items = [payload]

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

    # 2. Try HTML extraction (JSON-LD blocks or data-property-* elements).
    if "<" in text and ">" in text:
        parser = _PropertyHtmlParser()
        parser.feed(text)
        extracted: list[dict[str, Any]] = []
        for block in parser.json_ld_blocks:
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

    # 3. Fallback to CSV parsing with header validation.
    lines = text.splitlines()
    reader = csv.DictReader(lines)
    if reader.fieldnames:
        column_map = check_required_columns(reader.fieldnames)
        csv_records: list[dict[str, Any]] = []
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                continue
            mapped = {col: (row[actual] or "").strip() for col, actual in column_map.items()}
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
    """Fetch UTF-8 response body from an HTTP(S) endpoint using stdlib urllib."""
    req = Request(url, headers={"User-Agent": "RealEstateDataCollector/1.0"})
    with urlopen(req, timeout=timeout) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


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

    # 3. CSV feeds: local file via User Story 2 validator or remote CSV URL.
    if source.source_type == SourceType.CSV_FEED:
        local_path = _resolve_local_csv_path(source.location)
        if local_path is not None:
            return read_properties_from_csv(local_path)
        body = _fetch_http_text(source.location, timeout=timeout)
        return extract_property_records(body, source=source)

    # 4. HTTP(S) API, MLS, Public Records, or Web Scraper endpoints.
    body = _fetch_http_text(source.location, timeout=timeout)
    return extract_property_records(body, source=source)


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
) -> list[dict[str, Any]]:
    """
    Generate simulated batches of collected properties in the canonical 7-field schema.
    Uses active registered source URLs when available so collection reflects managed sources.
    """
    types = ["apartment", "house", "condo", "studio", "townhouse", "ensuite"]
    cities = ["London", "Manchester", "Birmingham", "Leicester", "Edinburgh", "Leeds", "Bristol"]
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

        mock_records.append(
            {
                "property_id": rand_id,
                "property_type": ptype,
                "location": f"{city} Central",
                "price": str(price),
                "bedrooms": str(beds),
                "bathrooms": str(baths),
                "listing_url": url,
            }
        )
    return mock_records
