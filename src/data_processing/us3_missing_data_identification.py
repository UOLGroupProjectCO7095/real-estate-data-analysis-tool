"""
User Story 3: Missing Data Identification.

Detects missing values (including placeholder tokens such as 'N/A')
in property records and summarises data completeness.
"""

import math
from typing import Any, Dict, List, Optional

from .common import MISSING_TOKENS, OPTIONAL_FIELDS, REQUIRED_FIELDS


# --------------------------------------------------------------------------- AC1
def is_missing(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, float) and math.isnan(value):
        return True
    if isinstance(value, str) and value.strip().lower() in MISSING_TOKENS:
        return True
    return False


# --------------------------------------------------------------------------- AC2
def find_missing_fields(record: Dict[str, Any], fields: Optional[List[str]] = None) -> List[str]:
    fields = fields or REQUIRED_FIELDS
    if not isinstance(record, dict):
        return list(fields)
    return [f for f in fields if is_missing(record.get(f))]


# --------------------------------------------------------------------------- AC3
def identify_incomplete_records(records: List[Dict[str, Any]],
                                fields: Optional[List[str]] = None) -> List[Dict[str, Any]]:
    incomplete = []
    for index, record in enumerate(records):
        missing = find_missing_fields(record, fields)
        if missing:
            pid = record.get("property_id") if isinstance(record, dict) else None
            incomplete.append({
                "index": index,
                "row": index + 1,
                "property_id": None if is_missing(pid) else pid,
                "missing_fields": missing,
            })
    return incomplete


# --------------------------------------------------------------------------- AC4
def missing_field_summary(records: List[Dict[str, Any]],
                          fields: Optional[List[str]] = None) -> Dict[str, int]:
    fields = fields or REQUIRED_FIELDS
    summary = {f: 0 for f in fields}
    for record in records:
        for f in find_missing_fields(record, fields):
            summary[f] += 1
    return summary


# --------------------------------------------------------------------------- AC5
def completeness_percentage(records: List[Dict[str, Any]],
                            fields: Optional[List[str]] = None) -> float:
    """Percentage of filled cells across all required fields (100.0 for an empty dataset)."""
    fields = fields or REQUIRED_FIELDS
    total_cells = len(records) * len(fields)
    if total_cells == 0:
        return 100.0
    missing_cells = sum(missing_field_summary(records, fields).values())
    return round((total_cells - missing_cells) / total_cells * 100, 2)


# --------------------------------------------------------------------------- AC6
def generate_missing_data_report(records: List[Dict[str, Any]]) -> str:
    incomplete = identify_incomplete_records(records)
    summary = missing_field_summary(records)
    present_optional = [
        f for f in OPTIONAL_FIELDS
        if any(isinstance(r, dict) and f in r for r in records)
    ]
    lines = [
        "=" * 60,
        "MISSING DATA IDENTIFICATION REPORT (User Story 3)",
        "=" * 60,
        f"Total records       : {len(records)}",
        f"Complete records    : {len(records) - len(incomplete)}",
        f"Incomplete records  : {len(incomplete)}",
        f"Data completeness   : {completeness_percentage(records):.2f}%",
        "-" * 60,
        "Missing values per field:",
    ]
    lines.extend(f"    {field:<14}: {count}" for field, count in summary.items())
    if present_optional:
        opt_summary = missing_field_summary(records, present_optional)
        lines.append("-" * 60)
        lines.append("Optional floor-area fields missing:")
        lines.extend(f"    {field:<14}: {count}" for field, count in opt_summary.items())
    if incomplete:
        lines.append("-" * 60)
        for entry in incomplete:
            lines.append(f"Row {entry['row']} ({entry['property_id'] or 'NO ID'}): "
                         f"{', '.join(entry['missing_fields'])}")
    lines.append("=" * 60)
    return "\n".join(lines)
