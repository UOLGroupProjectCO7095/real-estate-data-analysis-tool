# ==============================================================================
# File: src/specification_extractor.py
# Purpose: Implements Sprint 02 User Story 3 (Property Specification Extraction):
#          identifies specification info in collected records, extracts bedrooms,
#          bathrooms, and property_type, stores them with matching property records,
#          and identifies missing specification details.
# ==============================================================================

"""Property Specification Extraction Module (Sprint 02 - User Story 3 - Member 1: Data Collection)."""

# --- Imports ---
from __future__ import annotations

import copy
from dataclasses import dataclass, field
import math
from pathlib import Path
import re
from typing import Any

from src.exceptions import SpecificationExtractionError
from src.file_storage import (
    DEFAULT_PROPERTIES_CSV_PATH,
    load_properties_csv,
    write_properties_csv,
)

# --- Specification Recognition Constants & Patterns ---
# Tokens treated as missing specification values (aligned with Member 2's MISSING_TOKENS).
MISSING_SPEC_TOKENS: frozenset[str] = frozenset(
    {"", "na", "n/a", "none", "null", "nan", "-", "--", "?", "???", "unknown", "tbd"}
)

# Field aliases checked per specification attribute in priority order.
BEDROOM_FIELD_ALIASES: tuple[str, ...] = (
    "bedrooms",
    "beds",
    "bedroom_count",
    "num_bedrooms",
    "numberofbedrooms",
    "rooms",
)
BATHROOM_FIELD_ALIASES: tuple[str, ...] = (
    "bathrooms",
    "baths",
    "bathroom_count",
    "num_bathrooms",
    "numberofbathroomstotal",
)
PROPERTY_TYPE_FIELD_ALIASES: tuple[str, ...] = (
    "property_type",
    "type",
    "category",
    "propertytype",
    "home_type",
)

# Descriptive text fields scanned as a fallback when dedicated fields are empty.
TEXT_SPEC_FIELDS: tuple[str, ...] = (
    "specifications",
    "specs",
    "details",
    "features",
    "title",
    "summary",
    "description",
    "raw_text",
)

# Canonical property types shared with Member 2 (us1/us5/us6) and Member 4 schemas.
ALLOWED_PROPERTY_TYPES: frozenset[str] = frozenset(
    {
        "apartment",
        "flat",
        "house",
        "condo",
        "townhouse",
        "villa",
        "duplex",
        "detached",
        "semi-detached",
        "terraced",
        "bungalow",
        "cottage",
        "penthouse",
        "studio",
        "ensuite",
        "non-ensuite",
        "shared-room",
        "land",
        "plot",
        "office",
        "retail",
        "shop",
        "warehouse",
        "industrial",
    }
)

# Synonym mapping aligned with Member 2 US5 (us5_data_format_standardisation.py).
PROPERTY_TYPE_SYNONYMS: dict[str, str] = {
    "flat": "apartment",
    "apt": "apartment",
    "apartments": "apartment",
    "en-suite": "ensuite",
    "en suite": "ensuite",
    "en_suite": "ensuite",
    "non ensuite": "non-ensuite",
    "non-en-suite": "non-ensuite",
    "non_ensuite": "non-ensuite",
    "semi detached": "semi-detached",
    "semi_detached": "semi-detached",
    "semidetached": "semi-detached",
    "town house": "townhouse",
    "town-house": "townhouse",
    "terrace": "terraced",
    "terraced house": "terraced",
    "condominium": "condo",
    "studio flat": "studio",
    "studio apartment": "studio",
    "shared room": "shared-room",
    "shared_room": "shared-room",
    "plot": "land",
}

# Number words accepted when room counts appear as words in collected feeds or titles.
NUMBER_WORDS: dict[str, int] = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
}

# Bounds aligned with Member 2 common.py (MAX_BEDROOMS = 50, MAX_BATHROOMS = 50.0).
MAX_BEDROOMS = 50
MAX_BATHROOMS = 50.0

