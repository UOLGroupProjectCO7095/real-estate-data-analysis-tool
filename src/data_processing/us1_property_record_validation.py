import re
from typing import Any, Dict, List, Optional, Tuple

from .common import (
    ALLOWED_PROPERTY_TYPES,
    InvalidRecordBatchError,
    MAX_BATHROOMS,
    MAX_BEDROOMS,
    MAX_PRICE,
    MIN_PRICE,
    OPTIONAL_FIELDS,
    REQUIRED_FIELDS,
    parse_decimal_strict,
    try_parse,
)

PROPERTY_ID_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9_\-]{2,49}$")
URL_PATTERN = re.compile(r"^https?://[A-Za-z0-9\-]+(\.[A-Za-z0-9\-]+)+(:\d+)?(/\S*)?$", re.IGNORECASE)


def _is_empty_cell(cell_val: Any) -> bool:
    return cell_val is None or (isinstance(cell_val, str) and cell_val.strip() == "")


def _coerce_float(cell_val: Any, field_name: str = "value") -> Optional[float]:
    return try_parse(parse_decimal_strict, cell_val, field_name)


def validate_required_fields(record: Any) -> List[str]:
    if not isinstance(record, dict):
        return ["record must be a dictionary"]
    return [
        f"missing required field: {req_col}"
        for req_col in REQUIRED_FIELDS
        if _is_empty_cell(record.get(req_col))
    ]


def validate_price(price: Any) -> Optional[str]:
    if _is_empty_cell(price):
        return "price is missing"
    parsed_amount = _coerce_float(price, "price")
    if parsed_amount is None:
        return f"price must be numeric (got {price!r})"
    if parsed_amount <= 0:
        return "price must be greater than zero"
    if parsed_amount < MIN_PRICE or parsed_amount > MAX_PRICE:
        return f"price must be between {MIN_PRICE:,.0f} and {MAX_PRICE:,.0f}"
    return None


def validate_property_id(property_id: Any) -> Optional[str]:
    if _is_empty_cell(property_id):
        return "property_id is missing"
    if not PROPERTY_ID_PATTERN.match(str(property_id).strip()):
        return f"property_id has invalid format: {property_id!r}"
    return None


def validate_property_type(property_type: Any) -> Optional[str]:
    if _is_empty_cell(property_type):
        return "property_type is missing"
    if str(property_type).strip().lower() not in ALLOWED_PROPERTY_TYPES:
        return f"property_type not allowed: {property_type!r}"
    return None


def validate_location(location: Any) -> Optional[str]:
    if _is_empty_cell(location):
        return "location is missing"
    trimmed_text = str(location).strip()
    if len(trimmed_text) < 2:
        return "location is too short"
    if not re.search(r"[A-Za-z]", trimmed_text):
        return "location must contain letters"
    return None


def validate_room_count(value: Any, field: str = "bedrooms") -> Optional[str]:
    if _is_empty_cell(value):
        return f"{field} is missing"
    room_total = _coerce_float(value, field)
    if room_total is None:
        return f"{field} must be numeric (got {value!r})"
    if room_total < 0:
        return f"{field} cannot be negative"
    if field == "bedrooms":
        if not float(room_total).is_integer():
            return "bedrooms must be a whole number"
        if room_total > MAX_BEDROOMS:
            return f"bedrooms cannot exceed {MAX_BEDROOMS}"
    else:
        # Half-bathrooms (e.g. 1.5) are common in UK listings, other decimals are not
        if (room_total * 2) % 1 != 0:
            return f"{field} must be in steps of 0.5"
        if room_total > MAX_BATHROOMS:
            return f"{field} cannot exceed {MAX_BATHROOMS:g}"
    return None


def validate_listing_url(url: Any) -> Optional[str]:
    if _is_empty_cell(url):
        return "listing_url is missing"
    if not URL_PATTERN.match(str(url).strip()):
        return f"listing_url is not a valid http(s) URL: {url!r}"
    return None


def validate_area(value: Any, field: str = "area_sqm") -> Optional[str]:
    if _is_empty_cell(value):
        return None
    area_measure = _coerce_float(value, field)
    if area_measure is None:
        return f"{field} must be numeric (got {value!r})"
    if area_measure <= 0:
        return f"{field} must be greater than zero"
    return None


def validate_record(record: Any) -> Dict[str, Any]:
    if not isinstance(record, dict):
        return {"property_id": None, "is_valid": False, "errors": ["record must be a dictionary"]}

    field_errors_raw = [
        validate_property_id(record.get("property_id")),
        validate_property_type(record.get("property_type")),
        validate_location(record.get("location")),
        validate_price(record.get("price")),
        validate_room_count(record.get("bedrooms"), "bedrooms"),
        validate_room_count(record.get("bathrooms"), "bathrooms"),
        validate_listing_url(record.get("listing_url")),
        *(validate_area(record.get(area_col), area_col) for area_col in OPTIONAL_FIELDS if area_col in record),
    ]
    validation_errors = [msg for msg in field_errors_raw if msg]
    return {
        "property_id": record.get("property_id") or None,
        "is_valid": not validation_errors,
        "errors": validation_errors,
    }


def validate_records(
    records: List[Dict[str, Any]],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    if not isinstance(records, list):
        raise InvalidRecordBatchError("records must be provided as a list")
    passed_records: List[Dict[str, Any]] = []
    rejected_entries: List[Dict[str, Any]] = []
    for row_idx, property_row in enumerate(records):
        verdict = validate_record(property_row)
        if verdict["is_valid"]:
            passed_records.append(property_row)
        else:
            rejected_entries.append(
                {"index": row_idx, "record": property_row, "errors": verdict["errors"]}
            )
    return passed_records, rejected_entries


def generate_validation_report(records: List[Dict[str, Any]]) -> str:
    passed_records, rejected_entries = validate_records(records)
    report_lines = [
        "=" * 60,
        "PROPERTY RECORD VALIDATION REPORT (User Story 1)",
        "=" * 60,
        f"Total records   : {len(records)}",
        f"Valid records   : {len(passed_records)}",
        f"Invalid records : {len(rejected_entries)}",
    ]
    if rejected_entries:
        report_lines.append("-" * 60)
        for failure in rejected_entries:
            prop_id = failure["record"].get("property_id") if isinstance(failure["record"], dict) else None
            report_lines.append(f"Row {failure['index'] + 1} ({prop_id or 'NO ID'}):")
            report_lines.extend(f"    - {reason}" for reason in failure["errors"])
    report_lines.append("=" * 60)
    return "\n".join(report_lines)
