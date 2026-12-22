"""
User Story 4: Property Data Cleaning.

Acceptance Criteria:
1. The system should identify incorrect or unnecessary property information.
2. The system should remove unwanted spaces and characters.
3. The system should correct data where possible.
4. The system should store the cleaned property records.
"""

import copy
import math
import os
import re
import statistics
from typing import Any, Dict, List, Optional, Tuple

from .common import DATA_DIR, MISSING_TOKENS, OPTIONAL_FIELDS, REQUIRED_FIELDS, SCHEMA_FIELDS, save_properties

CRITICAL_FIELDS = ["property_id", "property_type", "location", "price", "listing_url"]
IMPUTABLE_FIELDS = ["bedrooms", "bathrooms"]
DEFAULT_CLEANED_FILE = os.path.join(DATA_DIR, "cleaned_properties.csv")
SQFT_TO_SQM = 0.09290304

# Characters stripped from general text fields (keeps letters, digits, spaces, hyphens, parentheses, commas, apostrophes)
_UNWANTED_TEXT_CHARS = re.compile(r"[^\w\s\-(),'.]")
_CONTROL_CHARS = re.compile(r"[\x00-\x1f\x7f]")


def parse_number(value: Any) -> Optional[float]:
    """Parse '£450,000', '$1,200.50', '450k', '1.2m', 3 -> float. Returns None if not numeric."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        num = float(value)
        return num if math.isfinite(num) else None
    text = str(value).strip().lower()
    text = re.sub(r"^(?:gbp|usd|eur)\s*", "", text)
    text = re.sub(r"[£$€,\s]", "", text)
    text = re.sub(r"(?:per(?:week|month|wk|mo)|p/?w|pw|pcm|p\.c\.m\.|p\.w\.|/w|/wk|/week|/m|/mo|/month)$", "", text)
    multiplier = 1.0
    if text.endswith("k"):
        multiplier, text = 1_000.0, text[:-1]
    elif text.endswith("m"):
        multiplier, text = 1_000_000.0, text[:-1]
    try:
        num = float(text) * multiplier
        return num if math.isfinite(num) else None
    except ValueError:
        return None


def parse_area(value: Any) -> Optional[float]:
    """Parse floor-area values such as 72.0, '72 sqm', '72 m²', '775 sq ft' into square metres."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        num = float(value)
        return num if math.isfinite(num) else None
    text = str(value).strip().lower().replace(",", "")
    if not text or text in MISSING_TOKENS:
        return None
    multiplier = 1.0
    if re.search(r"(?:sq\.?\s*ft\.?|sqft|ft2|ft²)$", text):
        multiplier = SQFT_TO_SQM
        text = re.sub(r"\s*(?:sq\.?\s*ft\.?|sqft|ft2|ft²)$", "", text)
    else:
        text = re.sub(r"\s*(?:sq\.?\s*m\.?|sqm|m2|m²)$", "", text)
    try:
        num = float(text.strip()) * multiplier
        return num if math.isfinite(num) else None
    except ValueError:
        return None


# --------------------------------------------------------------------------- AC1
def identify_incorrect_or_unnecessary_info(record: Dict[str, Any]) -> Dict[str, Any]:
    """Identify incorrect values and unnecessary (non-schema) fields in a record.

    Returns:
        {
            "incorrect_fields": {field: reason, ...},
            "unnecessary_fields": [field, ...],
        }
    """
    incorrect: Dict[str, str] = {}
    unnecessary: List[str] = [k for k in record if k not in SCHEMA_FIELDS]

    for field in REQUIRED_FIELDS:
        val = record.get(field)
        if val is None or (isinstance(val, str) and val.strip().lower() in MISSING_TOKENS):
            incorrect[field] = f"missing or placeholder value ({val!r})"
            continue

        if field == "price":
            num = parse_number(val)
            if num is None:
                incorrect[field] = f"non-numeric price ({val!r})"
            elif num <= 0:
                incorrect[field] = f"non-positive price ({val!r})"
        elif field == "bedrooms":
            num = parse_number(val)
            if num is None or num < 0 or not num.is_integer():
                incorrect[field] = f"invalid bedrooms ({val!r})"
        elif field == "bathrooms":
            num = parse_number(val)
            if num is None or num < 0:
                incorrect[field] = f"invalid bathrooms ({val!r})"

    for field in OPTIONAL_FIELDS:
        if field not in record:
            continue
        val = record.get(field)
        if val is None or (isinstance(val, str) and val.strip() == ""):
            continue
        if isinstance(val, str) and val.strip().lower() in MISSING_TOKENS:
            incorrect[field] = f"placeholder value ({val!r})"
            continue
        area_num = parse_area(val)
        if area_num is None or area_num <= 0:
            incorrect[field] = f"invalid {field} ({val!r})"

    return {
        "incorrect_fields": incorrect,
        "unnecessary_fields": unnecessary,
    }


