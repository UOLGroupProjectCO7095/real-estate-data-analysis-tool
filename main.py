"""
Main Entry Point - Real Estate Data Collection and Analysis Tool.
Interactive Text-Based Console Application (Data Processing Module).
"""

import csv
import os
import sys
from src.cli import (
    handle_view_collection_history,
    handle_manage_collection_errors,
    handle_manage_collection_schedule,
    handle_extract_property_prices,
    handle_extract_property_locations,
    handle_extract_property_specifications,
    handle_import_csv_data,
    handle_manage_property_data_sources,
    handle_run_automated_collection,
    main as data_collection_cli,
)
import unittest
from typing import Any, Dict, List

from src.data_cleaning import (
    check_listing_url_format,
    check_property_id_format,
    check_property_type_format,
    check_required_fields,
    check_room_count_format,
    compare_property_records,
    display_missing_information,
    extract_details_from_url,
    filter_valid_records,
    flag_duplicate_property_records,
    format_comparison_table,
    format_executive_summary_report,
    format_student_property_details,
    generate_duplicate_report,
    generate_missing_data_report,
    handle_duplicates,
    identify_duplicates,
    identify_matching_property_info,
    identify_missing_property_info,
    merge_and_process_member_sources,
    process_pipeline_records,
    save_student_property_record,
    validate_location_format,
    validate_price,
    validate_price_boundaries,
    validate_property_record,
    validate_student_property_record,
)
from src.data_collection import fetch_raw_collected_data, generate_mock_collected_properties
from src.analytics.average_price import run_average_price_analysis
from src.properties.property_menu import PROPERTY_HANDLERS, PROPERTY_MENU
from src.property_search import generate_mock_member4_properties
from src.user_stories.__main__ import run_pipeline as run_user_stories_pipeline
from src.user_stories.us4_property_data_cleaning import (
    clean_records,
    generate_cleaning_report,
    store_cleaned_records,
)
from src.user_stories.us5_data_format_standardisation import (
    generate_standardisation_report,
    standardise_records,
    store_standardised_records,
)
from src.user_stories.us6_property_category_classification import (
    generate_classification_report,
    identify_missing_or_unknown_categories,
)
from src.user_stories.us7_property_price_validation import (
    filter_valid_price_records,
    generate_price_validation_report,
)
from src.user_stories.us8_property_location_standardisation import (
    generate_location_standardisation_report,
    standardise_location_records,
)
from src.user_stories.us9_processed_property_data_management import (
    ProcessedPropertyManager,
    generate_data_management_report,
)

DATA_FILE_PATH = os.path.join(os.path.dirname(__file__), "Data", "properties.csv")
CSV_COLUMNS = [
    "property_id",
    "property_type",
    "location",
    "price",
    "bedrooms",
    "bathrooms",
    "listing_url",
]

AMBER_LOCATIONS = {
    "1": "Leicester City Centre (LE1) - 5 mins to University of Leicester & DMU, 3 mins to Tesco Superstore, 8 mins to City Centre & Station",
    "2": "Clarendon Park & Queens Road (LE2) - 8 mins across Victoria Park to University of Leicester, Queens Rd cafes & Tesco",
    "3": "The West End & Narborough Road (LE3) - 3 mins walk to DMU campus, Bede Park, Lidl & River Soar",
    "4": "DMU Campus & Hospital Quarter (LE2) - 1-3 mins walk to DMU, Jarrom St / Eastern Blvd, 8 mins to City Centre",
    "5": "Highfields & London Road Corridor (LE2) - Midway between UoL and DMU, 3 mins to Leicester Railway Station & Tesco",
    "6": "London Bloomsbury & King's Cross (WC1) - Walking distance to UCL, KCL, LSE, King's Cross & Brunswick Centre",
    "7": "Manchester Oxford Road Corridor (M13) - Walking distance to University of Manchester & MMU, Oxford Rd Station",
}

USER_STORY_TEST_FILES = {
    "1": ("US1: Property Record Validation", "test_us1_validation.py"),
    "2": ("US2: Duplicate Property Detection", "test_us2_duplicates.py"),
    "3": ("US3: Missing Data Identification", "test_us3_missing_data.py"),
    "4": ("US4: Property Data Cleaning", "test_us4_cleaning.py"),
    "5": ("US5: Data Format Standardisation", "test_us5_standardisation.py"),
    "6": ("US6: Property Category Classification", "test_us6_classification.py"),
    "7": ("US7: Property Price Validation", "test_us7_price_validation.py"),
    "8": ("US8: Property Location Standardisation", "test_us8_location_standardisation.py"),
    "9": ("US9: Processed Property Data Management", "test_us9_processed_data_management.py"),
}


def _prompt(label: str, default: str = "") -> str:
    value = input(label).strip()
    return value if value else default


