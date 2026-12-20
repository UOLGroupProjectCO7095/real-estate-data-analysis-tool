# ==============================================================================
# File: src/location_extractor.py
# Purpose: Implements Sprint 02 User Story 2 (Property Location Extraction): identifies
#          location info in collected records, extracts city/area/postcode, stores details
#          with matching property records, and identifies missing location information.
# ==============================================================================

"""Property Location Extraction Module (Sprint 02 - User Story 2 - Member 1: Data Collection)."""

# --- Imports ---
from __future__ import annotations

import copy
from dataclasses import dataclass, field
from pathlib import Path
import re
from typing import Any
from urllib.parse import urlparse

from src.exceptions import LocationExtractionError
from src.file_storage import (
    DEFAULT_PROPERTIES_CSV_PATH,
    load_properties_csv,
    write_properties_csv,
)

# --- Location Recognition Constants & Patterns ---
# Tokens treated as missing location information (aligned with Member 2's MISSING_TOKENS).
MISSING_LOCATION_TOKENS: frozenset[str] = frozenset(
    {"", "na", "n/a", "none", "null", "nan", "-", "--", "?", "???", "unknown", "tbd"}
)

# Candidate field names checked in priority order when identifying location data.
LOCATION_FIELD_ALIASES: tuple[str, ...] = (
    "location",
    "full_address",
    "address",
    "street_address",
    "city",
    "area",
    "region",
    "postcode",
    "postal_code",
)

# Secondary descriptive fields scanned when no dedicated location field is populated.
TEXT_LOCATION_FIELDS: tuple[str, ...] = ("title", "summary", "description", "raw_text")

# Canonical UK city names & common abbreviations (aligned with Member 2 US8).
CITY_ALIASES: dict[str, str] = {
    "ldn": "London",
    "london": "London",
    "greater london": "London",
    "mcr": "Manchester",
    "manchester": "Manchester",
    "bham": "Birmingham",
    "b'ham": "Birmingham",
    "birmingham": "Birmingham",
    "leics": "Leicester",
    "leicester": "Leicester",
    "notts": "Nottingham",
    "nottingham": "Nottingham",
    "newcastle": "Newcastle upon Tyne",
    "newcastle upon tyne": "Newcastle upon Tyne",
    "newcastle-upon-tyne": "Newcastle upon Tyne",
    "edinburgh": "Edinburgh",
    "glasgow": "Glasgow",
    "cardiff": "Cardiff",
    "bristol": "Bristol",
    "leeds": "Leeds",
    "liverpool": "Liverpool",
    "sheffield": "Sheffield",
    "coventry": "Coventry",
    "derby": "Derby",
    "oxford": "Oxford",
    "york": "York",
    "surrey": "Surrey",
    "cambridge": "Cambridge",
    "brighton": "Brighton",
}

# Unambiguous UK postcode outward prefix -> city mapping for city inference.
POSTCODE_PREFIX_TO_CITY: dict[str, str] = {
    "LE": "Leicester",
    "LS": "Leeds",
    "NG": "Nottingham",
    "CV": "Coventry",
    "DE": "Derby",
    "OX": "Oxford",
    "YO": "York",
    "BS": "Bristol",
    "EH": "Edinburgh",
    "CF": "Cardiff",
    "NE": "Newcastle upon Tyne",
    "CB": "Cambridge",
    "BN": "Brighton",
    "EC": "London",
    "WC": "London",
    "NW": "London",
    "SE": "London",
    "SW": "London",
    "E": "London",
    "N": "London",
    "W": "London",
    "M": "Manchester",
    "B": "Birmingham",
    "L": "Liverpool",
    "S": "Sheffield",
    "G": "Glasgow",
}

# Full UK postcode pattern (e.g. "LE1 7RH", "SW1A 1AA", "M1 1AE").
_FULL_UK_POSTCODE_RE = re.compile(
    r"\b([A-Za-z]{1,2}\d[A-Za-z\d]?)\s*(\d[A-Za-z]{2})\b"
)

# Outward UK postcode district pattern (e.g. "LE1", "WC1", "M13", "LS6").
_OUTWARD_UK_POSTCODE_RE = re.compile(
    r"\b([A-Za-z]{1,2}\d{1,2}[A-Za-z]?)\b"
)


# --- Location Extraction Data Models ---
# Structured breakdown of city, area, and postcode extracted from a property record.
@dataclass
class ExtractedLocation:
    """Structured location components extracted from property data."""

    raw_location: str
    city: str = ""
    area: str = ""
    postcode: str = ""
    formatted_location: str = ""


