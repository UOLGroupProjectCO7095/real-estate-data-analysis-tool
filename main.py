"""
Main Entry Point - Real Estate Data Collection and Analysis Tool.
Unified Interactive Console Application across all four modules:
  - Member 1: Data Collection      (Options 26-34 & CLI subcommands)
  - Member 2: Data Processing      (Options 1-16)
  - Member 3: Property Analytics   (Option 35)
  - Member 4: Property Management  (Options 17-25)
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

DATA_COLLECTION_MENU = """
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
   34. View Collection History           (S3-US3: records & totals)"""

ANALYTICS_MENU_SECTION = """
  [6] PROPERTY ANALYTICS
  ----------------------------------------------------------
  35. Open Property Analytics
  ----------------------------------------------------------
   36. Exit
============================================================"""

MAIN_MENU = (
    "\n============================================================\n"
    "           REAL ESTATE DATA ANALYSIS TOOL\n"
    "============================================================\n"
    + DATA_PROCESSING_MENU
    + "\n"
    + PROPERTY_MENU
    + DATA_COLLECTION_MENU
    + "\n"
    + ANALYTICS_MENU_SECTION
    + "\n"
)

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
    **DATA_PROCESSING_HANDLERS,
    **PROPERTY_HANDLERS,
    **DATA_COLLECTION_HANDLERS,
    "35": handle_analytics_menu,
}


def main() -> None:
    """Run the interactive Real Estate Data Analysis Tool main menu loop."""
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