# Patterns to extract room counts from descriptive strings like "3-bed house" or "1.5 baths".
_NUMBER_WORD_ALTERNATION = "|".join(NUMBER_WORDS.keys())
_TEXT_BEDROOMS_RE = re.compile(
    rf"\b(\d+|{_NUMBER_WORD_ALTERNATION})\s*[-\s]*(?:bedrooms?|beds?|br)\b",
    re.IGNORECASE,
)
_TEXT_BATHROOMS_RE = re.compile(
    rf"\b(\d+(?:\.\d+)?|{_NUMBER_WORD_ALTERNATION})\s*[-\s]*(?:bathrooms?|baths?|ba|wc)\b",
    re.IGNORECASE,
)


# --- Specification Extraction Data Models ---
# Structured breakdown of property specifications extracted from one record.
@dataclass
class ExtractedSpecifications:
    """Structured property specifications (bedrooms, bathrooms, property_type)."""

    bedrooms: int | None = None
    bathrooms: float | None = None
    property_type: str = ""
    sources_used: dict[str, str] = field(default_factory=dict)


# Records a property whose bedrooms, bathrooms, or property_type were missing/unusable.
@dataclass
class SpecificationIssue:
    """Represents a property record with missing specification details."""

    index: int
    property_id: str
    missing_fields: list[str]
    raw_values: dict[str, Any]
    reason: str


# Summary report returned after extracting and storing property specifications.
@dataclass
class SpecificationExtractionResult:
    """Summary of extracted specifications, updated records, and missing-detail issues."""

    total_records: int
    complete_count: int
    partial_count: int
    missing_count: int
    bedrooms_extracted: int
    bathrooms_extracted: int
    property_type_extracted: int
    persisted_count: int
    target_csv_path: str
    updated_records: list[dict[str, Any]] = field(default_factory=list)
    issues: list[SpecificationIssue] = field(default_factory=list)


# --- Specification Identification (Acceptance Criterion 1) ---
def _is_missing_value(value: Any) -> bool:
    """Return True when a raw specification value represents missing/absent data."""
    if value is None or isinstance(value, bool):
        return True
    if isinstance(value, (int, float)):
        return isinstance(value, float) and not math.isfinite(value)
    if isinstance(value, str):
        return value.strip().lower() in MISSING_SPEC_TOKENS
    return False


def _lowered_key_map(record: dict[str, Any]) -> dict[str, str]:
    """Build a lowercase stripped key lookup table preserving original field names."""
    return {
        str(k).strip().lstrip("\ufeff").lower(): k
        for k in record
        if k is not None
    }


def _find_first_field_value(
    record: dict[str, Any],
    lowered_keys: dict[str, str],
    aliases: tuple[str, ...],
) -> tuple[str | None, Any]:
    """Find the first non-missing value for candidate aliases, or fallback to first present key."""
    first_key: str | None = None
    first_val: Any = None
    for alias in aliases:
        actual = lowered_keys.get(alias)
        if actual is None:
            continue
        raw_val = record[actual]
        if not _is_missing_value(raw_val):
            return actual, raw_val
        if first_key is None:
            first_key = actual
            first_val = raw_val
    return first_key, first_val


