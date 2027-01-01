"""
Main Entry Point - Real Estate Data Collection and Analysis Tool.
Unified Interactive Console Application across all four modules:
  - Member 1: Data Collection      (Submenu 5 & CLI subcommands)
  - Member 2: Data Processing      (Submenus 1-3)
  - Member 3: Property Analytics   (Submenu 6)
  - Member 4: Property Management  (Submenu 4)
"""

import sys

from src.analytics.analytics_menu import handle_analytics_menu
from src.cli import (
    handle_extract_property_locations,
    handle_extract_property_prices,
    handle_extract_property_specifications,
    handle_import_csv_data,
    handle_manage_collection_errors,
    handle_manage_collection_schedule,
    handle_manage_property_data_sources,
    handle_run_automated_collection,
    handle_view_collection_history,
    main as data_collection_cli,
)
from src.data_processing.data_processing_menu import (
    DATA_FILE_PATH,
    DATA_PROCESSING_HANDLERS,
    DATA_PROCESSING_MENU,
    display_records,
    handle_classify_property_categories,
    handle_clean_property_data,
    handle_compare_property_records,
    handle_detect_and_manage_duplicates,
    handle_extract_property_data_from_urls,
    handle_identify_missing_property_information,
    handle_import_and_process_stored_properties,
    handle_manage_processed_property_data,
    handle_manual_student_property_entry,
    handle_merge_external_sources,
    handle_run_data_processing_test_suites,
    handle_standardise_data_formats,
    handle_standardise_property_locations,
    handle_validate_property_prices_story,
    handle_validate_property_records,
    handle_view_data_processing_summary_and_reports,
)
from src.properties.property_menu import PROPERTY_HANDLERS, PROPERTY_MENU

def _run_submenu(title: str, items: list[tuple[str, object]]) -> None:
    """Display a section submenu and dispatch the selected handler."""
    exit_option = str(len(items) + 1)
    while True:
        print("\n" + "=" * 70)
        print(f"{title:^70}")
        print("=" * 70)
        for idx, (label, _) in enumerate(items, start=1):
            print(f"  {idx}. {label}")
        print(f"  {exit_option}. Return to Main Menu")
        print("=" * 70)
        choice = input("  Enter your choice: ").strip()
        if choice in (exit_option, "0"):
            return
        if choice.isdigit() and 1 <= int(choice) <= len(items):
            items[int(choice) - 1][1]()
        else:
            print(f"[!] Invalid option. Please select a number between 1 and {exit_option}.")


def handle_collect_and_add_menu() -> None:
    _run_submenu(
        "COLLECT & ADD PROPERTY DATA",
        [
            ("Load & Process Saved Properties    (local CSV file)", handle_import_and_process_stored_properties),
            ("Combine External Data Sources      (merge datasets)", handle_merge_external_sources),
            ("Add a Student Property Manually    (guided form)", handle_manual_student_property_entry),
            ("Import Properties from Web Links   (extract URLs)", handle_extract_property_data_from_urls),
        ],
    )


def handle_data_quality_menu() -> None:
    _run_submenu(
        "CHECK & IMPROVE DATA QUALITY (USER STORIES 1-9)",
        [
            ("Validate Property Records          (US1: fields & formats)", handle_validate_property_records),
            ("Find & Handle Duplicates           (US2: repeated listings)", handle_detect_and_manage_duplicates),
            ("Find Missing Information           (US3: incomplete rows)", handle_identify_missing_property_information),
            ("Clean Property Data                (US4: clean & save CSV)", handle_clean_property_data),
            ("Standardise Data Formats           (US5: prices, dates, URLs)", handle_standardise_data_formats),
            ("Classify Property Categories       (US6: category & bands)", handle_classify_property_categories),
            ("Validate Property Prices           (US7: invalid/unusual prices)", handle_validate_property_prices_story),
            ("Standardise Property Locations     (US8: city, postcode, address)", handle_standardise_property_locations),
            ("Manage Processed Property Data     (US9: original vs processed)", handle_manage_processed_property_data),
        ],
    )


def handle_compare_test_reports_menu() -> None:
    _run_submenu(
        "COMPARE, TEST & VIEW REPORTS",
        [
            ("Compare Two Properties             (side-by-side)", handle_compare_property_records),
            ("Run Automated Quality Tests        (36 US tests & coverage)", handle_run_data_processing_test_suites),
            ("View Overall Summary & Reports     (dashboard & pipeline)", handle_view_data_processing_summary_and_reports),
        ],
    )


