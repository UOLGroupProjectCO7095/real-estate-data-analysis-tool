import copy
import os
from collections import Counter
from typing import Any, Dict, List, Optional, Tuple, Union

from .common import (
    DATA_DIR,
    DEFAULT_DATA_FILE,
    OPTIONAL_FIELDS,
    OUTPUT_FILE,
    REQUIRED_FIELDS,
    load_properties,
    save_properties,
)
from .us1_property_record_validation import validate_record
from .us4_property_data_cleaning import clean_record
from .us5_data_format_standardisation import standardise_record
from .us6_property_category_classification import classify_property
from .us8_property_location_standardisation import standardise_location_record

DEFAULT_ORIGINAL_FILE = os.path.join(DATA_DIR, "original_properties.csv")
DEFAULT_PROCESSED_FILE = OUTPUT_FILE
CLASSIFICATION_FIELDS = ["category", "listing_type", "price_band", "size_band"]

STATUS_COLLECTED = "collected"
STATUS_CLEANED = "cleaned"
STATUS_VALIDATED = "validated"
STATUS_PROCESSED = "processed"
STATUS_REJECTED = "rejected"


def _build_reference_code(row_idx: int) -> str:
    return f"ORIG-{row_idx + 1:04d}"


def retrieve_collected_records(
    source: Optional[Union[str, List[Dict[str, Any]]]] = None,
) -> List[Dict[str, Any]]:
    if isinstance(source, list):
        return copy.deepcopy(source)
    return load_properties(source or DEFAULT_DATA_FILE)


def store_original_records(
    records: List[Dict[str, Any]],
    output_path: Optional[str] = None,
) -> str:
    """Save untouched original rows with a generated source_ref_id for lineage tracking."""
    destination_csv = output_path or DEFAULT_ORIGINAL_FILE
    tagged_originals: List[Dict[str, Any]] = []
    for row_idx, raw_record in enumerate(records):
        cloned_row = copy.deepcopy(raw_record)
        cloned_row.setdefault("source_ref_id", _build_reference_code(row_idx))
        tagged_originals.append(cloned_row)
    header_cols = ["source_ref_id"] + [col for col in REQUIRED_FIELDS if col != "source_ref_id"]
    for cloned_row in tagged_originals:
        header_cols.extend(col_key for col_key in cloned_row if col_key not in header_cols)
    return save_properties(tagged_originals, destination_csv, fields=header_cols)