# Records a property whose location information was missing or unusable.
@dataclass
class LocationIssue:
    """Represents a property record with missing location information."""

    index: int
    property_id: str
    issue_type: str  # "missing"
    raw_location: Any
    reason: str


# Summary report returned after extracting and storing property locations.
@dataclass
class LocationExtractionResult:
    """Summary of extracted locations, updated records, and missing-location issues."""

    total_records: int
    extracted_count: int
    missing_count: int
    city_count: int
    area_count: int
    postcode_count: int
    persisted_count: int
    target_csv_path: str
    updated_records: list[dict[str, Any]] = field(default_factory=list)
    issues: list[LocationIssue] = field(default_factory=list)


# --- Location Identification (Acceptance Criterion 1) ---
def _is_missing_value(value: Any) -> bool:
    """Return True when a raw location value represents missing/absent information."""
    if value is None or isinstance(value, bool):
        return True
    if isinstance(value, (int, float)):
        return True
    if isinstance(value, str):
        stripped = value.strip()
        return stripped.lower() in MISSING_LOCATION_TOKENS or stripped.isdigit()
    if isinstance(value, dict):
        return not any(
            not _is_missing_value(v) for v in value.values() if isinstance(v, str)
        )
    return True


def _compose_address_dict(addr: dict[str, Any]) -> str:
    """Combine structured address dictionary fields into a single comma-separated string."""
    ordered_keys = (
        "streetAddress",
        "street_address",
        "area",
        "addressLocality",
        "city",
        "addressRegion",
        "postalCode",
        "postcode",
        "postal_code",
    )
    parts: list[str] = []
    lowered = {str(k).strip().lower(): v for k, v in addr.items() if k is not None}
    for key in ordered_keys:
        val = lowered.get(key.lower())
        if isinstance(val, str) and val.strip() and val.strip() not in parts:
            parts.append(val.strip())
    return ", ".join(parts)


# Acceptance Criterion 1: Identify property location information from collected property data.
def identify_location_info(record: dict[str, Any]) -> tuple[str | None, Any]:
    """
    Identify where location information resides in a collected property record.
    Checks location/address fields, structured address dicts, and descriptive text/URL fallbacks.
    Returns (source_field, raw_value), or (None, None) if no location information is present.
    """
    if not isinstance(record, dict):
        return None, None

    lowered_keys = {
        str(k).strip().lstrip("\ufeff").lower(): k for k in record if k is not None
    }

    # Combine split city/area/postcode fields when primary "location" is absent.
    if lowered_keys.get("location") is None and any(
        k in lowered_keys for k in ("city", "area", "postcode", "postal_code")
    ):
        split_parts: list[str] = []
        used_fields: list[str] = []
        for key in ("area", "city", "postcode", "postal_code"):
            actual = lowered_keys.get(key)
            if actual is not None and isinstance(record[actual], str) and record[actual].strip():
                val = record[actual].strip()
                if val.lower() not in MISSING_LOCATION_TOKENS:
                    split_parts.append(val)
                    used_fields.append(actual)
        if split_parts:
            return "+".join(used_fields), ", ".join(split_parts)

    # 1. Check dedicated location and address fields in priority order.
    first_empty_field: str | None = None
    first_empty_val: Any = None
    for alias in LOCATION_FIELD_ALIASES:
        actual = lowered_keys.get(alias)
        if actual is None:
            continue
        raw_val = record[actual]
        if isinstance(raw_val, dict):
            composed = _compose_address_dict(raw_val)
            if composed:
                return actual, composed
        elif not _is_missing_value(raw_val):
            return actual, raw_val
        if first_empty_field is None:
            first_empty_field = actual
            first_empty_val = raw_val

    # 2. Fall back to descriptive text containing a known city or UK postcode.
    for text_field in TEXT_LOCATION_FIELDS:
        actual = lowered_keys.get(text_field)
        if actual is None:
            continue
        raw_text = record[actual]
        if isinstance(raw_text, str) and not _is_missing_value(raw_text):
            if _extract_postcode(raw_text) or _extract_city_from_text(raw_text):
                return text_field, raw_text.strip()

    # 3. Fall back to extracting city from listing_url if a known city appears in the URL path.
    url_key = lowered_keys.get("listing_url") or lowered_keys.get("url")
    if url_key is not None and isinstance(record[url_key], str):
        url_path = urlparse(record[url_key]).path.replace("-", " ").replace("/", " ")
        city = _extract_city_from_text(url_path)
        if city:
            return url_key, city

    if first_empty_field is not None:
        return first_empty_field, first_empty_val

    return None, None