def handle_manage_properties_menu() -> None:
    _run_submenu(
        "MANAGE PROPERTIES (US-4.1 TO US-4.9)",
        [
            ("Register a Property                (US-4.1)", PROPERTY_HANDLERS["17"]),
            ("View a Property                    (US-4.2)", PROPERTY_HANDLERS["18"]),
            ("Update a Property                  (US-4.3)", PROPERTY_HANDLERS["19"]),
            ("Delete a Property                  (US-4.4)", PROPERTY_HANDLERS["20"]),
            ("Search Properties                  (US-4.5: keyword)", PROPERTY_HANDLERS["21"]),
            ("Filter by Location                 (US-4.6)", PROPERTY_HANDLERS["22"]),
            ("Filter by Price                    (US-4.7: min and max)", PROPERTY_HANDLERS["23"]),
            ("Filter by Property Type            (US-4.8)", PROPERTY_HANDLERS["24"]),
            ("Sort or Compare Properties         (US-4.9)", PROPERTY_HANDLERS["25"]),
        ],
    )


def handle_data_collection_menu() -> None:
    _run_submenu(
        "DATA COLLECTION MODULE (SPRINTS 01-03)",
        [
            ("Manage Property Data Sources       (US1: add/list/update/remove)", handle_manage_property_data_sources),
            ("Import Property Data from CSV      (US2: upload & validate CSV)", handle_import_csv_data),
            ("Run Automated Data Collection      (US3: extract, dedup & report)", handle_run_automated_collection),
            ("Extract Property Prices            (S2-US1: extract & store prices)", handle_extract_property_prices),
            ("Extract Property Locations         (S2-US2: city, area & postcode)", handle_extract_property_locations),
            ("Extract Property Specs             (S2-US3: beds, baths & type)", handle_extract_property_specifications),
            ("Manage Collection Schedule         (S3-US1: dates, times & auto-run)", handle_manage_collection_schedule),
            ("Manage Collection Errors           (S3-US2: log, inspect & retry)", handle_manage_collection_errors),
            ("View Collection History            (S3-US3: records & totals)", handle_view_collection_history),
        ],
    )


MAIN_MENU = """
============================================================
           REAL ESTATE DATA ANALYSIS TOOL
============================================================

  [1] COLLECT & ADD PROPERTY DATA
  ----------------------------------------------------------
   1. Open Collect & Add Property Data

  [2] CHECK & IMPROVE DATA QUALITY (USER STORIES 1-9)
  ----------------------------------------------------------
   2. Open Check & Improve Data Quality

  [3] COMPARE, TEST & VIEW REPORTS
  ----------------------------------------------------------
   3. Open Compare, Test & View Reports

  [4] MANAGE PROPERTIES (US-4.1 TO US-4.9)
  ----------------------------------------------------------
   4. Open Manage Properties

  [5] DATA COLLECTION MODULE (SPRINTS 01-03)
  ----------------------------------------------------------
   5. Open Data Collection Module

  [6] PROPERTY ANALYTICS
  ----------------------------------------------------------
   6. Open Property Analytics
  ----------------------------------------------------------
   7. Exit
============================================================
"""

DATA_COLLECTION_HANDLERS = {
    "26": handle_manage_property_data_sources,
    "27": handle_import_csv_data,
    "28": handle_run_automated_collection,
    "29": handle_extract_property_prices,
    "30": handle_extract_property_locations,
    "31": handle_extract_property_specifications,
    "32": handle_manage_collection_schedule,
    "33": handle_manage_collection_errors,
    "34": handle_view_collection_history,
}

MENU_HANDLERS = {
    "1": handle_collect_and_add_menu,
    "2": handle_data_quality_menu,
    "3": handle_compare_test_reports_menu,
    "4": handle_manage_properties_menu,
    "5": handle_data_collection_menu,
    "6": handle_analytics_menu,
    "35": handle_analytics_menu,
}


def main() -> None:
    """Run the interactive Real Estate Data Analysis Tool main menu loop."""
    while True:
        print(MAIN_MENU, flush=True)
        choice = input("  Enter your choice (1-7): ").strip()
        if choice in ("7", "0"):
            print("\nExiting Real Estate Data Analysis Tool. Goodbye!")
            break
        handler = MENU_HANDLERS.get(choice)
        if handler:
            handler()
        else:
            print("[!] Invalid option. Please select a number between 1 and 7.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(data_collection_cli())
    main()