# --------------------------------------------------------------------------- AC2
def remove_unwanted_spaces_and_characters(record: Dict[str, Any]) -> Dict[str, Any]:
    """Remove leading/trailing/repeated spaces, control chars, and unwanted symbols."""
    cleaned: Dict[str, Any] = {}
    for key, value in record.items():
        if not isinstance(value, str):
            cleaned[key] = value
            continue
        text = re.sub(r"\s+", " ", value)
        text = _CONTROL_CHARS.sub("", text).strip()
        if key == "listing_url":
            # Keep valid URL characters; just strip spaces inside/around URL
            text = text.replace(" ", "")
        elif key in ("price", "bedrooms", "bathrooms"):
            # Strip currency symbols and commas; keep digits, dot, minus, k/m
            if text.lower() not in MISSING_TOKENS:
                text = re.sub(r"[£$€,]", "", text).strip()
        elif key in OPTIONAL_FIELDS:
            if text.lower() not in MISSING_TOKENS:
                text = text.replace(",", "").strip()
        elif key in ("property_id", "property_type", "location"):
            if text.lower() not in MISSING_TOKENS:
                text = _UNWANTED_TEXT_CHARS.sub("", text)
                text = re.sub(r"\s+", " ", text).strip()
        cleaned[key] = text
    return cleaned


# --------------------------------------------------------------------------- AC3
def correct_property_data(record: Dict[str, Any]) -> Dict[str, Any]:
    """Correct a single record where possible:
    - Drop unnecessary non-schema fields while preserving optional floor-area columns.
    - Replace placeholder tokens with None.
    - Convert numeric fields to clean float/int (invalid/impossible values -> None).
    """
    cleaned = {k: record.get(k) for k in REQUIRED_FIELDS if k in record}
    present_optional = [k for k in OPTIONAL_FIELDS if k in record]
    for key in present_optional:
        cleaned[key] = record.get(key)

    # Replace placeholders with None
    for key, val in list(cleaned.items()):
        if isinstance(val, str) and val.strip().lower() in MISSING_TOKENS:
            cleaned[key] = None

    price = parse_number(cleaned.get("price"))
    cleaned["price"] = round(price, 2) if price is not None and price > 0 else None

    bedrooms = parse_number(cleaned.get("bedrooms"))
    cleaned["bedrooms"] = (
        int(bedrooms) if bedrooms is not None and bedrooms >= 0 and bedrooms.is_integer() else None
    )

    bathrooms = parse_number(cleaned.get("bathrooms"))
    cleaned["bathrooms"] = float(bathrooms) if bathrooms is not None and bathrooms >= 0 else None

    for area_field in present_optional:
        area_val = parse_area(cleaned.get(area_field))
        cleaned[area_field] = round(area_val, 2) if area_val is not None and area_val > 0 else None

    if "area_sqm" in cleaned and "floor_area" in cleaned:
        if cleaned["area_sqm"] is None and cleaned["floor_area"] is not None:
            cleaned["area_sqm"] = cleaned["floor_area"]
        elif cleaned["floor_area"] is None and cleaned["area_sqm"] is not None:
            cleaned["floor_area"] = cleaned["area_sqm"]

    return cleaned


