"""
User Story 9: Processed Property Data Management.

Acceptance Criteria:
1. The system should retrieve collected property records for processing.
2. The system should store original property records separately from processed records.
3. The system should save validated and cleaned property records.
4. The system should maintain references between original and processed property records.
5. The system should track the processing status of property records.
6. The system should allow users to retrieve processed property records for further analysis.
"""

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


def _make_ref_id(index: int) -> str:
    return f"ORIG-{index + 1:04d}"


# --------------------------------------------------------------------------- AC1
def retrieve_collected_records(
    source: Optional[Union[str, List[Dict[str, Any]]]] = None,
) -> List[Dict[str, Any]]:
    """Retrieve collected property records from an in-memory list or CSV file path."""
    if isinstance(source, list):
        return copy.deepcopy(source)
    return load_properties(source or DEFAULT_DATA_FILE)


# --------------------------------------------------------------------------- AC2
def store_original_records(
    records: List[Dict[str, Any]],
    output_path: Optional[str] = None,
) -> str:
    """Store untouched original property records separately from processed records."""
    target = output_path or DEFAULT_ORIGINAL_FILE
    annotated: List[Dict[str, Any]] = []
    for index, record in enumerate(records):
        row = copy.deepcopy(record)
        row.setdefault("source_ref_id", _make_ref_id(index))
        annotated.append(row)
    fields = ["source_ref_id"] + [f for f in REQUIRED_FIELDS if f != "source_ref_id"]
    for row in annotated:
        fields.extend(k for k in row if k not in fields)
    return save_properties(annotated, target, fields=fields)