def track_processing_status(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    lifecycle_records: List[Dict[str, Any]] = []
    for row_idx, raw_input in enumerate(records):
        lineage_code = _build_reference_code(row_idx)
        if not isinstance(raw_input, dict):
            lifecycle_records.append({
                "source_ref_id": lineage_code,
                "original_index": row_idx,
                "original_property_id": None,
                "processed_property_id": None,
                "status": STATUS_REJECTED,
                "stages": [STATUS_COLLECTED, STATUS_REJECTED],
                "errors": ["record must be a dictionary"],
                "original_record": copy.deepcopy(raw_input),
                "processed_record": None,
            })
            continue

        untouched_copy = copy.deepcopy(raw_input)
        visited_stages = [STATUS_COLLECTED]

        fmt_row, _ = standardise_record(untouched_copy)
        loc_row = standardise_location_record(fmt_row)
        sanitised_row = clean_record(loc_row)

        # Keep formatted text fields while letting clean_record null out bad numbers
        for req_col in REQUIRED_FIELDS:
            if sanitised_row.get(req_col) is None and loc_row.get(req_col) is not None:
                if req_col not in ("price", "bedrooms", "bathrooms"):
                    sanitised_row[req_col] = loc_row[req_col]
        if fmt_row.get("property_id"):
            sanitised_row["property_id"] = fmt_row["property_id"]
        if fmt_row.get("property_type"):
            sanitised_row["property_type"] = fmt_row["property_type"]
        if loc_row.get("location"):
            sanitised_row["location"] = loc_row["location"]
        if fmt_row.get("listing_url"):
            sanitised_row["listing_url"] = fmt_row["listing_url"]
        visited_stages.append(STATUS_CLEANED)

        verdict = validate_record(sanitised_row)
        if verdict["is_valid"]:
            visited_stages.extend([STATUS_VALIDATED, STATUS_PROCESSED])
            final_row = classify_property(sanitised_row)
            final_row["source_ref_id"] = lineage_code
            final_row["processing_status"] = STATUS_PROCESSED
            lifecycle_records.append({
                "source_ref_id": lineage_code,
                "original_index": row_idx,
                "original_property_id": untouched_copy.get("property_id") or None,
                "processed_property_id": final_row.get("property_id") or None,
                "status": STATUS_PROCESSED,
                "stages": visited_stages,
                "errors": [],
                "original_record": untouched_copy,
                "processed_record": final_row,
            })
        else:
            visited_stages.append(STATUS_REJECTED)
            lifecycle_records.append({
                "source_ref_id": lineage_code,
                "original_index": row_idx,
                "original_property_id": untouched_copy.get("property_id") or None,
                "processed_property_id": sanitised_row.get("property_id") or None,
                "status": STATUS_REJECTED,
                "stages": visited_stages,
                "errors": verdict["errors"],
                "original_record": untouched_copy,
                "processed_record": None,
            })
    return lifecycle_records


def get_status_summary(tracked_entries: List[Dict[str, Any]]) -> Dict[str, int]:
    status_tally = Counter(item.get("status", "unknown") for item in tracked_entries)
    return {
        "total": len(tracked_entries),
        STATUS_PROCESSED: status_tally.get(STATUS_PROCESSED, 0),
        STATUS_REJECTED: status_tally.get(STATUS_REJECTED, 0),
    }


def link_original_and_processed(
    tracked_entries: List[Dict[str, Any]],
) -> Dict[str, Dict[str, Any]]:
    lineage_map: Dict[str, Dict[str, Any]] = {}
    for lifecycle_item in tracked_entries:
        lineage_code = lifecycle_item["source_ref_id"]
        lineage_map[lineage_code] = {
            "source_ref_id": lineage_code,
            "original_index": lifecycle_item["original_index"],
            "original_property_id": lifecycle_item["original_property_id"],
            "processed_property_id": lifecycle_item["processed_property_id"],
            "status": lifecycle_item["status"],
            "original_record": copy.deepcopy(lifecycle_item["original_record"]),
            "processed_record": copy.deepcopy(lifecycle_item["processed_record"]),
        }
    return lineage_map


def get_record_reference(
    references: Dict[str, Dict[str, Any]],
    identifier: str,
) -> Optional[Dict[str, Any]]:
    if identifier in references:
        return copy.deepcopy(references[identifier])
    for linked_entry in references.values():
        if identifier in (
            linked_entry.get("processed_property_id"),
            linked_entry.get("original_property_id"),
        ):
            return copy.deepcopy(linked_entry)
    return None


def save_processed_records(
    records_or_tracked: List[Dict[str, Any]],
    output_path: Optional[str] = None,
) -> Tuple[str, List[Dict[str, Any]]]:
    destination_csv = output_path or DEFAULT_PROCESSED_FILE
    if (
        records_or_tracked
        and isinstance(records_or_tracked[0], dict)
        and "processed_record" in records_or_tracked[0]
    ):
        lifecycle_list = records_or_tracked
    else:
        lifecycle_list = track_processing_status(records_or_tracked)

    ready_records = [
        copy.deepcopy(item["processed_record"])
        for item in lifecycle_list
        if item.get("status") == STATUS_PROCESSED and item.get("processed_record") is not None
    ]
    present_area_cols = [
        opt_col for opt_col in OPTIONAL_FIELDS
        if any(opt_col in row for row in ready_records)
    ]
    export_cols = (
        list(REQUIRED_FIELDS)
        + present_area_cols
        + CLASSIFICATION_FIELDS
        + ["source_ref_id", "processing_status"]
    )
    written_path = save_properties(ready_records, destination_csv, fields=export_cols)
    return written_path, ready_records


def retrieve_processed_records(
    source: Optional[Union[str, List[Dict[str, Any]]]] = None,
    property_type: Optional[str] = None,
    location: Optional[str] = None,
) -> List[Dict[str, Any]]:
    if isinstance(source, list):
        if source and isinstance(source[0], dict) and "processed_record" in source[0]:
            matched_rows = [
                copy.deepcopy(item["processed_record"])
                for item in source
                if item.get("status") == STATUS_PROCESSED and item.get("processed_record") is not None
            ]
        elif source and isinstance(source[0], dict) and source[0].get("processing_status") == STATUS_PROCESSED:
            matched_rows = [
                copy.deepcopy(row) for row in source if row.get("processing_status") == STATUS_PROCESSED
            ]
        else:
            lifecycle_list = track_processing_status(source)
            matched_rows = [
                copy.deepcopy(item["processed_record"])
                for item in lifecycle_list
                if item.get("status") == STATUS_PROCESSED and item.get("processed_record") is not None
            ]
    else:
        loaded_csv = load_properties(source or DEFAULT_PROCESSED_FILE)
        matched_rows = [
            row for row in loaded_csv
            if row.get("processing_status", STATUS_PROCESSED) == STATUS_PROCESSED
        ]

    if property_type:
        type_query = property_type.strip().lower()
        matched_rows = [
            row for row in matched_rows
            if str(row.get("property_type", "")).strip().lower() == type_query
        ]
    if location:
        loc_query = location.strip().lower()
        matched_rows = [
            row for row in matched_rows
            if loc_query in str(row.get("location", "")).strip().lower()
        ]
    return matched_rows


class ProcessedPropertyManager:
    def __init__(
        self,
        original_store_path: Optional[str] = None,
        processed_store_path: Optional[str] = None,
    ) -> None:
        self.original_store_path = original_store_path or DEFAULT_ORIGINAL_FILE
        self.processed_store_path = processed_store_path or DEFAULT_PROCESSED_FILE
        self.original_records: List[Dict[str, Any]] = []
        self.tracked_entries: List[Dict[str, Any]] = []
        self.references: Dict[str, Dict[str, Any]] = {}

    def ingest_and_process(
        self,
        source: Optional[Union[str, List[Dict[str, Any]]]] = None,
        persist: bool = True,
    ) -> Dict[str, int]:
        self.original_records = retrieve_collected_records(source)
        self.tracked_entries = track_processing_status(self.original_records)
        self.references = link_original_and_processed(self.tracked_entries)
        if persist:
            store_original_records(self.original_records, self.original_store_path)
            save_processed_records(self.tracked_entries, self.processed_store_path)
        return get_status_summary(self.tracked_entries)

    def get_reference(self, identifier: str) -> Optional[Dict[str, Any]]:
        return get_record_reference(self.references, identifier)

    def get_processed(
        self,
        property_type: Optional[str] = None,
        location: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        return retrieve_processed_records(
            self.tracked_entries, property_type=property_type, location=location
        )


def generate_data_management_report(records: List[Dict[str, Any]]) -> str:
    lifecycle_list = track_processing_status(records)
    counts_by_status = get_status_summary(lifecycle_list)
    report_lines = [
        "=" * 65,
        "PROCESSED PROPERTY DATA MANAGEMENT REPORT (User Story 9)",
        "=" * 65,
        f"Collected records retrieved : {counts_by_status['total']}",
        f"Processed & ready records   : {counts_by_status[STATUS_PROCESSED]}",
        f"Rejected records            : {counts_by_status[STATUS_REJECTED]}",
        "-" * 65,
        f"{'Ref ID':<12} | {'Original ID':<20} | {'Processed ID':<20} | {'Status'}",
        "-" * 65,
    ]
    for item in lifecycle_list:
        raw_id_col = str(item["original_property_id"] or "NO ID")[:19]
        clean_id_col = str(item["processed_property_id"] or "-")[:19]
        report_lines.append(
            f"{item['source_ref_id']:<12} | {raw_id_col:<20} | {clean_id_col:<20} | {item['status']}"
        )
    report_lines.append("=" * 65)
    return "\n".join(report_lines)