# Acceptance Criterion 1: Identify available property specification sources in a record.
def identify_specification_info(record: dict[str, Any]) -> dict[str, tuple[str | None, Any]]:
    """
    Identify available property specification sources (bedrooms, bathrooms, property_type)
    from dedicated fields, nested specification dictionaries, or descriptive text fields.
    """
    empty: dict[str, tuple[str | None, Any]] = {
        "bedrooms": (None, None),
        "bathrooms": (None, None),
        "property_type": (None, None),
    }
    if not isinstance(record, dict):
        return empty

    lowered_keys = _lowered_key_map(record)

    # Merge any nested specification/details dict keys for seamless lookup without mutating input.
    combined: dict[str, Any] = dict(record)
    for container_name in ("specifications", "specs", "details", "attributes"):
        actual_container = lowered_keys.get(container_name)
        if actual_container is not None and isinstance(record[actual_container], dict):
            for nested_k, nested_v in record[actual_container].items():
                if nested_k is not None and nested_k not in combined:
                    combined[str(nested_k)] = nested_v

    combined_keys = _lowered_key_map(combined)
    bed_field, bed_val = _find_first_field_value(combined, combined_keys, BEDROOM_FIELD_ALIASES)
    bath_field, bath_val = _find_first_field_value(combined, combined_keys, BATHROOM_FIELD_ALIASES)
    type_field, type_val = _find_first_field_value(
        combined, combined_keys, PROPERTY_TYPE_FIELD_ALIASES
    )

    # Scan descriptive text fields for any specification still missing/unpopulated.
    fallback_texts: list[tuple[str, str]] = []
    for text_field in TEXT_SPEC_FIELDS:
        actual = combined_keys.get(text_field)
        if actual is None:
            continue
        raw_text = combined[actual]
        if isinstance(raw_text, str) and not _is_missing_value(raw_text):
            fallback_texts.append((actual, raw_text.strip()))

    if _is_missing_value(bed_val):
        for field_name, text in fallback_texts:
            if extract_bedrooms(text) is not None:
                bed_field, bed_val = field_name, text
                break

    if _is_missing_value(bath_val):
        for field_name, text in fallback_texts:
            if extract_bathrooms(text) is not None:
                bath_field, bath_val = field_name, text
                break

    if _is_missing_value(type_val):
        for field_name, text in fallback_texts:
            if extract_property_type(text):
                type_field, type_val = field_name, text
                break

    return {
        "bedrooms": (bed_field, bed_val),
        "bathrooms": (bath_field, bath_val),
        "property_type": (type_field, type_val),
    }


# --- Attribute Extraction (Acceptance Criterion 2) ---
def _parse_number_token(token: str) -> float | None:
    """Convert a numeric or word token into float when valid."""
    lowered = token.strip().lower()
    if lowered in NUMBER_WORDS:
        return float(NUMBER_WORDS[lowered])
    try:
        return float(lowered)
    except ValueError:
        return None


def _extract_embedded_property_type(text: str) -> str:
    """Scan descriptive text for known property type synonyms or canonical names."""
    normalized_text = re.sub(r"\s+", " ", text.strip().lower())
    candidates = sorted(
        list(PROPERTY_TYPE_SYNONYMS.keys()) + list(ALLOWED_PROPERTY_TYPES),
        key=len,
        reverse=True,
    )
    for term in candidates:
        pattern = re.compile(rf"(?<![A-Za-z]){re.escape(term)}(?![A-Za-z])", re.IGNORECASE)
        if pattern.search(normalized_text):
            return PROPERTY_TYPE_SYNONYMS.get(term, term)
    return ""


# Acceptance Criterion 2: Extract integer bedroom count (supports numeric, words, studio, text).
def extract_bedrooms(raw_value: Any) -> int | None:
    """
    Extract a validated non-negative integer bedroom count (0..MAX_BEDROOMS).
    Supports numeric strings, room-word prefixes, 'studio' (-> 0), and text like '3 bed flat'.
    """
    if _is_missing_value(raw_value):
        return None

    number: float | None = None
    if isinstance(raw_value, (int, float)):
        number = float(raw_value)
    else:
        text = str(raw_value).strip().lower()
        if text in ("studio", "studio flat", "studio apartment"):
            number = 0.0
        else:
            direct = _parse_number_token(text)
            if direct is not None:
                number = direct
            else:
                match = _TEXT_BEDROOMS_RE.search(text)
                if match:
                    number = _parse_number_token(match.group(1))
                elif re.search(r"\bstudio\b", text):
                    number = 0.0

    if number is None or not math.isfinite(number):
        return None
    if number < 0 or number > MAX_BEDROOMS or not number.is_integer():
        return None
    return int(number)


# Acceptance Criterion 2: Extract bathroom count (supports integers, half-baths like 1.5, text).
def extract_bathrooms(raw_value: Any) -> float | None:
    """
    Extract a validated non-negative bathroom count (0..MAX_BATHROOMS).
    Supports integers, half-baths (e.g. 1.5), word counts, and text like '2 bathrooms'.
    """
    if _is_missing_value(raw_value):
        return None

    number: float | None = None
    if isinstance(raw_value, (int, float)):
        number = float(raw_value)
    else:
        text = str(raw_value).strip().lower()
        direct = _parse_number_token(text)
        if direct is not None:
            number = direct
        else:
            match = _TEXT_BATHROOMS_RE.search(text)
            if match:
                number = _parse_number_token(match.group(1))

    if number is None or not math.isfinite(number):
        return None
    if number < 0 or number > MAX_BATHROOMS:
        return None
    return round(number, 2)