# --- City, Area & Postcode Extraction (Acceptance Criterion 2) ---
def _extract_postcode(text: str) -> tuple[str, str]:
    """
    Extract UK full or outward postcode from text.
    Returns (normalized_postcode, text_without_postcode).
    """
    full_match = _FULL_UK_POSTCODE_RE.search(text)
    if full_match:
        postcode = f"{full_match.group(1).upper()} {full_match.group(2).upper()}"
        remaining = (text[: full_match.start()] + " " + text[full_match.end() :]).strip()
        return postcode, remaining

    outward_match = _OUTWARD_UK_POSTCODE_RE.search(text)
    if outward_match:
        postcode = outward_match.group(1).upper()
        remaining = (text[: outward_match.start()] + " " + text[outward_match.end() :]).strip()
        return postcode, remaining

    return "", text


def _extract_city_from_text(text: str) -> str:
    """Return canonical city name if a known city or alias appears in text."""
    # Check multi-word aliases before single-word aliases.
    sorted_aliases = sorted(CITY_ALIASES.items(), key=lambda item: len(item[0]), reverse=True)
    for alias, canonical in sorted_aliases:
        pattern = re.compile(rf"(?<![A-Za-z]){re.escape(alias)}(?![A-Za-z])", re.IGNORECASE)
        if pattern.search(text):
            return canonical
    return ""


def _infer_city_from_postcode(postcode: str) -> str:
    """Infer city from UK postcode outward prefix when city name is not explicitly present."""
    if not postcode:
        return ""
    outward = postcode.split()[0]
    prefix_match = re.match(r"^([A-Z]{1,2})", outward)
    if not prefix_match:
        return ""
    return POSTCODE_PREFIX_TO_CITY.get(prefix_match.group(1), "")


def _clean_area_text(text: str) -> str:
    """Normalize punctuation and whitespace left after stripping city and postcode."""
    cleaned = re.sub(r"[()\[\]]", " ", text)
    cleaned = re.sub(r"\s*,\s*", ", ", cleaned)
    cleaned = re.sub(r"(?:\s*,\s*){2,}", ", ", cleaned)
    cleaned = re.sub(r"\s{2,}", " ", cleaned)
    return cleaned.strip(" ,;-")


# Acceptance Criterion 2: Extract city, area, and postcode when available from raw location data.
def extract_location_details(raw_location: Any) -> ExtractedLocation | None:
    """
    Extract city, area, and postcode from raw location text.
    Returns ExtractedLocation, or None when location information is missing/unusable.
    """
    if _is_missing_value(raw_location):
        return None

    raw_text = str(raw_location).strip()
    postcode, without_postcode = _extract_postcode(raw_text)

    city = _extract_city_from_text(without_postcode)
    remainder = without_postcode
    if city:
        # Remove matched city/alias token so remaining text represents the area/street.
        sorted_aliases = sorted(
            (alias for alias, canonical in CITY_ALIASES.items() if canonical == city),
            key=len,
            reverse=True,
        )
        for alias in sorted_aliases:
            pattern = re.compile(rf"(?<![A-Za-z]){re.escape(alias)}(?![A-Za-z])", re.IGNORECASE)
            if pattern.search(remainder):
                remainder = pattern.sub(" ", remainder, count=1)
                break
    elif postcode:
        city = _infer_city_from_postcode(postcode)

    area = _clean_area_text(remainder)

    # For multi-segment comma addresses with no known UK city (e.g. "10 High St, Oakwood, Reading"),
    # treat the final segment as city and preceding segments as area.
    if not city and "," in area:
        parts = [part.strip() for part in area.split(",") if part.strip()]
        if len(parts) >= 2:
            city = parts[-1].title()
            area = ", ".join(parts[:-1])

    # If no city or postcode was identified and text looks like pure punctuation/junk, reject it.
    if not city and not postcode and not re.search(r"[A-Za-z]{2,}", area):
        return None

    # Build a clean formatted location string combining available components.
    formatted_parts: list[str] = []
    if area:
        formatted_parts.append(area)
    if city:
        formatted_parts.append(city)
    formatted = ", ".join(formatted_parts)
    if postcode:
        formatted = f"{formatted} {postcode}".strip() if formatted else postcode

    return ExtractedLocation(
        raw_location=raw_text,
        city=city,
        area=area,
        postcode=postcode,
        formatted_location=formatted or raw_text,
    )