# --------------------------------------------------------------------------- AC4 & AC5
def track_processing_status(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Process records through standardisation, cleaning, and validation while tracking status and references."""
    tracked: List[Dict[str, Any]] = []
    for index, original in enumerate(records):
        ref_id = _make_ref_id(index)
        if not isinstance(original, dict):
            tracked.append({
                "source_ref_id": ref_id,
                "original_index": index,
                "original_property_id": None,
                "processed_property_id": None,
                "status": STATUS_REJECTED,
                "stages": [STATUS_COLLECTED, STATUS_REJECTED],
                "errors": ["record must be a dictionary"],
                "original_record": copy.deepcopy(original),
                "processed_record": None,
            })
            continue

        orig_copy = copy.deepcopy(original)
        stages = [STATUS_COLLECTED]

        standardised, _ = standardise_record(orig_copy)
        loc_standardised = standardise_location_record(standardised)
        cleaned = clean_record(loc_standardised)
        # Preserve standardised format fields alongside cleaned numeric types
        for field in REQUIRED_FIELDS:
            if cleaned.get(field) is None and loc_standardised.get(field) is not None:
                # Keep None for invalid numbers identified by clean_record
                if field not in ("price", "bedrooms", "bathrooms"):
                    cleaned[field] = loc_standardised[field]
        if standardised.get("property_id"):
            cleaned["property_id"] = standardised["property_id"]
        if standardised.get("property_type"):
            cleaned["property_type"] = standardised["property_type"]
        if loc_standardised.get("location"):
            cleaned["location"] = loc_standardised["location"]
        if standardised.get("listing_url"):
            cleaned["listing_url"] = standardised["listing_url"]
        stages.append(STATUS_CLEANED)

        validation = validate_record(cleaned)
        if validation["is_valid"]:
            stages.extend([STATUS_VALIDATED, STATUS_PROCESSED])
            processed_rec = classify_property(cleaned)
            processed_rec["source_ref_id"] = ref_id
            processed_rec["processing_status"] = STATUS_PROCESSED
            tracked.append({
                "source_ref_id": ref_id,
                "original_index": index,
                "original_property_id": orig_copy.get("property_id") or None,
                "processed_property_id": processed_rec.get("property_id") or None,
                "status": STATUS_PROCESSED,
                "stages": stages,
                "errors": [],
                "original_record": orig_copy,
                "processed_record": processed_rec,
            })
        else:
            stages.append(STATUS_REJECTED)
            tracked.append({
                "source_ref_id": ref_id,
                "original_index": index,
                "original_property_id": orig_copy.get("property_id") or None,
                "processed_property_id": cleaned.get("property_id") or None,
                "status": STATUS_REJECTED,
                "stages": stages,
                "errors": validation["errors"],
                "original_record": orig_copy,
                "processed_record": None,
            })
    return tracked


def get_status_summary(tracked_entries: List[Dict[str, Any]]) -> Dict[str, int]:
    """Return counts of records by their current processing status."""
    counts = Counter(entry.get("status", "unknown") for entry in tracked_entries)
    return {
        "total": len(tracked_entries),
        STATUS_PROCESSED: counts.get(STATUS_PROCESSED, 0),
        STATUS_REJECTED: counts.get(STATUS_REJECTED, 0),
    }


def link_original_and_processed(
    tracked_entries: List[Dict[str, Any]],
) -> Dict[str, Dict[str, Any]]:
    """Build a reference index mapping each source_ref_id to its original and processed records."""
    references: Dict[str, Dict[str, Any]] = {}
    for entry in tracked_entries:
        ref_id = entry["source_ref_id"]
        references[ref_id] = {
            "source_ref_id": ref_id,
            "original_index": entry["original_index"],
            "original_property_id": entry["original_property_id"],
            "processed_property_id": entry["processed_property_id"],
            "status": entry["status"],
            "original_record": copy.deepcopy(entry["original_record"]),
            "processed_record": copy.deepcopy(entry["processed_record"]),
        }
    return references


def get_record_reference(
    references: Dict[str, Dict[str, Any]],
    identifier: str,
) -> Optional[Dict[str, Any]]:
    """Look up a linked original/processed record pair by source_ref_id or property_id."""
    if identifier in references:
        return copy.deepcopy(references[identifier])
    for ref in references.values():
        if identifier in (ref.get("processed_property_id"), ref.get("original_property_id")):
            return copy.deepcopy(ref)
    return None


# --------------------------------------------------------------------------- AC3
def save_processed_records(
    records_or_tracked: List[Dict[str, Any]],
    output_path: Optional[str] = None,
) -> Tuple[str, List[Dict[str, Any]]]:
    """Save validated and cleaned property records to CSV; return (saved_path, saved_records)."""
    target = output_path or DEFAULT_PROCESSED_FILE
    if records_or_tracked and isinstance(records_or_tracked[0], dict) and "processed_record" in records_or_tracked[0]:
        tracked = records_or_tracked
    else:
        tracked = track_processing_status(records_or_tracked)

    valid_processed = [
        copy.deepcopy(entry["processed_record"])
        for entry in tracked
        if entry.get("status") == STATUS_PROCESSED and entry.get("processed_record") is not None
    ]
    optional_cols = [
        f for f in OPTIONAL_FIELDS
        if any(f in rec for rec in valid_processed)
    ]
    fields = list(REQUIRED_FIELDS) + optional_cols + CLASSIFICATION_FIELDS + ["source_ref_id", "processing_status"]
    saved_path = save_properties(valid_processed, target, fields=fields)
    return saved_path, valid_processed


# --------------------------------------------------------------------------- AC6
def retrieve_processed_records(
    source: Optional[Union[str, List[Dict[str, Any]]]] = None,
    property_type: Optional[str] = None,
    location: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Retrieve only validated & processed records for further analysis, with optional filtering."""
    if isinstance(source, list):
        if source and isinstance(source[0], dict) and "processed_record" in source[0]:
            records = [
                copy.deepcopy(e["processed_record"])
                for e in source
                if e.get("status") == STATUS_PROCESSED and e.get("processed_record") is not None
            ]
        elif source and isinstance(source[0], dict) and source[0].get("processing_status") == STATUS_PROCESSED:
            records = [copy.deepcopy(r) for r in source if r.get("processing_status") == STATUS_PROCESSED]
        else:
            tracked = track_processing_status(source)
            records = [
                copy.deepcopy(e["processed_record"])
                for e in tracked
                if e.get("status") == STATUS_PROCESSED and e.get("processed_record") is not None
            ]
    else:
        raw_loaded = load_properties(source or DEFAULT_PROCESSED_FILE)
        records = [
            r for r in raw_loaded
            if r.get("processing_status", STATUS_PROCESSED) == STATUS_PROCESSED
        ]

    if property_type:
        wanted_type = property_type.strip().lower()
        records = [r for r in records if str(r.get("property_type", "")).strip().lower() == wanted_type]
    if location:
        wanted_loc = location.strip().lower()
        records = [r for r in records if wanted_loc in str(r.get("location", "")).strip().lower()]
    return records


class ProcessedPropertyManager:
    """Manages original records, processed records, references, and processing statuses."""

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
        """Retrieve collected records, store originals separately, process, link, and optionally persist."""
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
    """Generate a summary report of processed property data management and record statuses."""
    tracked = track_processing_status(records)
    summary = get_status_summary(tracked)
    lines = [
        "=" * 65,
        "PROCESSED PROPERTY DATA MANAGEMENT REPORT (User Story 9)",
        "=" * 65,
        f"Collected records retrieved : {summary['total']}",
        f"Processed & ready records   : {summary[STATUS_PROCESSED]}",
        f"Rejected records            : {summary[STATUS_REJECTED]}",
        "-" * 65,
        f"{'Ref ID':<12} | {'Original ID':<20} | {'Processed ID':<20} | {'Status'}",
        "-" * 65,
    ]
    for entry in tracked:
        orig_id = str(entry["original_property_id"] or "NO ID")[:19]
        proc_id = str(entry["processed_property_id"] or "-")[:19]
        lines.append(
            f"{entry['source_ref_id']:<12} | {orig_id:<20} | {proc_id:<20} | {entry['status']}"
        )
    lines.append("=" * 65)
    return "\n".join(lines)