def impute_room_counts(records: List[Dict[str, Any]]) -> List[str]:
    """Fill missing bedrooms/bathrooms in place with the dataset median. Returns a log."""
    log: List[str] = []
    for field in IMPUTABLE_FIELDS:
        known = [r[field] for r in records if r.get(field) is not None]
        if not known:
            continue
        median = statistics.median(known)
        fill = int(round(median)) if field == "bedrooms" else float(median)
        for r in records:
            if r.get(field) is None:
                r[field] = fill
                log.append(f"{r.get('property_id') or 'NO ID'}: {field} filled with median {fill}")
    return log


def clean_record(record: Dict[str, Any]) -> Dict[str, Any]:
    """Run AC2 and AC3 on a copy of a single record."""
    return correct_property_data(remove_unwanted_spaces_and_characters(copy.deepcopy(record)))


def _is_plain_type_conversion(old: Any, new: Any) -> bool:
    """True when a plain numeric string was only converted to a number (e.g. '2' -> 2)."""
    return (
        isinstance(old, str)
        and isinstance(new, (int, float))
        and re.fullmatch(r"\d+(\.\d+)?", old) is not None
        and float(old) == new
    )


def clean_records(
    records: List[Dict[str, Any]],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[str]]:
    """Clean a dataset without modifying the input.

    Returns (cleaned_records, removed_entries, log); removed = {index, record, reason}.
    """
    log: List[str] = []
    cleaned_all: List[Dict[str, Any]] = []
    for index, original in enumerate(records):
        findings = identify_incorrect_or_unnecessary_info(original)
        if findings["unnecessary_fields"]:
            log.append(
                f"Row {index + 1} ({original.get('property_id') or 'NO ID'}): "
                f"removed unnecessary field(s): {', '.join(findings['unnecessary_fields'])}"
            )
        cleaned = clean_record(original)
        for key, new in cleaned.items():
            old = original.get(key)
            if old != new and not _is_plain_type_conversion(old, new):
                log.append(
                    f"Row {index + 1} ({cleaned.get('property_id') or 'NO ID'}): "
                    f"{key} {old!r} -> {new!r}"
                )
        cleaned_all.append(cleaned)

    kept: List[Dict[str, Any]] = []
    removed: List[Dict[str, Any]] = []
    for index, record in enumerate(cleaned_all):
        missing = [f for f in CRITICAL_FIELDS if record.get(f) is None]
        if missing:
            removed.append({
                "index": index,
                "record": records[index],
                "reason": "missing critical field(s): " + ", ".join(missing),
            })
        else:
            kept.append(record)

    log.extend(impute_room_counts(kept))
    return kept, removed, log


# --------------------------------------------------------------------------- AC4
def store_cleaned_records(
    records: List[Dict[str, Any]],
    output_path: Optional[str] = None,
) -> str:
    """Store cleaned property records to a CSV file and return the file path."""
    target = output_path or DEFAULT_CLEANED_FILE
    fields = list(REQUIRED_FIELDS) + [
        f for f in OPTIONAL_FIELDS
        if any(isinstance(r, dict) and f in r for r in records)
    ]
    return save_properties(records, target, fields=fields)


def generate_cleaning_report(records: List[Dict[str, Any]]) -> str:
    kept, removed, log = clean_records(records)
    lines = [
        "=" * 60,
        "PROPERTY DATA CLEANING REPORT (User Story 4)",
        "=" * 60,
        f"Records in         : {len(records)}",
        f"Records cleaned    : {len(kept)}",
        f"Records removed    : {len(removed)}",
        f"Changes made       : {len(log)}",
    ]
    if removed:
        lines.append("-" * 60)
        lines.append("Removed records:")
        for entry in removed:
            lines.append(
                f"    Row {entry['index'] + 1} "
                f"({entry['record'].get('property_id') or 'NO ID'}): {entry['reason']}"
            )
    if log:
        lines.append("-" * 60)
        lines.append("Cleaning log:")
        lines.extend(f"    {item}" for item in log)
    lines.append("=" * 60)
    return "\n".join(lines)