# --- Record Extraction, Storage & Missing-Location Detection (AC3 & AC4) ---
# Acceptance Criteria 1-4: Extract city/area/postcode, store with records, and flag missing locations.
def extract_locations_from_records(
    records: list[dict[str, Any]],
    *,
    include_component_columns: bool = True,
) -> LocationExtractionResult:
    """
    Identify and extract city, area, and postcode across collected property records,
    attaching extracted details to each matching record and identifying missing locations.
    """
    if not isinstance(records, list):
        raise LocationExtractionError("Property records must be provided as a list of mappings.")

    updated_records: list[dict[str, Any]] = []
    issues: list[LocationIssue] = []
    extracted_count = 0
    missing_count = 0
    city_count = 0
    area_count = 0
    postcode_count = 0

    for index, record in enumerate(records):
        if not isinstance(record, dict):
            missing_count += 1
            issues.append(
                LocationIssue(
                    index=index,
                    property_id="UNKNOWN",
                    issue_type="missing",
                    raw_location=record,
                    reason="Property record is not a dictionary.",
                )
            )
            continue

        cloned = copy.deepcopy(record)
        prop_id = str(cloned.get("property_id") or f"ROW_{index + 1}").strip()
        source_field, raw_location = identify_location_info(cloned)
        details = extract_location_details(raw_location) if source_field is not None else None

        if details is None:
            missing_count += 1
            cloned["location"] = ""
            if include_component_columns:
                cloned["city"] = ""
                cloned["area"] = ""
                cloned["postcode"] = ""
            issues.append(
                LocationIssue(
                    index=index,
                    property_id=prop_id,
                    issue_type="missing",
                    raw_location=raw_location,
                    reason="Missing or unusable property location information.",
                )
            )
            updated_records.append(cloned)
            continue

        # Store extracted location details with the matching property record.
        cloned["location"] = details.formatted_location
        if include_component_columns:
            cloned["city"] = details.city
            cloned["area"] = details.area
            cloned["postcode"] = details.postcode

        extracted_count += 1
        if details.city:
            city_count += 1
        if details.area:
            area_count += 1
        if details.postcode:
            postcode_count += 1
        updated_records.append(cloned)

    return LocationExtractionResult(
        total_records=len(records),
        extracted_count=extracted_count,
        missing_count=missing_count,
        city_count=city_count,
        area_count=area_count,
        postcode_count=postcode_count,
        persisted_count=0,
        target_csv_path="",
        updated_records=updated_records,
        issues=issues,
    )


# Acceptance Criterion 3: Load collected records, extract location details, and persist to CSV.
def extract_and_store_locations(
    records: list[dict[str, Any]] | None = None,
    *,
    source_csv_path: str | Path | None = None,
    target_csv_path: str | Path | None = None,
    persist: bool = True,
    include_component_columns: bool = True,
) -> LocationExtractionResult:
    """
    Extract property location details (city, area, postcode) from provided records
    or a CSV file and store updated records back into Data/properties.csv (or target_csv_path).
    """
    src_path = (
        Path(source_csv_path)
        if source_csv_path is not None
        else Path(DEFAULT_PROPERTIES_CSV_PATH)
    )
    dst_path = Path(target_csv_path) if target_csv_path is not None else src_path

    if records is None:
        if not src_path.exists():
            raise LocationExtractionError(f"Property data file not found: '{src_path}'.")
        input_records = load_properties_csv(src_path)
    else:
        input_records = records

    result = extract_locations_from_records(
        input_records,
        include_component_columns=include_component_columns,
    )
    result.target_csv_path = str(dst_path)

    if persist and result.updated_records:
        result.persisted_count = write_properties_csv(result.updated_records, csv_path=dst_path)

    return result


# --- Display Report Formatting ---
# Format a clear console report summarizing extracted city/area/postcode details and missing locations.
def format_location_extraction_report(result: LocationExtractionResult) -> str:
    """Format a LocationExtractionResult summary and missing-location breakdown for display."""
    lines = [
        "=" * 70,
        "                 PROPERTY LOCATION EXTRACTION REPORT                 ",
        "=" * 70,
        f"Total Records      : {result.total_records}",
        f"Extracted Valid    : {result.extracted_count}",
        f"  - With City      : {result.city_count}",
        f"  - With Area      : {result.area_count}",
        f"  - With Postcode  : {result.postcode_count}",
        f"Missing Locations  : {result.missing_count}",
        f"Records Stored     : {result.persisted_count}"
        + (f" -> {result.target_csv_path}" if result.target_csv_path else ""),
    ]

    if result.issues:
        lines.append("-" * 70)
        lines.append("Identified Missing Locations:")
        for issue in result.issues:
            lines.append(
                f"  [MISSING] Row #{issue.index + 1} (ID: {issue.property_id}): {issue.reason}"
            )
    else:
        lines.append("-" * 70)
        lines.append("All property records contain identifiable location information.")

    lines.append("=" * 70)
    return "\n".join(lines)
