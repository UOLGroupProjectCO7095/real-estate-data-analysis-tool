import argparse
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
if __package__ in (None, ""):
    __package__ = "src.data_processing"

from .common import (
    DEFAULT_DATA_FILE,
    OPTIONAL_FIELDS,
    OUTPUT_FILE,
    REQUIRED_FIELDS,
    load_properties,
    save_properties,
)
from .us1_property_record_validation import generate_validation_report, validate_records
from .us2_duplicate_property_detection import generate_duplicate_report, remove_duplicates
from .us3_missing_data_identification import generate_missing_data_report
from .us4_property_data_cleaning import (
    clean_records,
    generate_cleaning_report,
    store_cleaned_records,
)
from .us5_data_format_standardisation import (
    generate_standardisation_report,
    standardise_records,
    store_standardised_records,
)
from .us6_property_category_classification import classify_records, generate_classification_report
from .us7_property_price_validation import (
    filter_valid_price_records,
    generate_price_validation_report,
)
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
    """Run all nine processing stages in order and write out the final dataset."""
    lineage_by_pos = {
        row_pos: f"ORIG-{row_pos + 1:04d}" for row_pos in range(len(records))
    }

    if output_file:
        store_original_records(records)
    print(generate_missing_data_report(records))

    formatted_rows, format_warnings = standardise_records(records)
    print(
        f"\n[US5] Standardisation: {len(formatted_rows)} records, "
        f"{len(format_warnings)} with values left for cleaning"
    )
    if output_file:
        store_standardised_records(formatted_rows)

    location_ready_rows = standardise_location_records(formatted_rows)
    print(f"[US8] Location Standardisation: {len(location_ready_rows)} records standardised")

    sanitised_rows, dropped_rows, _ = clean_records(location_ready_rows)
    print(f"[US4] Cleaning: {len(sanitised_rows)} kept, {len(dropped_rows)} removed")
    for dropped_item in dropped_rows:
        print(f"      - {dropped_item['record'].get('property_id') or 'NO ID'}: {dropped_item['reason']}")
    if output_file:
        store_cleaned_records(sanitised_rows)

    # Carry original row references forward so surviving records stay linked to originals
    dropped_positions = {dropped_item["index"] for dropped_item in dropped_rows}
    surviving_codes = [
        lineage_by_pos[pos] for pos in range(len(location_ready_rows)) if pos not in dropped_positions
    ]
    for row_obj, lineage_code in zip(sanitised_rows, surviving_codes):
        row_obj["_source_ref_id"] = lineage_code

    price_approved_rows, price_rejected_rows = filter_valid_price_records(sanitised_rows)
    print(f"[US7] Price Validation: {len(price_approved_rows)} valid, {len(price_rejected_rows)} flagged")

    # Pop the temporary key before duplicate checking so it doesn't interfere with exact-match checks
    code_by_identity = {
        id(row_obj): row_obj.pop("_source_ref_id", None) for row_obj in price_approved_rows
    }

    deduplicated_rows, duplicate_rows = remove_duplicates(price_approved_rows)
    print(f"[US2] Duplicates: {len(duplicate_rows)} removed, {len(deduplicated_rows)} unique")
    for dup_row in duplicate_rows:
        print(f"      - {dup_row.get('property_id')}")

    schema_valid_rows, schema_invalid_rows = validate_records(deduplicated_rows)
    print(f"[US1] Validation: {len(schema_valid_rows)} valid, {len(schema_invalid_rows)} invalid")
    for bad_item in schema_invalid_rows:
        print(f"      - {bad_item['record'].get('property_id')}: {'; '.join(bad_item['errors'])}")

    final_dataset = []
    for classified_row, source_valid_row in zip(classify_records(schema_valid_rows), schema_valid_rows):
        lineage_code = code_by_identity.get(id(source_valid_row))
        if lineage_code:
            classified_row["source_ref_id"] = lineage_code
        classified_row["processing_status"] = STATUS_PROCESSED
        final_dataset.append(classified_row)

    print()
    print(generate_classification_report(schema_valid_rows))
    print()
    print(generate_data_management_report(records))

    if output_file:
        included_area_cols = [
            opt_col for opt_col in OPTIONAL_FIELDS if any(opt_col in row for row in final_dataset)
        ]
        csv_columns = (
            list(REQUIRED_FIELDS)
            + included_area_cols
            + CLASSIFICATION_FIELDS
            + ["source_ref_id", "processing_status"]
        )
        saved_location = save_properties(final_dataset, output_file, fields=csv_columns)
        print(f"\nProcessed dataset saved to: {saved_location}")
    return final_dataset


def interactive(records):
    while True:
        print("\n" + "=" * 60)
        print("PROPERTY DATA PROCESSING - USER STORIES (1-9)")
        print("=" * 60)
        for story_key, (story_title, _) in STORIES.items():
            print(f" {story_key}. User Story {story_key}: {story_title}")
        print("10. Run full processing pipeline")
        print(" 0. Exit")
        selected_opt = input("Select an option: ").strip()
        if selected_opt == "0":
            break
        if selected_opt in STORIES:
            print(STORIES[selected_opt][1](records))
        elif selected_opt == "10":
            run_pipeline(records)
        else:
            print("Invalid option, please try again.")


def main(argv=None):
    cli_parser = argparse.ArgumentParser(description="Property Data Processing - User Stories")
    cli_parser.add_argument("--file", default=DEFAULT_DATA_FILE, help="CSV file of property records")
    cli_parser.add_argument("--story", choices=list(STORIES), help="run the report for one user story")
    cli_parser.add_argument("--pipeline", action="store_true", help="run the full processing pipeline")
    parsed_args = cli_parser.parse_args(argv)

    input_records = load_properties(parsed_args.file)
    print(f"Loaded {len(input_records)} records from {parsed_args.file}")
    if parsed_args.story:
        print(STORIES[parsed_args.story][1](input_records))
    elif parsed_args.pipeline:
        run_pipeline(input_records)
    else:
        interactive(input_records)


if __name__ == "__main__":
    main()