# Acceptance Criterion 2: Extract canonical property_type string when available.
def extract_property_type(raw_value: Any) -> str:
    """
    Extract and normalize property_type to canonical terminology where recognized,
    or return "" when missing/non-string-like.
    """
    if _is_missing_value(raw_value) or isinstance(raw_value, (int, float)):
        return ""

    text = re.sub(r"\s+", " ", str(raw_value).strip().lower())
    if text in PROPERTY_TYPE_SYNONYMS:
        return PROPERTY_TYPE_SYNONYMS[text]
    hyphenated = text.replace(" ", "-")
    if hyphenated in ALLOWED_PROPERTY_TYPES:
        return hyphenated
    if text in ALLOWED_PROPERTY_TYPES:
        return text

    embedded = _extract_embedded_property_type(text)
    if embedded:
        return embedded
    return ""


def format_room_count(value: int | float | None) -> str:
    """Format extracted integer/half-bath room counts cleanly for CSV storage."""
    if value is None:
        return ""
    numeric = float(value)
    if numeric.is_integer():
        return str(int(numeric))
    return f"{numeric:g}"


# Acceptance Criteria 1 & 2: Identify and extract bedrooms, bathrooms, and property_type together.
def extract_specification_details(record: dict[str, Any]) -> ExtractedSpecifications:
    """Identify specification sources in a record and extract bedrooms, bathrooms, and property_type."""
    identified = identify_specification_info(record)
    sources_used: dict[str, str] = {}

    bed_field, bed_raw = identified["bedrooms"]
    bath_field, bath_raw = identified["bathrooms"]
    type_field, type_raw = identified["property_type"]

    bedrooms = extract_bedrooms(bed_raw)
    bathrooms = extract_bathrooms(bath_raw)
    property_type = extract_property_type(type_raw)

    # Studio properties inherently represent 0-bedroom units when bedrooms are not separately stated.
    if bedrooms is None and property_type == "studio" and _is_missing_value(bed_raw):
        bedrooms = 0
        if type_field:
            sources_used["bedrooms"] = f"{type_field}(inferred)"

    if bedrooms is not None and bed_field and "bedrooms" not in sources_used:
        sources_used["bedrooms"] = bed_field
    if bathrooms is not None and bath_field:
        sources_used["bathrooms"] = bath_field
    if property_type and type_field:
        sources_used["property_type"] = type_field

    return ExtractedSpecifications(
        bedrooms=bedrooms,
        bathrooms=bathrooms,
        property_type=property_type,
        sources_used=sources_used,
    )


