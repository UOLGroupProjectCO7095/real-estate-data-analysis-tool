import math
from typing import Any, Dict, List, Optional

from .common import MISSING_TOKENS, OPTIONAL_FIELDS, REQUIRED_FIELDS


def is_missing(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, float) and math.isnan(value):
        return True
    if isinstance(value, str) and value.strip().lower() in MISSING_TOKENS:
        return True
    return False


def find_missing_fields(
    record: Dict[str, Any],
    fields: Optional[List[str]] = None,
) -> List[str]:
    target_fields = fields or REQUIRED_FIELDS
    if not isinstance(record, dict):
        return list(target_fields)
    return [col_name for col_name in target_fields if is_missing(record.get(col_name))]


def identify_incomplete_records(
    records: List[Dict[str, Any]],
    fields: Optional[List[str]] = None,
) -> List[Dict[str, Any]]:
    incomplete_rows: List[Dict[str, Any]] = []
    for row_idx, property_row in enumerate(records):
        absent_cols = find_missing_fields(property_row, fields)
        if absent_cols:
            prop_id = property_row.get("property_id") if isinstance(property_row, dict) else None
            incomplete_rows.append({
                "index": row_idx,
                "row": row_idx + 1,
                "property_id": None if is_missing(prop_id) else prop_id,
                "missing_fields": absent_cols,
            })
    return incomplete_rows


def missing_field_summary(
    records: List[Dict[str, Any]],
    fields: Optional[List[str]] = None,
) -> Dict[str, int]:
    target_fields = fields or REQUIRED_FIELDS
    missing_counts = {col_name: 0 for col_name in target_fields}
    for property_row in records:
        for absent_col in find_missing_fields(property_row, target_fields):
            missing_counts[absent_col] += 1
    return missing_counts


def completeness_percentage(
    records: List[Dict[str, Any]],
    fields: Optional[List[str]] = None,
) -> float:
    target_fields = fields or REQUIRED_FIELDS
    cell_total = len(records) * len(target_fields)
    if cell_total == 0:
        return 100.0
    empty_cell_total = sum(missing_field_summary(records, target_fields).values())
    return round((cell_total - empty_cell_total) / cell_total * 100, 2)


def generate_missing_data_report(records: List[Dict[str, Any]]) -> str:
    incomplete_rows = identify_incomplete_records(records)
    missing_counts = missing_field_summary(records)
    # Only include floor-area counts in the report if the dataset actually carries those columns
    active_area_fields = [
        opt_col for opt_col in OPTIONAL_FIELDS
        if any(isinstance(row, dict) and opt_col in row for row in records)
    ]
    report_lines = [
        "=" * 60,
        "MISSING DATA IDENTIFICATION REPORT (User Story 3)",
        "=" * 60,
        f"Total records       : {len(records)}",
        f"Complete records    : {len(records) - len(incomplete_rows)}",
        f"Incomplete records  : {len(incomplete_rows)}",
        f"Data completeness   : {completeness_percentage(records):.2f}%",
        "-" * 60,
        "Missing values per field:",
    ]
    report_lines.extend(
        f"    {col_name:<14}: {col_count}" for col_name, col_count in missing_counts.items()
    )
    if active_area_fields:
        area_missing_counts = missing_field_summary(records, active_area_fields)
        report_lines.append("-" * 60)
        report_lines.append("Optional floor-area fields missing:")
        report_lines.extend(
            f"    {col_name:<14}: {col_count}"
            for col_name, col_count in area_missing_counts.items()
        )
    if incomplete_rows:
        report_lines.append("-" * 60)
        for incomplete_item in incomplete_rows:
            report_lines.append(
                f"Row {incomplete_item['row']} ({incomplete_item['property_id'] or 'NO ID'}): "
                f"{', '.join(incomplete_item['missing_fields'])}"
            )
    report_lines.append("=" * 60)
    return "\n".join(report_lines)
