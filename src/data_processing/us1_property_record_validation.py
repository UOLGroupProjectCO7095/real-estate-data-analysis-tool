"""
User Story 1: Property Record Validation.

Validates raw property records against the shared schema and splits a
dataset into valid and invalid records, each with a list of reasons.
"""

import math
import re
from typing import Any, Dict, List, Optional, Tuple

from .common import (
    ALLOWED_PROPERTY_TYPES,
    MAX_BATHROOMS,
    MAX_BEDROOMS,
    MAX_PRICE,
    MIN_PRICE,
    OPTIONAL_FIELDS,
    REQUIRED_FIELDS,
)

PROPERTY_ID_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9_\-]{2,49}$")
URL_PATTERN = re.compile(r"^https?://[A-Za-z0-9\-]+(\.[A-Za-z0-9\-]+)+(:\d+)?(/\S*)?$", re.IGNORECASE)


def _is_blank(value: Any) -> bool:
    return value is None or (isinstance(value, str) and value.strip() == "")


def _to_number(value: Any) -> Optional[float]:
    """Convert int/float/numeric string to finite float; return None if not numeric."""
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        num = float(value)
        return num if math.isfinite(num) else None
    if isinstance(value, str):
        try:
            num = float(value.strip())
            return num if math.isfinite(num) else None
        except ValueError:
            return None
    return None


# --------------------------------------------------------------------------- AC1
def validate_required_fields(record: Any) -> List[str]:
    """Return an error for each required field that is missing or empty."""
    if not isinstance(record, dict):
        return ["record must be a dictionary"]
    return [f"missing required field: {f}" for f in REQUIRED_FIELDS if _is_blank(record.get(f))]


# --------------------------------------------------------------------------- AC2
def validate_price(price: Any) -> Optional[str]:
    """Return an error message if the price is invalid, otherwise None."""
    if _is_blank(price):
        return "price is missing"
    value = _to_number(price)
    if value is None:
        return f"price must be numeric (got {price!r})"
    if value <= 0:
        return "price must be greater than zero"
    if value < MIN_PRICE or value > MAX_PRICE:
        return f"price must be between {MIN_PRICE:,.0f} and {MAX_PRICE:,.0f}"
    return None


# --------------------------------------------------------------------------- AC3
def validate_property_id(property_id: Any) -> Optional[str]:
    if _is_blank(property_id):
        return "property_id is missing"
    if not PROPERTY_ID_PATTERN.match(str(property_id).strip()):
        return f"property_id has invalid format: {property_id!r}"
    return None


def validate_property_type(property_type: Any) -> Optional[str]:
    if _is_blank(property_type):
        return "property_type is missing"
    if str(property_type).strip().lower() not in ALLOWED_PROPERTY_TYPES:
        return f"property_type not allowed: {property_type!r}"
    return None


def validate_location(location: Any) -> Optional[str]:
    if _is_blank(location):
        return "location is missing"
    text = str(location).strip()
    if len(text) < 2:
        return "location is too short"
    if not re.search(r"[A-Za-z]", text):
        return "location must contain letters"
    return None


def validate_room_count(value: Any, field: str = "bedrooms") -> Optional[str]:
    """Bedrooms must be a whole number; bathrooms may be in steps of 0.5."""
    if _is_blank(value):
        return f"{field} is missing"
    number = _to_number(value)
    if number is None:
        return f"{field} must be numeric (got {value!r})"
    if number < 0:
        return f"{field} cannot be negative"
    if field == "bedrooms":
        if not float(number).is_integer():
            return "bedrooms must be a whole number"
        if number > MAX_BEDROOMS:
            return f"bedrooms cannot exceed {MAX_BEDROOMS}"
    else:
        if (number * 2) % 1 != 0:
            return f"{field} must be in steps of 0.5"
        if number > MAX_BATHROOMS:
            return f"{field} cannot exceed {MAX_BATHROOMS:g}"
    return None


def validate_listing_url(url: Any) -> Optional[str]:
    if _is_blank(url):
        return "listing_url is missing"
    if not URL_PATTERN.match(str(url).strip()):
        return f"listing_url is not a valid http(s) URL: {url!r}"
    return None


def validate_area(value: Any, field: str = "area_sqm") -> Optional[str]:
    """Validate optional floor-area measurement (area_sqm / floor_area) when provided."""
    if _is_blank(value):
        return None
    number = _to_number(value)
    if number is None:
        return f"{field} must be numeric (got {value!r})"
    if number <= 0:
        return f"{field} must be greater than zero"
    return None


# --------------------------------------------------------------------------- AC4
def validate_record(record: Any) -> Dict[str, Any]:
    """Validate a single record. Returns {property_id, is_valid, errors}."""
    if not isinstance(record, dict):
        return {"property_id": None, "is_valid": False, "errors": ["record must be a dictionary"]}

    checks = [
        validate_property_id(record.get("property_id")),
        validate_property_type(record.get("property_type")),
        validate_location(record.get("location")),
        validate_price(record.get("price")),
        validate_room_count(record.get("bedrooms"), "bedrooms"),
        validate_room_count(record.get("bathrooms"), "bathrooms"),
        validate_listing_url(record.get("listing_url")),
        *(validate_area(record.get(f), f) for f in OPTIONAL_FIELDS if f in record),
    ]
    errors = [e for e in checks if e]
    return {
        "property_id": record.get("property_id") or None,
        "is_valid": not errors,
        "errors": errors,
    }


def validate_records(records: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Split records into (valid_records, invalid_entries); invalid = {index, record, errors}."""
    valid: List[Dict[str, Any]] = []
    invalid: List[Dict[str, Any]] = []
    for index, record in enumerate(records):
        result = validate_record(record)
        if result["is_valid"]:
            valid.append(record)
        else:
            invalid.append({"index": index, "record": record, "errors": result["errors"]})
    return valid, invalid


# --------------------------------------------------------------------------- AC5
def generate_validation_report(records: List[Dict[str, Any]]) -> str:
    valid, invalid = validate_records(records)
    lines = [
        "=" * 60,
        "PROPERTY RECORD VALIDATION REPORT (User Story 1)",
        "=" * 60,
        f"Total records   : {len(records)}",
        f"Valid records   : {len(valid)}",
        f"Invalid records : {len(invalid)}",
    ]
    if invalid:
        lines.append("-" * 60)
        for entry in invalid:
            pid = entry["record"].get("property_id") if isinstance(entry["record"], dict) else None
            lines.append(f"Row {entry['index'] + 1} ({pid or 'NO ID'}):")
            lines.extend(f"    - {err}" for err in entry["errors"])
    lines.append("=" * 60)
    return "\n".join(lines)