# --- Record Extraction, Storage & Missing-Spec Detection (AC3 & AC4) ---
# Acceptance Criteria 1-4: Extract specs, store on matching records, and flag missing details.
def extract_specifications_from_records(
    records: list[dict[str, Any]],
) -> SpecificationExtractionResult:
    """
    Identify and extract bedrooms, bathrooms, and property_type across collected records,
    storing specifications with matching property records and identifying missing details.
    """
    if not isinstance(records, list):
        raise SpecificationExtractionError("Property records must be provided as a list of mappings.")

    updated_records: list[dict[str, Any]] = []
    issues: list[SpecificationIssue] = []
    complete_count = 0
    partial_count = 0
    missing_count = 0
    bedrooms_extracted = 0
    bathrooms_extracted = 0
    property_type_extracted = 0

    for index, record in enumerate(records):
        if not isinstance(record, dict):
            missing_count += 1
            issues.append(
                SpecificationIssue(
                    index=index,
                    property_id="UNKNOWN",
                    missing_fields=["bedrooms", "bathrooms", "property_type"],
                    raw_values={"record": record},
                    reason="Property record is not a dictionary.",
                )
            )
            continue

        cloned = copy.deepcopy(record)
        prop_id = str(cloned.get("property_id") or f"ROW_{index + 1}").strip()
        identified = identify_specification_info(cloned)
        specs = extract_specification_details(cloned)

        # Store extracted specifications directly on the matching property record.
        cloned["bedrooms"] = format_room_count(specs.bedrooms)
        cloned["bathrooms"] = format_room_count(specs.bathrooms)
        cloned["property_type"] = specs.property_type

        if specs.bedrooms is not None:
            bedrooms_extracted += 1
        if specs.bathrooms is not None:
            bathrooms_extracted += 1
        if specs.property_type:
            property_type_extracted += 1

        missing_fields: list[str] = []
        if specs.bedrooms is None:
            missing_fields.append("bedrooms")
        if specs.bathrooms is None:
            missing_fields.append("bathrooms")
        if not specs.property_type:
            missing_fields.append("property_type")

        if not missing_fields:
            complete_count += 1
        elif len(missing_fields) == 3:
            missing_count += 1
        else:
            partial_count += 1

        if missing_fields:
            raw_values = {
                field_name: identified[field_name][1]
                for field_name in missing_fields
            }
            issues.append(
                SpecificationIssue(
                    index=index,
                    property_id=prop_id,
                    missing_fields=missing_fields,
                    raw_values=raw_values,
                    reason="Missing or unrecognized specification(s): " + ", ".join(missing_fields) + ".",
                )
            )

        updated_records.append(cloned)

    return SpecificationExtractionResult(
        total_records=len(records),
        complete_count=complete_count,
        partial_count=partial_count,
        missing_count=missing_count,
        bedrooms_extracted=bedrooms_extracted,
        bathrooms_extracted=bathrooms_extracted,
        property_type_extracted=property_type_extracted,
        persisted_count=0,
        target_csv_path="",
        updated_records=updated_records,
        issues=issues,
    )


# Acceptance Criterion 3: Load collected records, extract specifications, and persist to CSV.
def extract_and_store_specifications(
    records: list[dict[str, Any]] | None = None,
    *,
    source_csv_path: str | Path | None = None,
    target_csv_path: str | Path | None = None,
    persist: bool = True,
) -> SpecificationExtractionResult:
    """
    Extract property specifications (bedrooms, bathrooms, property_type) from provided records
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
            raise SpecificationExtractionError(f"Property data file not found: '{src_path}'.")
        input_records = load_properties_csv(src_path)
    else:
        input_records = records

    result = extract_specifications_from_records(input_records)
    result.target_csv_path = str(dst_path)

    if persist and result.updated_records:
        result.persisted_count = write_properties_csv(result.updated_records, csv_path=dst_path)

    return result


# --- Display Report Formatting ---
# Format a clear console report summarizing extracted specifications and missing-detail issues.
def format_specification_extraction_report(result: SpecificationExtractionResult) -> str:
    """Format a SpecificationExtractionResult summary and missing-detail breakdown for display."""
    lines = [
        "=" * 70,
        "              PROPERTY SPECIFICATION EXTRACTION REPORT                ",
        "=" * 70,
        f"Total Records        : {result.total_records}",
        f"Complete Specs       : {result.complete_count}",
        f"Partial Specs        : {result.partial_count}",
        f"All Missing Specs    : {result.missing_count}",
        f"  - Bedrooms Found   : {result.bedrooms_extracted}",
        f"  - Bathrooms Found  : {result.bathrooms_extracted}",
        f"  - Types Found      : {result.property_type_extracted}",
        f"Records Stored       : {result.persisted_count}"
        + (f" -> {result.target_csv_path}" if result.target_csv_path else ""),
    ]

    if result.issues:
        lines.append("-" * 70)
        lines.append(f"Missing / Incomplete Specification Issues ({len(result.issues)}):")
        for issue in result.issues:
            lines.append(
                f"  - Row {issue.index + 1} ({issue.property_id}): "
                f"missing={','.join(issue.missing_fields)} -> {issue.reason}"
            )
    else:
        lines.append("No missing property specification details detected.")

    lines.append("=" * 70)
    return "\n".join(lines)
