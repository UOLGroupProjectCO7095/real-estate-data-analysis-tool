"""
Command-line runner for the six user stories.

    python -m src.user_stories                 # interactive menu
    python -m src.user_stories --story 3       # one user story report
    python -m src.user_stories --pipeline      # full pipeline -> Data/processed_properties.csv
    python -m src.user_stories --file Data/properties.csv --story 1

Pipeline: Missing data (US3) -> Standardisation (US5) -> Cleaning (US4)
          -> Duplicates (US2) -> Validation (US1) -> Classification (US6)
"""

import argparse

from .common import DEFAULT_DATA_FILE, OUTPUT_FILE, load_properties, save_properties
from .us1_property_record_validation import generate_validation_report, validate_records
from .us2_duplicate_property_detection import generate_duplicate_report, remove_duplicates
from .us3_missing_data_identification import generate_missing_data_report
from .us4_property_data_cleaning import clean_records, generate_cleaning_report
from .us5_data_format_standardisation import generate_standardisation_report, standardise_records
from .us6_property_category_classification import classify_records, generate_classification_report

STORIES = {
    "1": ("Property Record Validation", generate_validation_report),
    "2": ("Duplicate Property Detection", generate_duplicate_report),
    "3": ("Missing Data Identification", generate_missing_data_report),
    "4": ("Property Data Cleaning", generate_cleaning_report),
    "5": ("Data Format Standardisation", generate_standardisation_report),
    "6": ("Property Category Classification", generate_classification_report),
}


def run_pipeline(records, output_file=OUTPUT_FILE):
    print(generate_missing_data_report(records))

    standardised, issues = standardise_records(records)
    print(f"\n[US5] Standardisation: {len(standardised)} records, {len(issues)} with values left for cleaning")

    cleaned, removed, _ = clean_records(standardised)
    print(f"[US4] Cleaning: {len(cleaned)} kept, {len(removed)} removed")
    for entry in removed:
        print(f"      - {entry['record'].get('property_id') or 'NO ID'}: {entry['reason']}")

    unique, duplicates = remove_duplicates(cleaned)
    print(f"[US2] Duplicates: {len(duplicates)} removed, {len(unique)} unique")
    for record in duplicates:
        print(f"      - {record.get('property_id')}")

    valid, invalid = validate_records(unique)
    print(f"[US1] Validation: {len(valid)} valid, {len(invalid)} invalid")
    for entry in invalid:
        print(f"      - {entry['record'].get('property_id')}: {'; '.join(entry['errors'])}")

    classified = classify_records(valid)
    print()
    print(generate_classification_report(valid))

    if output_file:
        print(f"\nProcessed dataset saved to: {save_properties(classified, output_file)}")
    return classified


def interactive(records):
    while True:
        print("\n" + "=" * 60)
        print("PROPERTY DATA PROCESSING - USER STORIES")
        print("=" * 60)
        for key, (name, _) in STORIES.items():
            print(f" {key}. User Story {key}: {name}")
        print(" 7. Run full processing pipeline")
        print(" 0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "0":
            break
        if choice in STORIES:
            print(STORIES[choice][1](records))
        elif choice == "7":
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