def _write_records_to_csv(records: List[Dict[str, Any]], mode: str = "a") -> None:
    with open(DATA_FILE_PATH, mode=mode, encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if mode == "w":
            writer.writerow(CSV_COLUMNS)
        for r in records:
            writer.writerow([r.get(col, "") for col in CSV_COLUMNS])


def display_records(records: List[Dict[str, Any]], title: str) -> None:
    """Display a list of property records in a formatted table."""
    print(f"\n--- {title} ({len(records)} records) ---")
    if not records:
        print("No records to display.")
        return

    header = f"{'ID':<16} | {'Type':<12} | {'Location':<22} | {'Price':<12} | {'Beds':<5} | {'Baths':<5}"
    print(header)
    print("-" * len(header))
    for r in records:
        print(
            f"{str(r.get('property_id', '')):<16} | "
            f"{str(r.get('property_type', '')):<12} | "
            f"{str(r.get('location', '')):<22} | "
            f"{str(r.get('price', '')):<12} | "
            f"{str(r.get('bedrooms', '')):<5} | "
            f"{str(r.get('bathrooms', '')):<5}"
        )


# ==============================================================================
# [1] COLLECT & ADD PROPERTY DATA (OPTIONS 1-4)
# ==============================================================================

def handle_import_and_process_stored_properties() -> None:
    """1. Load & Process Saved Properties from Data/properties.csv."""
    print("\n" + "=" * 70)
    print("      1. IMPORT & PROCESS STORED PROPERTY RECORDS")
    print("=" * 70)
    raw_records = fetch_raw_collected_data()
    print(f"[*] Ingested {len(raw_records)} raw records from {DATA_FILE_PATH}.")

    valid_recs, rejected_recs = process_pipeline_records(raw_records)
    display_records(valid_recs, "Processed & Validated Reliable Property Records")

    if rejected_recs:
        print(f"\n--- Identified Invalid Records ({len(rejected_recs)} records) ---")
        for rej in rejected_recs:
            rec = rej["record"]
            print(f"Index {rej['index']} (ID: {rec.get('property_id', 'UNKNOWN')}):")
            for err in rej["errors"]:
                print(f"    x {err}")
    else:
        print("\n[✓] All ingested records are valid and reliable.")
    print("=" * 70)


def handle_merge_external_sources() -> None:
    """2. Merge Property Data from Member 1 & Member 4 sources."""
    print("\n" + "=" * 70)
    print("      2. MERGE PROPERTY DATA FROM EXTERNAL SOURCES")
    print("=" * 70)
    m1_records = generate_mock_collected_properties(count=4)
    m4_entities = generate_mock_member4_properties(count=4)
    print(f"[*] Member 1 produced {len(m1_records)} records; Member 4 produced {len(m4_entities)} entities.")

    valid_merged, rejected_merged = merge_and_process_member_sources(
        collection_records=m1_records,
        property_entities=m4_entities,
    )
    display_records(valid_merged, f"Merged & Validated Properties ({len(valid_merged)} records)")

    if rejected_merged:
        print(f"\n--- Rejected During Merge ({len(rejected_merged)} records) ---")
        for rej in rejected_merged:
            print(f"  x ID: {rej['record'].get('property_id')} - Errors: {rej['errors']}")

    if _prompt("\nPersist merged valid records to Data/properties.csv? (y/n) [default: y]: ", "y").lower() != "n":
        try:
            _write_records_to_csv(valid_merged, mode="a")
            print(f"[SUCCESS] Appended {len(valid_merged)} merged records to {DATA_FILE_PATH}!")
        except OSError as e:
            print(f"[!] Error saving to file: {e}")
    print("=" * 70)


def handle_manual_student_property_entry() -> None:
    """3. Add & Validate Manual Student Property Records (core fields + 12 student factors)."""
    print("\n" + "=" * 75)
    print("      3. ADD & VALIDATE MANUAL STUDENT PROPERTY RECORDS")
    print("=" * 75)
    print("Press [Enter] at any prompt to accept the default value.\n")

    prop_id = _prompt("  • Property ID [default: PROP_STU_LEICESTER_01]: ", "PROP_STU_LEICESTER_01")
    prop_type = _prompt("  • Property Type (ensuite, studio, shared room, apartment) [default: ensuite]: ", "ensuite")
    location = _prompt("  • Location / City [default: Leicester City Centre (LE1)]: ", "Leicester City Centre (LE1)")

    price_raw = _prompt("  • Rent Price (£/week) [default: 115]: ", "115")
    try:
        price = float(price_raw.replace("£", "").replace("$", "").replace(",", ""))
    except ValueError:
        price = 115.0

    beds_raw = _prompt("  • Number of Bedrooms [default: 1]: ", "1")
    bedrooms = int(beds_raw) if beds_raw.isdigit() else 1

    baths_raw = _prompt("  • Number of Bathrooms [default: 1]: ", "1")
    bathrooms = float(baths_raw) if baths_raw.replace(".", "", 1).isdigit() else 1.0

    url = _prompt(
        "  • Listing URL [default: https://amberstudent.com/places/dover-street-apartments-leicester-2106166153995]: ",
        "https://amberstudent.com/places/dover-street-apartments-leicester-2106166153995",
    )

    print("\n--- [12 Student Accommodation Factors] ---")
    for key, desc in AMBER_LOCATIONS.items():
        print(f"    [{key}] {desc.split(' - ')[0]}")
    print("    [8] Enter custom location")
    loc_choice = _prompt("  1. Select Student-Preferred Location (1-8) [default: 1]: ", "1")
    if loc_choice in AMBER_LOCATIONS:
        stu_loc = AMBER_LOCATIONS[loc_choice]
    elif loc_choice == "8":
        stu_loc = _prompt("     Enter custom location: ", AMBER_LOCATIONS["1"])
    else:
        stu_loc = loc_choice

    default_rent = f"£{price:.0f}/week (£{price * 52 / 12:.0f}/month) - Within student budget (<= £160/wk)"
    record = {
        "property_id": prop_id,
        "property_type": prop_type,
        "location": location,
        "price": price,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "listing_url": url,
        "student_preferred_location": stu_loc,
        "affordable_rent": _prompt(f"  2. Affordable Rent [default: {default_rent}]: ", default_rent),
        "bills_included": _prompt(
            "  3. Bills Included [default: All-Inclusive: Electricity, Water, Heating, and High-Speed Wi-Fi]: ",
            "All-Inclusive: Electricity, Water, Heating, and High-Speed Wi-Fi",
        ),
        "room_type": _prompt(
            f"  4. Room Type [default: {prop_type} (Private bathroom, shared kitchen & lounge)]: ",
            f"{prop_type} (Private modern bathroom, shared communal kitchen & lounge)",
        ),
        "safety_security": _prompt(
            "  5. Safety & Security [default: 24/7 CCTV, key-fob secure entry, reception desk]: ",
            "24/7 CCTV surveillance, electronic key-fob secure entry, reception desk & safe student neighbourhood",
        ),
        "facilities": _prompt(
            "  6. Facilities [default: Laundry, communal kitchen, 24/7 gym, study rooms, lounge]: ",
            "On-site laundry, fully fitted communal kitchen, 24/7 fitness gym, quiet study rooms, social lounge",
        ),
        "transport_accessibility": _prompt(
            "  7. Transport [default: 5 min walk to campus, 2 min to bus stop, 10 min to station]: ",
            "Walking distance to campus (5 mins), 2 min to bus stop (routes 14, 48), 10 min to central train station",
        ),
        "contract_duration": _prompt(
            "  8. Contract Duration [default: Flexible: 44-week, 51-week, or semester stay]: ",
            "Flexible contracts: 44-week academic term, 51-week full year, or single-semester stay",
        ),
        "flatmates": _prompt(
            "  9. Flatmates [default: Mixed-gender flats (single-gender wings on request)]: ",
            "Mixed-gender flats (single-gender female-only and male-only wings available on request)",
        ),
        "reviews_ratings": _prompt(
            " 10. Reviews & Ratings [default: 4.8 / 5.0 (92 student reviews)]: ",
            "4.8 / 5.0 (92 student reviews) - 'Excellent study atmosphere, fast Wi-Fi and friendly reception staff'",
        ),
        "deposit_payment": _prompt(
            " 11. Deposit & Payment [default: £150 refundable deposit, 3 termly instalments]: ",
            "£150 refundable deposit, 3 termly instalments linked to student loans, free cancellation before August",
        ),
        "availability": _prompt(
            " 12. Availability [default: Available for September 2026 Academic Year]: ",
            "Available for September 2026 Academic Year (Early move-in available on request)",
        ),
    }

    is_valid, errors, evaluation = validate_student_property_record(record)
    if not is_valid:
        print("\n[REJECTED] The record failed validation:")
        for err in errors:
            print(f"    x {err}")
        return

    print("\n[+] Record successfully validated!")
    print("\n" + format_student_property_details(record, evaluation))

    if _prompt("\nPersist record to storage? (y/n) [default: y]: ", "y").lower() != "n":
        saved, msg = save_student_property_record(record)
        print(f"[{'SUCCESS' if saved else 'WARNING'}] {msg}")
    print("=" * 75)


def handle_extract_property_data_from_urls() -> None:
    """4. Extract & Process Property Data from Listing URLs."""
    print("\n" + "=" * 70)
    print("      4. EXTRACT & PROCESS PROPERTY DATA FROM URLS")
    print("=" * 70)
    print("Examples:")
    print("  • https://amberstudent.com/places/dover-street-apartments-leicester-2106166153995")
    print("  • https://amberstudent.com/places/pennine-house-leicester-2005064014733")
    print("  • https://www.rightmove.co.uk/properties/145678901")

    url_input = _prompt(
        "\nEnter Listing URL [Enter for Dover Street Apartments default]: ",
        "https://amberstudent.com/places/dover-street-apartments-leicester-2106166153995",
    )
    prop = extract_details_from_url(url_input)

    print("\n" + "-" * 70)
    print(f"  • Property ID   : {prop.get('property_id')}")
    if prop.get("property_name"):
        print(f"  • Property Name : {prop.get('property_name')}")
    print(f"  • Type          : {prop.get('property_type')}")
    print(f"  • Location      : {prop.get('location')}")
    print(f"  • Price         : £{prop.get('price')}")
    print(f"  • Rooms         : {prop.get('bedrooms')} bed / {prop.get('bathrooms')} bath")
    print("-" * 70)

    is_valid, errors = validate_property_record(prop)
    if not is_valid:
        print("[REJECTED] Invalid or missing fields:")
        for err in errors:
            print(f"    x {err}")
        return

    print("[PASSED] Record is valid and reliable for processing!")
    if prop.get("student_preferred_location"):
        print("\n" + format_student_property_details(prop))

    if _prompt(f"\nPersist record to {DATA_FILE_PATH}? (y/n) [default: y]: ", "y").lower() != "n":
        try:
            _write_records_to_csv([prop], mode="a")
            print(f"[SAVED] Appended record to {DATA_FILE_PATH}")
        except OSError as e:
            print(f"[!] Could not write to storage: {e}")
    print("=" * 70)


# ==============================================================================
# [2] CHECK & IMPROVE DATA QUALITY - USER STORIES 1 TO 9 (OPTIONS 5-13)
# ==============================================================================

def handle_validate_property_records() -> None:
    """5. User Story 1: Validate Property Records."""
    records = fetch_raw_collected_data()
    total = len(records)

    while True:
        print("\n" + "=" * 70)
        print("         5. VALIDATE PROPERTY RECORDS (USER STORY 1)")
        print("=" * 70)
        print(f"Dataset: {total} records from {DATA_FILE_PATH}\n")
        print("  1. Check Required Property Fields")
        print("  2. Validate Property Prices (£50 - £50,000,000)")
        print("  3. Validate Data Types & Information Formats")
        print("  4. Identify Invalid Property Records")
        print("  5. Run Complete Validation Audit (Default)")
        print("  6. Return to Main Menu")
        print("=" * 70)

        sub_choice = _prompt("Select a validation check (1-6) [default: 5]: ", "5")

        if sub_choice == "1":
            missing_count = 0
            for idx, r in enumerate(records):
                ok, errs = check_required_fields(r)
                if not ok:
                    missing_count += 1
                    print(f"  x Row #{idx} [ID: {r.get('property_id', 'UNKNOWN')}]: {errs}")
            print(f"  [*] Missing required-field rows: {missing_count} / {total}")

        elif sub_choice == "2":
            price_errs = 0
            for idx, r in enumerate(records):
                p_val = r.get("price")
                ok, err = validate_price(p_val)
                if ok:
                    ok, err = validate_price_boundaries(p_val, min_price=50.0, max_price=50_000_000.0)
                if not ok:
                    price_errs += 1
                    print(f"  x Row #{idx} [ID: {r.get('property_id')}]: '{p_val}' -> {err}")
            print(f"  [*] Price validation errors: {price_errs} / {total}")

        elif sub_choice == "3":
            fmt_errs = 0
            for idx, r in enumerate(records):
                checks = [
                    check_property_id_format(r.get("property_id")),
                    check_property_type_format(r.get("property_type")),
                    check_room_count_format(r.get("bedrooms"), "bedrooms"),
                    check_listing_url_format(r.get("listing_url")),
                    validate_location_format(r.get("location")),
                ]
                row_errs = [err for ok, err in checks if not ok]
                if row_errs:
                    fmt_errs += 1
                    print(f"  x Row #{idx} [ID: {r.get('property_id')}]: {row_errs}")
            print(f"  [*] Format/type error rows: {fmt_errs} / {total}")

        elif sub_choice in ("4", "5"):
            valid_recs, invalid_recs = filter_valid_records(records)
            pass_rate = (len(valid_recs) / total * 100) if total else 0.0
            print(f"\n  • Total Evaluated : {total}")
            print(f"  • Valid Records   : {len(valid_recs)} ({pass_rate:.1f}%)")
            print(f"  • Invalid Records : {len(invalid_recs)} ({100.0 - pass_rate:.1f}%)")
            for rej in invalid_recs:
                print(f"    x Row #{rej['index']} (ID: {rej['record'].get('property_id', 'UNKNOWN')}): {rej['errors']}")

        elif sub_choice == "6":
            break
        else:
            print("[!] Invalid selection. Please enter 1-6.")


def handle_detect_and_manage_duplicates() -> None:
    """6. User Story 2: Detect & Manage Duplicate Property Records."""
    records = fetch_raw_collected_data()

    while True:
        print("\n" + "=" * 70)
        print("     6. DETECT & MANAGE DUPLICATE RECORDS (USER STORY 2)")
        print("=" * 70)
        print(f"Dataset: {len(records)} records from {DATA_FILE_PATH}\n")
        print("  1. Scan Dataset for Duplicate/Matching Property Pairs")
        print("  2. Flag Duplicate Records in Memory")
        print("  3. Generate Duplicate Detection Audit Report")
        print("  4. Apply Deduplication Strategy & Save (Default)")
        print("  5. Return to Main Menu")
        print("=" * 70)

        sub_choice = _prompt("Select an action (1-5) [default: 4]: ", "4")

        if sub_choice == "1":
            matches = identify_matching_property_info(records)
            print(f"\n  DUPLICATE SCAN RESULTS | Total Matches Found: {len(matches)}")
            for i, m in enumerate(matches[:10], start=1):
                print(
                    f"  Match #{i}: Rows {m['record_a_index'] + 1} & {m['record_b_index'] + 1} "
                    f"[{m['match_type']}] ({m['similarity_score']:.1f}% similar) - {m['reason']}"
                )
            if len(matches) > 10:
                print(f"  ... and {len(matches) - 10} more matching pair(s).")

        elif sub_choice == "2":
            flagged = flag_duplicate_property_records(records)
            dup_flagged = [r for r in flagged if r.get("is_duplicate")]
            print(f"  • Flagged {len(dup_flagged)} duplicate records out of {len(records)} total.")
            for r in dup_flagged[:10]:
                print(f"    ! ID: {r.get('property_id')} | {r.get('duplicate_flag')} | {r.get('duplicate_reason')}")

        elif sub_choice == "3":
            print("\n" + generate_duplicate_report(records))

        elif sub_choice == "4":
            print("\n" + generate_duplicate_report(records))
            analysis = identify_duplicates(records)
            if analysis["duplicate_count"] == 0:
                print("[✓] All records are unique. No deduplication required.")
                break

            strat_map = {
                "1": "keep_first",
                "2": "keep_last",
                "3": "flag_only",
                "4": "merge_records",
                "5": "remove_all",
            }
            print("\nStrategies: [1] keep_first (default)  [2] keep_last  [3] flag_only  [4] merge_records  [5] remove_all")
            strategy = strat_map.get(_prompt("Select strategy (1-5) [default: 1]: ", "1"), "keep_first")
            handled_records, _ = handle_duplicates(records, strategy=strategy)
            display_records(handled_records, f"Records after '{strategy}'")

            if _prompt("\nSave deduplicated records to Data/properties.csv? (y/n) [default: n]: ", "n").lower() == "y":
                try:
                    _write_records_to_csv(handled_records, mode="w")
                    records = fetch_raw_collected_data()
                    print(f"[SUCCESS] Saved {len(handled_records)} records to {DATA_FILE_PATH}!")
                except OSError as e:
                    print(f"[!] Error writing to file: {e}")
            break

        elif sub_choice == "5":
            break
        else:
            print("[!] Invalid selection. Please enter 1-5.")


def handle_identify_missing_property_information() -> None:
    """7. User Story 3: Identify Missing Property Information."""
    records = fetch_raw_collected_data()

    while True:
        print("\n" + "=" * 70)
        print("      7. IDENTIFY MISSING INFORMATION (USER STORY 3)")
        print("=" * 70)
        print("  1. Field-Level Missing Counts & Percentages")
        print("  2. List Incomplete Property Records")
        print("  3. Display Missing Information Matrix")
        print("  4. Generate Missing-Data Audit Report (Default)")
        print("  5. Return to Main Menu")
        print("=" * 70)

        sub_choice = _prompt("Select an operation (1-5) [default: 4]: ", "4")

        if sub_choice == "1":
            analysis = identify_missing_property_info(records)
            print(f"\n  • Total Records: {analysis['total_records']} | Completeness: {analysis['completeness_rate']:.1f}%")
            for f in analysis["checked_fields"]:
                cnt = analysis["field_missing_counts"].get(f, 0)
                pct = analysis["field_missing_percentages"].get(f, 0.0)
                print(f"    {f:<18}: {cnt:<5} ({pct:>5.1f}%)")

        elif sub_choice == "2":
            incompletes = identify_missing_property_info(records)["incomplete_records"]
            print(f"  • Found {len(incompletes)} incomplete record(s).")
            for item in incompletes[:15]:
                print(f"    Row #{item['index']} [ID: {item['property_id']}]: {', '.join(item['missing_fields'])}")

        elif sub_choice == "3":
            print("\n" + display_missing_information(records))

        elif sub_choice == "4":
            print("\n" + generate_missing_data_report(records))

        elif sub_choice == "5":
            break
        else:
            print("[!] Invalid selection. Please enter 1-5.")


def handle_clean_property_data() -> None:
    """8. User Story 4: Property Data Cleaning."""
    print("\n" + "=" * 70)
    print("          8. CLEAN PROPERTY DATA (USER STORY 4)")
    print("=" * 70)
    records = fetch_raw_collected_data()
    print(generate_cleaning_report(records))

    cleaned, _, _ = clean_records(records)
    if _prompt("\nSave cleaned records to Data/cleaned_properties.csv? (y/n) [default: y]: ", "y").lower() != "n":
        saved = store_cleaned_records(cleaned)
        print(f"[SUCCESS] Stored {len(cleaned)} cleaned records to {saved}")


def handle_standardise_data_formats() -> None:
    """9. User Story 5: Data Format Standardisation."""
    print("\n" + "=" * 70)
    print("        9. STANDARDISE DATA FORMATS (USER STORY 5)")
    print("=" * 70)
    records = fetch_raw_collected_data()
    print(generate_standardisation_report(records))

    standardised, _ = standardise_records(records)
    if _prompt("\nSave standardised records to Data/standardised_properties.csv? (y/n) [default: y]: ", "y").lower() != "n":
        saved = store_standardised_records(standardised)
        print(f"[SUCCESS] Stored {len(standardised)} standardised records to {saved}")


def handle_classify_property_categories() -> None:
    """10. User Story 6: Property Category Classification."""
    print("\n" + "=" * 70)
    print("      10. CLASSIFY PROPERTY CATEGORIES (USER STORY 6)")
    print("=" * 70)
    records = fetch_raw_collected_data()
    print(generate_classification_report(records))

    flagged = identify_missing_or_unknown_categories(records)
    if flagged:
        print(f"\n[!] Missing or unknown categories detected ({len(flagged)}):")
        for item in flagged:
            print(f"    Row {item['index'] + 1} ({item['property_id'] or 'NO ID'}): {item['reason']}")


def handle_validate_property_prices_story() -> None:
    """11. User Story 7: Property Price Validation."""
    print("\n" + "=" * 70)
    print("        11. VALIDATE PROPERTY PRICES (USER STORY 7)")
    print("=" * 70)
    records = fetch_raw_collected_data()
    print(generate_price_validation_report(records))

    valid_only, _ = filter_valid_price_records(records)
    display_records(valid_only[:10], "Sample Records Approved for Price Analysis (First 10)")


def handle_standardise_property_locations() -> None:
    """12. User Story 8: Property Location Standardisation."""
    print("\n" + "=" * 70)
    print("     12. STANDARDISE PROPERTY LOCATIONS (USER STORY 8)")
    print("=" * 70)
    records = fetch_raw_collected_data()
    print(generate_location_standardisation_report(records))
    standardise_location_records(records)


def handle_manage_processed_property_data() -> None:
    """13. User Story 9: Processed Property Data Management."""
    print("\n" + "=" * 70)
    print("     13. MANAGE PROCESSED PROPERTY DATA (USER STORY 9)")
    print("=" * 70)
    records = fetch_raw_collected_data()
    print(generate_data_management_report(records))

    if _prompt(
        "\nPersist separate original & processed datasets (Data/original_properties.csv & Data/processed_properties.csv)? (y/n) [default: y]: ",
        "y",
    ).lower() != "n":
        manager = ProcessedPropertyManager()
        summary = manager.ingest_and_process(records, persist=True)
        print(
            f"[SUCCESS] Stored {summary['total']} originals to {manager.original_store_path} "
            f"and {summary['processed']} validated records to {manager.processed_store_path}."
        )
        loc_filter = _prompt("\nOptional: Enter a city/location to filter processed records [Enter to skip]: ")
        if loc_filter:
            filtered = manager.get_processed(location=loc_filter)
            display_records(filtered, f"Processed Records Matching '{loc_filter}'")


# ==============================================================================
# [3] COMPARE, TEST & VIEW REPORTS (OPTIONS 14-16)
# ==============================================================================

def handle_compare_property_records() -> None:
    """14. Compare Two Property Records Side-by-Side."""
    print("\n" + "=" * 70)
    print("                 14. COMPARE PROPERTY RECORDS")
    print("=" * 70)
    records = fetch_raw_collected_data()
    if len(records) < 2:
        print("[!] Need at least 2 stored records to compare.")
        return

    for idx, r in enumerate(records[:10]):
        print(f"  [{idx}] ID: {r.get('property_id'):<16} | {r.get('property_type'):<10} | {r.get('location'):<20} | £{r.get('price')}")

    try:
        rec_a = records[int(_prompt("\nSelect index for Record A [default: 0]: ", "0"))]
        rec_b = records[int(_prompt("Select index for Record B [default: 1]: ", "1"))]
    except (ValueError, IndexError):
        print("[!] Invalid index; comparing records 0 and 1.")
        rec_a, rec_b = records[0], records[1]

    res = compare_property_records(rec_a, rec_b)
    print("\n" + format_comparison_table(rec_a, rec_b, res))
    print(f"  • Matching Fields  : {', '.join(res.get('matching_fields', [])) or 'None'}")
    print(f"  • Differing Fields : {', '.join(res.get('differing_fields', [])) or 'None'}")
    print(f"  • Similarity Score : {res.get('similarity_score', 0):.1f}%")
    print("=" * 70)


def handle_run_data_processing_test_suites() -> None:
    """15. Run Automated Quality Tests (36 User Story Tests + QA Methodologies + Coverage)."""
    while True:
        print("\n" + "=" * 70)
        print("            15. RUN AUTOMATED QUALITY TEST SUITES")
        print("=" * 70)
        print("  1. Run All 36 User Story Test Cases (US1-US9: 4 per story) [Default]")
        print("  2. Run Tests for a Specific User Story (US1-US9)")
        print("  3. Run Specification & White-Box Tests (BVA, Category Partition, White-Box)")
        print("  4. Run Random Fuzzing, Symbolic & Concolic Tests")
        print("  5. Run Complete Test Suite & Generate Coverage Report")
        print("  6. Return to Main Menu")
        print("=" * 70)

        sub_choice = _prompt("Select a test suite (1-6) [default: 1]: ", "1")
        loader = unittest.TestLoader()
        runner = unittest.TextTestRunner(verbosity=2)

        if sub_choice == "1":
            print("\n[*] Running all 36 User Story test cases (US1-US9)...")
            suite = loader.discover("tests/user_stories", pattern="test_us*.py")
            runner.run(suite)

        elif sub_choice == "2":
            for key, (label, _) in USER_STORY_TEST_FILES.items():
                print(f"    [{key}] {label}")
            story_num = _prompt("Select User Story (1-9) [default: 1]: ", "1")
            if story_num in USER_STORY_TEST_FILES:
                label, pattern = USER_STORY_TEST_FILES[story_num]
                print(f"\n[*] Running 4 test cases for {label}...")
                suite = loader.discover("tests/user_stories", pattern=pattern)
                runner.run(suite)
            else:
                print("[!] Invalid story number. Please enter 1-9.")

        elif sub_choice == "3":
            print("\n[*] Running Black-Box Specification & White-Box Coverage Tests...")
            combined = unittest.TestSuite([
                loader.discover("tests/black_box_Specification", pattern="test_*.py"),
                loader.discover("tests/white_box", pattern="test_*.py"),
            ])
            runner.run(combined)

        elif sub_choice == "4":
            print("\n[*] Running Fuzzing, Symbolic Execution & Concolic Tests...")
            combined = unittest.TestSuite([
                loader.discover("tests/black_box_random", pattern="test_*.py"),
                loader.discover("tests/symbolic_execution", pattern="test_*.py"),
                loader.discover("tests/concolic_testing", pattern="test_*.py"),
            ])
            runner.run(combined)

        elif sub_choice == "5":
            print("\n[*] Executing Test Suites and Computing Statement Coverage...")
            import run_tests_with_coverage
            run_tests_with_coverage.main()

        elif sub_choice == "6":
            break
        else:
            print("[!] Invalid selection. Please enter 1-6.")


def handle_view_data_processing_summary_and_reports() -> None:
    """16. View Overall Data Processing Summary & Full 9-Story Pipeline."""
    print("\n" + "=" * 70)
    print("        16. VIEW DATA PROCESSING SUMMARY & REPORTS")
    print("=" * 70)
    records = fetch_raw_collected_data()
    print("\n" + format_executive_summary_report(records))

    if _prompt("\nAlso run the full 9-User-Story processing pipeline? (y/n) [default: n]: ", "n").lower() == "y":
        run_user_stories_pipeline(records)
    print("=" * 70)


def handle_analytics_menu() -> None:
    """Display the Analytics submenu and run available analytics features."""
    while True:
        print("\n" + "=" * 70)
        print("                 PROPERTY ANALYTICS")
        print("=" * 70)
        print("  1. Calculate Average Property Prices (US-01)")
        print("  2. Return to Main Menu")
        print("=" * 70)

        choice = input("  Enter your choice (1-2): ").strip()
        if choice == "1":
            try:
                run_average_price_analysis()
            except (FileNotFoundError, OSError, ValueError) as error:
                print(f"[!] Unable to run average price analysis: {error}")
        elif choice == "2":
            return
        else:
            print("[!] Invalid selection. Please enter 1 or 2.")


# ==============================================================================
# MAIN MENU LOOP
# ==============================================================================

MAIN_MENU = """
============================================================
           REAL ESTATE DATA ANALYSIS TOOL
               Data Processing Module
============================================================

  [1] COLLECT & ADD PROPERTY DATA
  ----------------------------------------------------------
   1. Load & Process Saved Properties    (local CSV file)
   2. Combine External Data Sources      (merge datasets)
   3. Add a Student Property Manually    (guided form)
   4. Import Properties from Web Links   (extract URLs)

  [2] CHECK & IMPROVE DATA QUALITY (USER STORIES 1-9)
  ----------------------------------------------------------
   5. Validate Property Records          (US1: fields & formats)
   6. Find & Handle Duplicates           (US2: repeated listings)
   7. Find Missing Information           (US3: incomplete rows)
   8. Clean Property Data                (US4: clean & save CSV)
   9. Standardise Data Formats           (US5: prices, dates, URLs)
  10. Classify Property Categories       (US6: category & bands)
  11. Validate Property Prices           (US7: invalid/unusual prices)
  12. Standardise Property Locations     (US8: city, postcode, address)
  13. Manage Processed Property Data     (US9: original vs processed)

  [3] COMPARE, TEST & VIEW REPORTS
  ----------------------------------------------------------
  14. Compare Two Properties             (side-by-side)
  15. Run Automated Quality Tests        (36 US tests & coverage)
  16. View Overall Summary & Reports     (dashboard & pipeline)
""" + PROPERTY_MENU + """
  ----------------------------------------------------------  
  [5] DATA COLLECTION MODULE (SPRINT 01 US1-3, SPRINT 02 US1-3 & SPRINT 03 US1-3)
  ----------------------------------------------------------
   26. Manage Property Data Sources      (US1: add/list/update/remove)
   27. Import Property Data from CSV     (US2: upload & validate CSV)
   28. Run Automated Data Collection     (US3: extract, dedup & report)
   29. Extract Property Prices           (S2-US1: extract & store prices)
   30. Extract Property Locations        (S2-US2: city, area & postcode)
   31. Extract Property Specs            (S2-US3: beds, baths & type)
   32. Manage Collection Schedule        (S3-US1: dates, times & auto-run)
   33. Manage Collection Errors          (S3-US2: log, inspect & retry)
   34. View Collection History           (S3-US3: records & totals)
  
  [6] PROPERTY ANALYTICS
  ----------------------------------------------------------
  35. Open Property Analytics 
  ----------------------------------------------------------
   36. Exit
============================================================
"""

MENU_HANDLERS = {
    "1": handle_import_and_process_stored_properties,
    "2": handle_merge_external_sources,
    "3": handle_manual_student_property_entry,
    "4": handle_extract_property_data_from_urls,
    "5": handle_validate_property_records,
    "6": handle_detect_and_manage_duplicates,
    "7": handle_identify_missing_property_information,
    "8": handle_clean_property_data,
    "9": handle_standardise_data_formats,
    "10": handle_classify_property_categories,
    "11": handle_validate_property_prices_story,
    "12": handle_standardise_property_locations,
    "13": handle_manage_processed_property_data,
    "14": handle_compare_property_records,
    "15": handle_run_data_processing_test_suites,
    "16": handle_view_data_processing_summary_and_reports,
    **PROPERTY_HANDLERS,
    "26": handle_manage_property_data_sources,
    "27": handle_import_csv_data,
    "28": handle_run_automated_collection,
    "29": handle_extract_property_prices,
    "30": handle_extract_property_locations,
    "31": handle_extract_property_specifications,
    "32": handle_manage_collection_schedule,
    "33": handle_manage_collection_errors,
    "34": handle_view_collection_history,
    "35": handle_analytics_menu,
}


def main() -> None:
    while True:
        print(MAIN_MENU, flush=True)
        choice = input("  Enter your choice (1-36): ").strip()
        if choice in ("36", "0"):
            print("\nExiting Real Estate Data Analysis Tool. Goodbye!")
            break
        handler = MENU_HANDLERS.get(choice)
        if handler:
            handler()
        else:
            print("[!] Invalid option. Please select a number between 1 and 36.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(data_collection_cli())
    main()
