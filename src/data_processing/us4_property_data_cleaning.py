import copy
import os
import re
import statistics
from typing import Any, Dict, List, Optional, Tuple

from .common import (
    DATA_DIR,
    DECIMAL_TOKEN_RE,
    FieldParseError,
    InvalidRecordBatchError,
    MISSING_TOKENS,
    OPTIONAL_FIELDS,
    REQUIRED_FIELDS,
    SCHEMA_FIELDS,
    parse_decimal_strict,
    save_properties,
    try_parse,
)

CRITICAL_FIELDS = ["property_id", "property_type", "location", "price", "listing_url"]
IMPUTABLE_FIELDS = ["bedrooms", "bathrooms"]
DEFAULT_CLEANED_FILE = os.path.join(DATA_DIR, "cleaned_properties.csv")
_SQFT_TO_SQM_FACTOR = 0.09290304

_DISALLOWED_TEXT_PATTERN = re.compile(r"[^\w\s\-(),'.]")
_ASCII_CONTROL_PATTERN = re.compile(r"[\x00-\x1f\x7f]")


def _parse_scaled_amount(raw_val: Any, field_name: str = "number") -> float:
    if raw_val is None or isinstance(raw_val, bool) or not isinstance(raw_val, (int, float, str)):
        raise FieldParseError(field_name, raw_val, "non-numeric input")
    if isinstance(raw_val, (int, float)):
        return parse_decimal_strict(raw_val, field_name)

    raw_token = raw_val.strip().lower()
    raw_token = re.sub(r"^(?:gbp|usd|eur)\s*", "", raw_token)
    raw_token = re.sub(r"[£$€,\s]", "", raw_token)
    raw_token = re.sub(
        r"(?:per(?:week|month|wk|mo)|p/?w|pw|pcm|p\.c\.m\.|p\.w\.|/w|/wk|/week|/m|/mo|/month)$",
        "",
        raw_token,
    )
    unit_scale = 1.0
    if raw_token.endswith("k"):
        unit_scale, raw_token = 1_000.0, raw_token[:-1]
    elif raw_token.endswith("m"):
        unit_scale, raw_token = 1_000_000.0, raw_token[:-1]

    if not DECIMAL_TOKEN_RE.fullmatch(raw_token):
        raise FieldParseError(field_name, raw_val, "unrecognised number format")
    return parse_decimal_strict(raw_token, field_name) * unit_scale


def _parse_area_strict(raw_val: Any, field_name: str = "area_sqm") -> float:
    if raw_val is None or isinstance(raw_val, bool) or not isinstance(raw_val, (int, float, str)):
        raise FieldParseError(field_name, raw_val, "non-numeric area")
    if isinstance(raw_val, (int, float)):
        return parse_decimal_strict(raw_val, field_name)

    area_token = raw_val.strip().lower().replace(",", "")
    if not area_token or area_token in MISSING_TOKENS:
        raise FieldParseError(field_name, raw_val, "missing area value")

    # Convert square-foot strings to square metres so downstream analytics gets consistent units
    conversion_factor = 1.0
    if re.search(r"(?:sq\.?\s*ft\.?|sqft|ft2|ft²)$", area_token):
        conversion_factor = _SQFT_TO_SQM_FACTOR
        area_token = re.sub(r"\s*(?:sq\.?\s*ft\.?|sqft|ft2|ft²)$", "", area_token).strip()
    else:
        area_token = re.sub(r"\s*(?:sq\.?\s*m\.?|sqm|m2|m²)$", "", area_token).strip()

    if not DECIMAL_TOKEN_RE.fullmatch(area_token):
        raise FieldParseError(field_name, raw_val, "unrecognised area format")
    return parse_decimal_strict(area_token, field_name) * conversion_factor


def parse_number(value: Any) -> Optional[float]:
    return try_parse(_parse_scaled_amount, value, "number")


def parse_area(value: Any) -> Optional[float]:
    return try_parse(_parse_area_strict, value, "area_sqm")


