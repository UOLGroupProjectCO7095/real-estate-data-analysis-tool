"""
Command-line runner for all nine Data Processing user stories.

    python -m src.data_processing                 # interactive menu
    python -m src.data_processing --story 7       # one user story report (1..9)
    python -m src.data_processing --pipeline      # full pipeline -> Data/processed_properties.csv
    python -m src.data_processing --file Data/properties.csv --story 1

Pipeline: Missing data (US3) -> Standardisation (US5) -> Location Standardisation (US8)
          -> Cleaning (US4) -> Price Validation (US7) -> Duplicates (US2)
          -> Validation (US1) -> Classification (US6) -> Data Management (US9)
"""

import argparse

from .common import DEFAULT_DATA_FILE, OPTIONAL_FIELDS, OUTPUT_FILE, REQUIRED_FIELDS, load_properties, save_properties
from .us1_property_record_validation import generate_validation_report, validate_records
from .us2_duplicate_property_detection import generate_duplicate_report, remove_duplicates
from .us3_missing_data_identification import generate_missing_data_report
from .us4_property_data_cleaning import clean_records, generate_cleaning_report, store_cleaned_records
from .us5_data_format_standardisation import (
    generate_standardisation_report,
    standardise_records,
    store_standardised_records,
)
from .us6_property_category_classification import classify_records, generate_classification_report
from .us7_property_price_validation import filter_valid_price_records, generate_price_validation_report
from .us8_property_location_standardisation import (
    generate_location_standardisation_report,
    standardise_location_records,
)
from .us9_processed_property_data_management import (
    CLASSIFICATION_FIELDS,
    STATUS_PROCESSED,
    generate_data_management_report,
    store_original_records,
)

STORIES = {
    "1": ("Property Record Validation", generate_validation_report),
    "2": ("Duplicate Property Detection", generate_duplicate_report),
    "3": ("Missing Data Identification", generate_missing_data_report),
    "4": ("Property Data Cleaning", generate_cleaning_report),
    "5": ("Data Format Standardisation", generate_standardisation_report),
    "6": ("Property Category Classification", generate_classification_report),
    "7": ("Property Price Validation", generate_price_validation_report),
    "8": ("Property Location Standardisation", generate_location_standardisation_report),
    "9": ("Processed Property Data Management", generate_data_management_report),
}


def run_pipeline(records, output_file=OUTPUT_FILE):
    # Attach source_ref_id to track original -> processed lineage across the pipeline (US9 AC4)
    tagged_inputs = []
    for idx, rec in enumerate(records):
        row = dict(rec) if isinstance(rec, dict) else rec
        if isinstance(row, dict):
            row.setdefault("source_ref_id", f"ORIG-{idx + 1:04d}")
        tagged_inputs.append(row)
    ref_by_index = {
        idx: f"ORIG-{idx + 1:04d}" for idx in range(len(records))
    }

    if output_file:
        store_original_records(records)
    print(generate_missing_data_report(records))

    standardised, issues = standardise_records(records)
    print(f"\n[US5] Standardisation: {len(standardised)} records, {len(issues)} with values left for cleaning")
    if output_file:
        store_standardised_records(standardised)

    loc_standardised = standardise_location_records(standardised)
    print(f"[US8] Location Standardisation: {len(loc_standardised)} records standardised")

    cleaned, removed, _ = clean_records(loc_standardised)
    print(f"[US4] Cleaning: {len(cleaned)} kept, {len(removed)} removed")
    for entry in removed:
        print(f"      - {entry['record'].get('property_id') or 'NO ID'}: {entry['reason']}")
    if output_file:
        store_cleaned_records(cleaned)

    # Map surviving cleaned records back to their original source_ref_id
    removed_indices = {entry["index"] for entry in removed}
    kept_refs = [ref_by_index[i] for i in range(len(loc_standardised)) if i not in removed_indices]
    for rec, ref_id in zip(cleaned, kept_refs):
        rec["_source_ref_id"] = ref_id

    price_valid, price_flagged = filter_valid_price_records(cleaned)
    print(f"[US7] Price Validation: {len(price_valid)} valid, {len(price_flagged)} flagged")

    # Strip temporary _source_ref_id before duplicate comparison & schema validation, keeping mapping
    ref_lookup = {id(rec): rec.pop("_source_ref_id", None) for rec in price_valid}

    unique, duplicates = remove_duplicates(price_valid)
    print(f"[US2] Duplicates: {len(duplicates)} removed, {len(unique)} unique")
    for record in duplicates:
        print(f"      - {record.get('property_id')}")

    valid, invalid = validate_records(unique)
    print(f"[US1] Validation: {len(valid)} valid, {len(invalid)} invalid")
    for entry in invalid:
        print(f"      - {entry['record'].get('property_id')}: {'; '.join(entry['errors'])}")

    classified = []
    for rec, orig_valid in zip(classify_records(valid), valid):
        ref_id = ref_lookup.get(id(orig_valid))
        if ref_id:
            rec["source_ref_id"] = ref_id
        rec["processing_status"] = STATUS_PROCESSED
        classified.append(rec)

    print()
    print(generate_classification_report(valid))
    print()
    print(generate_data_management_report(records))

    if output_file:
        optional_cols = [f for f in OPTIONAL_FIELDS if any(f in r for r in classified)]
        out_fields = list(REQUIRED_FIELDS) + optional_cols + CLASSIFICATION_FIELDS + ["source_ref_id", "processing_status"]
        print(f"\nProcessed dataset saved to: {save_properties(classified, output_file, fields=out_fields)}")
    return classified


def interactive(records):
    while True:
        print("\n" + "=" * 60)
        print("PROPERTY DATA PROCESSING - USER STORIES (1-9)")
        print("=" * 60)
        for key, (name, _) in STORIES.items():
            print(f" {key}. User Story {key}: {name}")
        print("10. Run full processing pipeline")
        print(" 0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "0":
            break
        if choice in STORIES:
            print(STORIES[choice][1](records))
        elif choice == "10":
            run_pipeline(records)
        else:
            print("Invalid option, please try again.")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Property Data Processing - User Stories")
    parser.add_argument("--file", default=DEFAULT_DATA_FILE, help="CSV file of property records")
    parser.add_argument("--story", choices=list(STORIES), help="run the report for one user story")
    parser.add_argument("--pipeline", action="store_true", help="run the full processing pipeline")
    args = parser.parse_args(argv)

    records = load_properties(args.file)
    print(f"Loaded {len(records)} records from {args.file}")
    if args.story:
        print(STORIES[args.story][1](records))
    elif args.pipeline:
        run_pipeline(records)
    else:
        interactive(records)


if __name__ == "__main__":
    main()