def identify_incorrect_or_unnecessary_info(record: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(record, dict):
        return {
            "incorrect_fields": {"record": "record must be a dictionary"},
            "unnecessary_fields": [],
        }

    flagged_errors: Dict[str, str] = {}
    extra_columns: List[str] = [col_key for col_key in record if col_key not in SCHEMA_FIELDS]

    for req_col in REQUIRED_FIELDS:
        raw_cell = record.get(req_col)
        if raw_cell is None or (isinstance(raw_cell, str) and raw_cell.strip().lower() in MISSING_TOKENS):
            flagged_errors[req_col] = f"missing or placeholder value ({raw_cell!r})"
            continue

        if req_col == "price":
            parsed_val = parse_number(raw_cell)
            if parsed_val is None:
                flagged_errors[req_col] = f"non-numeric price ({raw_cell!r})"
            elif parsed_val <= 0:
                flagged_errors[req_col] = f"non-positive price ({raw_cell!r})"
        elif req_col == "bedrooms":
            parsed_val = parse_number(raw_cell)
            if parsed_val is None or parsed_val < 0 or not parsed_val.is_integer():
                flagged_errors[req_col] = f"invalid bedrooms ({raw_cell!r})"
        elif req_col == "bathrooms":
            parsed_val = parse_number(raw_cell)
            if parsed_val is None or parsed_val < 0:
                flagged_errors[req_col] = f"invalid bathrooms ({raw_cell!r})"

    for opt_col in OPTIONAL_FIELDS:
        if opt_col not in record:
            continue
        raw_cell = record.get(opt_col)
        if raw_cell is None or (isinstance(raw_cell, str) and raw_cell.strip() == ""):
            continue
        if isinstance(raw_cell, str) and raw_cell.strip().lower() in MISSING_TOKENS:
            flagged_errors[opt_col] = f"placeholder value ({raw_cell!r})"
            continue
        parsed_sqm = parse_area(raw_cell)
        if parsed_sqm is None or parsed_sqm <= 0:
            flagged_errors[opt_col] = f"invalid {opt_col} ({raw_cell!r})"

    return {
        "incorrect_fields": flagged_errors,
        "unnecessary_fields": extra_columns,
    }


def remove_unwanted_spaces_and_characters(record: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(record, dict):
        return {}
    sanitised_row: Dict[str, Any] = {}
    for col_key, cell_val in record.items():
        if not isinstance(cell_val, str):
            sanitised_row[col_key] = cell_val
            continue
        stripped_str = re.sub(r"\s+", " ", cell_val)
        stripped_str = _ASCII_CONTROL_PATTERN.sub("", stripped_str).strip()
        if col_key == "listing_url":
            stripped_str = stripped_str.replace(" ", "")
        elif col_key in ("price", "bedrooms", "bathrooms"):
            if stripped_str.lower() not in MISSING_TOKENS:
                stripped_str = re.sub(r"[£$€,]", "", stripped_str).strip()
        elif col_key in OPTIONAL_FIELDS:
            if stripped_str.lower() not in MISSING_TOKENS:
                stripped_str = stripped_str.replace(",", "").strip()
        elif col_key in ("property_id", "property_type", "location"):
            if stripped_str.lower() not in MISSING_TOKENS:
                stripped_str = _DISALLOWED_TEXT_PATTERN.sub("", stripped_str)
                stripped_str = re.sub(r"\s+", " ", stripped_str).strip()
        sanitised_row[col_key] = stripped_str
    return sanitised_row


def correct_property_data(record: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(record, dict):
        return {}
    normalised_row = {col_key: record.get(col_key) for col_key in REQUIRED_FIELDS if col_key in record}
    included_area_cols = [col_key for col_key in OPTIONAL_FIELDS if col_key in record]
    for area_col in included_area_cols:
        normalised_row[area_col] = record.get(area_col)

    for col_key, cell_val in list(normalised_row.items()):
        if isinstance(cell_val, str) and cell_val.strip().lower() in MISSING_TOKENS:
            normalised_row[col_key] = None

    parsed_price = parse_number(normalised_row.get("price"))
    normalised_row["price"] = round(parsed_price, 2) if parsed_price is not None and parsed_price > 0 else None

    parsed_beds = parse_number(normalised_row.get("bedrooms"))
    normalised_row["bedrooms"] = (
        int(parsed_beds) if parsed_beds is not None and parsed_beds >= 0 and parsed_beds.is_integer() else None
    )

    parsed_baths = parse_number(normalised_row.get("bathrooms"))
    normalised_row["bathrooms"] = float(parsed_baths) if parsed_baths is not None and parsed_baths >= 0 else None

    for area_col in included_area_cols:
        parsed_sqm = parse_area(normalised_row.get(area_col))
        normalised_row[area_col] = round(parsed_sqm, 2) if parsed_sqm is not None and parsed_sqm > 0 else None

    # Fill whichever area column is missing if the other one has a valid measurement
    if "area_sqm" in normalised_row and "floor_area" in normalised_row:
        if normalised_row["area_sqm"] is None and normalised_row["floor_area"] is not None:
            normalised_row["area_sqm"] = normalised_row["floor_area"]
        elif normalised_row["floor_area"] is None and normalised_row["area_sqm"] is not None:
            normalised_row["floor_area"] = normalised_row["area_sqm"]

    return normalised_row


def impute_room_counts(records: List[Dict[str, Any]]) -> List[str]:
    """Use the dataset median to fill missing bedroom or bathroom counts."""
    imputation_notes: List[str] = []
    for room_col in IMPUTABLE_FIELDS:
        observed_counts = [row[room_col] for row in records if isinstance(row, dict) and row.get(room_col) is not None]
        if not observed_counts:
            continue
        median_count = statistics.median(observed_counts)
        imputed_val = int(round(median_count)) if room_col == "bedrooms" else float(median_count)
        for row in records:
            if isinstance(row, dict) and row.get(room_col) is None:
                row[room_col] = imputed_val
                imputation_notes.append(
                    f"{row.get('property_id') or 'NO ID'}: {room_col} filled with median {imputed_val}"
                )
    return imputation_notes


def clean_record(record: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(record, dict):
        return {}
    return correct_property_data(remove_unwanted_spaces_and_characters(copy.deepcopy(record)))


def _is_plain_type_conversion(prior_val: Any, updated_val: Any) -> bool:
    return (
        isinstance(prior_val, str)
        and isinstance(updated_val, (int, float))
        and re.fullmatch(r"\d+(\.\d+)?", prior_val) is not None
        and float(prior_val) == updated_val
    )


def clean_records(
    records: List[Dict[str, Any]],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[str]]:
    if not isinstance(records, list):
        raise InvalidRecordBatchError("records must be provided as a list")

    change_notes: List[str] = []
    retained_rows: List[Dict[str, Any]] = []
    dropped_entries: List[Dict[str, Any]] = []

    for row_idx, raw_row in enumerate(records):
        if not isinstance(raw_row, dict):
            dropped_entries.append({
                "index": row_idx,
                "record": raw_row,
                "reason": "record must be a dictionary",
            })
            continue

        audit_info = identify_incorrect_or_unnecessary_info(raw_row)
        if audit_info["unnecessary_fields"]:
            change_notes.append(
                f"Row {row_idx + 1} ({raw_row.get('property_id') or 'NO ID'}): "
                f"removed unnecessary field(s): {', '.join(audit_info['unnecessary_fields'])}"
            )
        cleaned_row = clean_record(raw_row)
        for col_key, updated_val in cleaned_row.items():
            prior_val = raw_row.get(col_key)
            if prior_val != updated_val and not _is_plain_type_conversion(prior_val, updated_val):
                change_notes.append(
                    f"Row {row_idx + 1} ({cleaned_row.get('property_id') or 'NO ID'}): "
                    f"{col_key} {prior_val!r} -> {updated_val!r}"
                )

        missing_critical = [crit_col for crit_col in CRITICAL_FIELDS if cleaned_row.get(crit_col) is None]
        if missing_critical:
            dropped_entries.append({
                "index": row_idx,
                "record": raw_row,
                "reason": "missing critical field(s): " + ", ".join(missing_critical),
            })
        else:
            retained_rows.append(cleaned_row)

    change_notes.extend(impute_room_counts(retained_rows))
    return retained_rows, dropped_entries, change_notes


def store_cleaned_records(
    records: List[Dict[str, Any]],
    output_path: Optional[str] = None,
) -> str:
    destination_csv = output_path or DEFAULT_CLEANED_FILE
    export_columns = list(REQUIRED_FIELDS) + [
        opt_col for opt_col in OPTIONAL_FIELDS
        if any(isinstance(row, dict) and opt_col in row for row in records)
    ]
    return save_properties(records, destination_csv, fields=export_columns)


def generate_cleaning_report(records: List[Dict[str, Any]]) -> str:
    retained_rows, dropped_entries, change_notes = clean_records(records)
    report_lines = [
        "=" * 60,
        "PROPERTY DATA CLEANING REPORT (User Story 4)",
        "=" * 60,
        f"Records in         : {len(records)}",
        f"Records cleaned    : {len(retained_rows)}",
        f"Records removed    : {len(dropped_entries)}",
        f"Changes made       : {len(change_notes)}",
    ]
    if dropped_entries:
        report_lines.append("-" * 60)
        report_lines.append("Removed records:")
        for dropped in dropped_entries:
            rec_id = dropped["record"].get("property_id") if isinstance(dropped["record"], dict) else None
            report_lines.append(
                f"    Row {dropped['index'] + 1} ({rec_id or 'NO ID'}): {dropped['reason']}"
            )
    if change_notes:
        report_lines.append("-" * 60)
        report_lines.append("Cleaning log:")
        report_lines.extend(f"    {note}" for note in change_notes)
    report_lines.append("=" * 60)
    return "\n".join(report_lines)
