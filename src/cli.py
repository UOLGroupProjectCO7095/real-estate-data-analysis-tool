# ==============================================================================
# File: src/cli.py
# Purpose: Provides CLI subcommands and interactive console handlers for Sprint 01 (US1-US3),
#          Sprint 02 (US1-US3), and Sprint 03 (US1: Scheduling, US2: Error Handling, US3: History).
# ==============================================================================

"""Command-line and interactive interface for Property Data Source Management."""

# --- Imports ---
from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Callable, Sequence

from src.collection_error_handler import (
    CollectionErrorManager,
    JsonCollectionErrorRepository,
    format_collection_errors_report,
    format_managed_collection_report,
    format_retry_report,
    run_collection_with_error_handling,
)
from src.collection_history import (
    VALID_ACTIVITY_TYPES,
    CollectionHistoryManager,
    JsonCollectionHistoryRepository,
    format_collection_history_details,
    format_collection_history_report,
)
from src.collection_scheduler import (
    CollectionScheduler,
    JsonScheduleRepository,
    ScheduleFrequency,
    format_next_schedule_summary,
    format_scheduler_cycle_report,
    format_schedules_table,
)
from src.csv_importer import format_imported_records_table, import_csv_file
from src.data_collection import (
    format_collection_report,
    run_automated_collection,
    seed_default_sources,
)
from src.data_sources import DataSourceManager, SourceType
from src.exceptions import DataSourceError
from src.file_storage import (
    DEFAULT_COLLECTION_ERRORS_PATH,
    DEFAULT_COLLECTION_HISTORY_PATH,
    DEFAULT_PROPERTIES_CSV_PATH,
    DEFAULT_SCHEDULES_PATH,
    DEFAULT_STORAGE_PATH,
    JsonSourceRepository,
)
from src.location_extractor import (
    extract_and_store_locations,
    format_location_extraction_report,
)
from src.price_extractor import extract_and_store_prices, format_price_extraction_report
from src.specification_extractor import (
    extract_and_store_specifications,
    format_specification_extraction_report,
)


# --- Argument Parser Setup ---
# Configure CLI subcommands and options for managing property data sources.
def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for property data source management."""
    parser = argparse.ArgumentParser(
        prog="realestate",
        description="Real Estate Data Collection & Analysis Tool - Data Source Management.",
    )
    parser.add_argument(
        "--storage",
        type=Path,
        default=DEFAULT_STORAGE_PATH,
        help=f"Path to JSON source registry file (default: {DEFAULT_STORAGE_PATH})",
    )
    parser.add_argument(
        "--schedule-storage",
        type=Path,
        default=None,
        help=f"Path to JSON collection schedules file (default: {DEFAULT_SCHEDULES_PATH})",
    )
    parser.add_argument(
        "--error-storage",
        type=Path,
        default=None,
        help=f"Path to JSON collection error log file (default: {DEFAULT_COLLECTION_ERRORS_PATH})",
    )
    parser.add_argument(
        "--history-storage",
        type=Path,
        default=None,
        help=f"Path to JSON collection history file (default: {DEFAULT_COLLECTION_HISTORY_PATH})",
    )

    subparsers = parser.add_subparsers(dest="command")

    # add
    add_parser = subparsers.add_parser("add", help="Add a new property data source.")
    add_parser.add_argument("--name", required=True, help="Unique source name.")
    add_parser.add_argument(
        "--type",
        required=True,
        dest="source_type",
        help=f"Source type ({SourceType.choices_str()}).",
    )
    add_parser.add_argument(
        "--location",
        required=True,
        help="Endpoint URL (http/https) or feed path (for csv_feed).",
    )
    add_parser.add_argument("--description", default="", help="Optional source notes.")
    add_parser.add_argument(
        "--reliability",
        type=float,
        default=1.0,
        help="Reliability score between 0.0 and 1.0 (default: 1.0).",
    )
    add_parser.add_argument(
        "--inactive",
        action="store_true",
        help="Register source as inactive initially.",
    )

    # list
    list_parser = subparsers.add_parser("list", help="Display available property data sources.")
    list_parser.add_argument(
        "--active-only",
        action="store_true",
        help="Show only active data sources.",
    )
    list_parser.add_argument(
        "--type",
        dest="source_type",
        default=None,
        help=f"Filter by source type ({SourceType.choices_str()}).",
    )
    list_parser.add_argument(
        "--min-reliability",
        type=float,
        default=0.0,
        help="Minimum reliability score between 0.0 and 1.0 (default: 0.0).",
    )

    # show
    show_parser = subparsers.add_parser("show", help="Display details for one data source.")
    show_parser.add_argument("identifier", help="Source ID or name.")

    # update
    update_parser = subparsers.add_parser("update", help="Update an existing data source.")
    update_parser.add_argument("identifier", help="Source ID or name to update.")
    update_parser.add_argument("--name", default=None, help="New source name.")
    update_parser.add_argument(
        "--type",
        dest="source_type",
        default=None,
        help=f"New source type ({SourceType.choices_str()}).",
    )
    update_parser.add_argument("--location", default=None, help="New source URL or path.")
    update_parser.add_argument("--description", default=None, help="New description.")
    update_parser.add_argument(
        "--reliability",
        type=float,
        default=None,
        help="New reliability score between 0.0 and 1.0.",
    )
    status_group = update_parser.add_mutually_exclusive_group()
    status_group.add_argument(
        "--active",
        dest="is_active",
        action="store_const",
        const=True,
        default=None,
        help="Mark source as active.",
    )
    status_group.add_argument(
        "--inactive",
        dest="is_active",
        action="store_const",
        const=False,
        help="Mark source as inactive.",
    )

    # remove
    remove_parser = subparsers.add_parser("remove", help="Remove an unwanted data source.")
    remove_parser.add_argument("identifier", help="Source ID or name to remove.")

    # collect (User Story 3: Automated Property Data Collection)
    collect_parser = subparsers.add_parser(
        "collect",
        help="Automatically collect property records from configured data sources.",
    )
    collect_parser.add_argument(
        "--min-reliability",
        type=float,
        default=0.5,
        help="Minimum reliability threshold (default: 0.5).",
    )
    collect_parser.add_argument(
        "--type",
        dest="source_type",
        default=None,
        help=f"Filter configured sources by type ({SourceType.choices_str()}).",
    )
    collect_parser.add_argument(
        "--persist",
        action="store_true",
        help="Persist new non-duplicate records to Data/properties.csv (enabled by default).",
    )
    collect_parser.add_argument(
        "--no-save",
        action="store_true",
        help="Extract and report records without writing to Data/properties.csv.",
    )
    collect_parser.add_argument(
        "--allow-duplicates",
        action="store_true",
        help="Disable duplicate property filtering during collection.",
    )
    collect_parser.add_argument(
        "--output-csv",
        type=Path,
        default=DEFAULT_PROPERTIES_CSV_PATH,
        help=f"Target CSV path for collected properties (default: {DEFAULT_PROPERTIES_CSV_PATH})",
    )
    collect_parser.add_argument(
        "--seed-defaults",
        action="store_true",
        help="Seed built-in local sample CSV/JSON sources from Data/ before collecting.",
    )

    # seed-sources (register built-in Data/ sample datasets into data_sources.json)
    seed_parser = subparsers.add_parser(
        "seed-sources",
        help="Register built-in sample CSV/JSON property data sources from Data/.",
    )
    seed_parser.add_argument(
        "--data-dir",
        type=Path,
        default=None,
        help="Optional directory containing sample_properties.csv / student_accommodations.json.",
    )

    # import-csv (User Story 2: CSV Data Importing)
    import_parser = subparsers.add_parser(
        "import-csv",
        help="Upload and import property records from a CSV file.",
    )
    import_parser.add_argument("file_path", help="Path to the CSV file to upload.")
    import_parser.add_argument(
        "--output-csv",
        type=Path,
        default=DEFAULT_PROPERTIES_CSV_PATH,
        help=f"Target CSV storage path (default: {DEFAULT_PROPERTIES_CSV_PATH})",
    )
    import_parser.add_argument(
        "--no-save",
        action="store_true",
        help="Validate and display CSV rows without persisting to storage.",
    )

    # extract-prices (Sprint 02 - User Story 1: Property Price Extraction)
    extract_parser = subparsers.add_parser(
        "extract-prices",
        help="Identify, extract, and store property prices from collected property data.",
    )
    extract_parser.add_argument(
        "--input-csv",
        type=Path,
        default=DEFAULT_PROPERTIES_CSV_PATH,
        help=f"Source CSV file of collected properties (default: {DEFAULT_PROPERTIES_CSV_PATH})",
    )
    extract_parser.add_argument(
        "--output-csv",
        type=Path,
        default=None,
        help="Destination CSV path (defaults to updating --input-csv).",
    )
    extract_parser.add_argument(
        "--no-save",
        action="store_true",
        help="Extract and report prices without writing changes to CSV.",
    )

    # extract-locations (Sprint 02 - User Story 2: Property Location Extraction)
    loc_parser = subparsers.add_parser(
        "extract-locations",
        help="Identify, extract, and store city, area, and postcode details for collected properties.",
    )
    loc_parser.add_argument(
        "--input-csv",
        type=Path,
        default=None,
        help=f"Source CSV file of collected properties (default: {DEFAULT_PROPERTIES_CSV_PATH})",
    )
    loc_parser.add_argument(
        "--output-csv",
        type=Path,
        default=None,
        help="Destination CSV path (defaults to updating --input-csv).",
    )
    loc_parser.add_argument(
        "--no-save",
        action="store_true",
        help="Extract and report locations without writing changes to CSV.",
    )
    loc_parser.add_argument(
        "--no-components",
        action="store_true",
        help="Only format the 'location' field without adding 'city', 'area', and 'postcode' columns.",
    )

    # extract-specs (Sprint 02 - User Story 3: Property Specification Extraction)
    specs_parser = subparsers.add_parser(
        "extract-specs",
        help="Identify, extract, and store bedrooms, bathrooms, and property type specifications.",
    )
    specs_parser.add_argument(
        "--input-csv",
        type=Path,
        default=None,
        help=f"Source CSV file of collected properties (default: {DEFAULT_PROPERTIES_CSV_PATH})",
    )
    specs_parser.add_argument(
        "--output-csv",
        type=Path,
        default=None,
        help="Destination CSV path (defaults to updating --input-csv).",
    )
    specs_parser.add_argument(
        "--no-save",
        action="store_true",
        help="Extract and report specifications without writing changes to CSV.",
    )

    # schedule-set (Sprint 03 - User Story 1: Collection Scheduling)
    sched_set = subparsers.add_parser(
        "schedule-set",
        help="Set a new automated collection schedule with selected dates and time.",
    )
    sched_set.add_argument("--name", required=True, help="Unique schedule name.")
    sched_set.add_argument(
        "--frequency",
        default="daily",
        help=f"Recurrence frequency ({ScheduleFrequency.choices_str()}); default: daily.",
    )
    sched_set.add_argument(
        "--time",
        required=True,
        dest="run_time",
        help="Collection time (e.g. '09:30' or '9:30 AM').",
    )
    sched_set.add_argument(
        "--dates",
        default="",
        help="Comma-separated collection dates YYYY-MM-DD (for 'once' / specific dates).",
    )
    sched_set.add_argument(
        "--days",
        default="",
        help="Comma-separated weekdays for weekly cadence (e.g. 'mon,wed,fri').",
    )
    sched_set.add_argument(
        "--day-of-month",
        type=int,
        default=None,
        help="Day of month 1-31 for monthly cadence.",
    )
    sched_set.add_argument(
        "--start-date",
        default="",
        help="Optional start date (YYYY-MM-DD).",
    )
    sched_set.add_argument(
        "--min-reliability",
        type=float,
        default=0.5,
        help="Minimum source reliability score 0.0-1.0 (default: 0.5).",
    )
    sched_set.add_argument(
        "--source-type",
        default=None,
        help=f"Optional source type filter ({SourceType.choices_str()}).",
    )
    sched_set.add_argument("--inactive", action="store_true", help="Create schedule as inactive.")

    # schedule-list
    sched_list = subparsers.add_parser(
        "schedule-list",
        help="Display configured collection schedules and upcoming run times.",
    )
    sched_list.add_argument(
        "--active-only",
        action="store_true",
        help="Show only active schedules.",
    )

    # schedule-next
    subparsers.add_parser(
        "schedule-next",
        help="Display the next scheduled collection date and time.",
    )

    # schedule-run
    sched_run = subparsers.add_parser(
        "schedule-run",
        help="Start automated collection according to configured schedules.",
    )
    sched_run.add_argument(
        "--now",
        default=None,
        help="Optional ISO timestamp (e.g. '2026-12-20T09:30:00') to evaluate due schedules.",
    )
    sched_run.add_argument(
        "--schedule",
        default=None,
        help="Optional schedule ID or name to run immediately.",
    )
    sched_run.add_argument(
        "--output-csv",
        type=Path,
        default=None,
        help=f"Destination CSV path (default: {DEFAULT_PROPERTIES_CSV_PATH})",
    )
    sched_run.add_argument(
        "--no-save",
        action="store_true",
        help="Execute without writing collected records to CSV.",
    )

    # schedule-remove
    sched_remove = subparsers.add_parser(
        "schedule-remove",
        help="Remove a configured collection schedule by ID or name.",
    )
    sched_remove.add_argument("identifier", help="Schedule ID or name to remove.")

    # errors-list (Sprint 03 - User Story 2: Collection Error Handling)
    err_list = subparsers.add_parser(
        "errors-list",
        help="Display recorded collection failures and clear error messages.",
    )
    err_list.add_argument(
        "--status",
        default="all",
        choices=["all", "pending_retry", "resolved", "permanently_failed"],
        help="Filter failures by lifecycle status (default: all).",
    )

    # errors-retry
    err_retry = subparsers.add_parser(
        "errors-retry",
        help="Retry a specific failed collection task or all pending failed tasks.",
    )
    err_retry.add_argument(
        "identifier",
        nargs="?",
        default=None,
        help="Failure ID, source ID, or source name to retry (omit when using --all).",
    )
    err_retry.add_argument(
        "--all",
        action="store_true",
        help="Retry all tasks marked pending_retry.",
    )
    err_retry.add_argument(
        "--output-csv",
        type=Path,
        default=None,
        help=f"Destination CSV path (default: {DEFAULT_PROPERTIES_CSV_PATH})",
    )
    err_retry.add_argument(
        "--no-save",
        action="store_true",
        help="Retry without persisting recovered records to CSV.",
    )
    err_retry.add_argument(
        "--max-retries",
        type=int,
        default=None,
        help="Optional retry attempt cap override.",
    )

    # errors-clear
    err_clear = subparsers.add_parser(
        "errors-clear",
        help="Remove resolved error records or dismiss a specific failure record.",
    )
    err_clear.add_argument(
        "--identifier",
        default=None,
        help="Optional specific failure ID/source name to dismiss (otherwise clears resolved entries).",
    )

    # history-list (Sprint 03 - User Story 3: Collection History Tracking)
    hist_list = subparsers.add_parser(
        "history-list",
        help="View previous property collection records, dates, times, and totals.",
    )
    hist_list.add_argument(
        "--activity-type",
        default="all",
        choices=["all", *sorted(VALID_ACTIVITY_TYPES)],
        help="Filter history by activity type (default: all).",
    )
    hist_list.add_argument(
        "--status",
        default="all",
        choices=["all", "success", "partial", "failed"],
        help="Filter history by completion status (default: all).",
    )
    hist_list.add_argument(
        "--date-from",
        default=None,
        help="Optional inclusive start date YYYY-MM-DD.",
    )
    hist_list.add_argument(
        "--date-to",
        default=None,
        help="Optional inclusive end date YYYY-MM-DD.",
    )
    hist_list.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Optional maximum number of recent records to display.",
    )

    # history-show
    hist_show = subparsers.add_parser(
        "history-show",
        help="Display detailed information for one previous collection record.",
    )
    hist_show.add_argument("history_id", help="Collection history record ID.")

    # history-clear
    subparsers.add_parser(
        "history-clear",
        help="Clear all saved collection history records.",
    )

    # interactive
    subparsers.add_parser("interactive", help="Launch interactive source management menu.")

    return parser


# --- Interactive Input Helpers ---
# Prompt for an optional float (returns None when user leaves input blank).
def _prompt_optional_float(
    prompt: str,
    input_fn: Callable[[str], str],
    output_fn: Callable[[str], None],
) -> float | None:
    while True:
        raw = input_fn(prompt).strip()
        if raw == "":
            return None
        try:
            return float(raw)
        except ValueError:
            output_fn("Please enter a valid number between 0.0 and 1.0, or leave blank.")


# Prompt for an optional yes/no boolean (returns None when user leaves input blank).
def _prompt_optional_bool(
    prompt: str,
    input_fn: Callable[[str], str],
    output_fn: Callable[[str], None],
) -> bool | None:
    while True:
        raw = input_fn(prompt).strip().lower()
        if raw == "":
            return None
        if raw in {"y", "yes", "true", "active", "1"}:
            return True
        if raw in {"n", "no", "false", "inactive", "0"}:
            return False
        output_fn("Please enter 'y'/'n' (or leave blank to keep current value).")


# --- Interactive CSV Import Handler (User Story 2) ---
# Standalone interactive handler for User Story 2, also callable from a shared main.py menu.
def handle_import_csv_data(
    target_csv_path: str | Path = DEFAULT_PROPERTIES_CSV_PATH,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Prompt for a CSV file path, validate required columns, and import property records."""
    try:
        file_path = input_fn("Enter path to CSV file to upload: ")
    except EOFError:
        return 0

    try:
        result = import_csv_file(
            file_path=file_path,
            target_csv_path=target_csv_path,
            persist=True,
        )
    except DataSourceError as exc:
        output_fn(f"\nError: {exc}")
        return 1

    output_fn(
        f"\nImported {result.records_imported} of {result.records_read} record(s) "
        f"from '{result.source_path}' into '{result.target_path}'."
    )
    output_fn("\n" + format_imported_records_table(result.records))
    return 0


# --- Interactive Automated Collection Handler (User Story 3) ---
# Standalone interactive handler for User Story 3, also callable from a shared main.py menu.
def handle_run_automated_collection(
    manager: DataSourceManager | None = None,
    target_csv_path: str | Path = DEFAULT_PROPERTIES_CSV_PATH,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
    history_manager: CollectionHistoryManager | None = None,
) -> int:
    """Run automated property collection across configured sources and print a report."""
    mgr = manager or DataSourceManager()
    hist_mgr = history_manager if history_manager is not None else CollectionHistoryManager()
    min_rel = _prompt_optional_float(
        "Minimum source reliability 0.0-1.0 (default 0.5): ",
        input_fn,
        output_fn,
    )
    threshold = 0.5 if min_rel is None else min_rel

    # Auto-seed built-in Data/ sample feeds if the registry starts empty.
    if not mgr.list_sources():
        seeded = seed_default_sources(mgr)
        if seeded:
            output_fn(f"\n[Info] Seeded {len(seeded)} default local data source(s) from Data/.")

    try:
        result = run_automated_collection(
            manager=mgr,
            min_reliability=threshold,
            persist_to_properties_csv=True,
            target_csv_path=target_csv_path,
            deduplicate=True,
        )
        hist_mgr.record_collection_result(result, activity_type="automated_collection")
    except DataSourceError as exc:
        output_fn(f"\nError: {exc}")
        return 1

    output_fn("\n" + format_collection_report(result))
    return 0


# --- Interactive Property Price Extraction Handler (Sprint 02 - User Story 1) ---
# Standalone interactive handler for Sprint 02 US1, also callable from a shared main.py menu.
def handle_extract_property_prices(
    source_csv_path: str | Path = DEFAULT_PROPERTIES_CSV_PATH,
    target_csv_path: str | Path | None = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Extract property prices from collected data, store with matching records, and report."""
    try:
        entered = input_fn(
            f"Enter collected CSV path [press Enter for {source_csv_path}]: "
        ).strip()
    except EOFError:
        return 0

    chosen_source = Path(entered) if entered else Path(source_csv_path)
    chosen_target = Path(target_csv_path) if target_csv_path is not None else chosen_source

    try:
        result = extract_and_store_prices(
            source_csv_path=chosen_source,
            target_csv_path=chosen_target,
            persist=True,
        )
    except DataSourceError as exc:
        output_fn(f"\nError: {exc}")
        return 1

    output_fn("\n" + format_price_extraction_report(result))
    return 0


# --- Interactive Property Location Extraction Handler (Sprint 02 - User Story 2) ---
# Standalone interactive handler for Sprint 02 US2, also callable from a shared main.py menu.
def handle_extract_property_locations(
    source_csv_path: str | Path | None = None,
    target_csv_path: str | Path | None = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Extract city, area, and postcode details, store with matching records, and report."""
    effective_default = Path(source_csv_path) if source_csv_path is not None else DEFAULT_PROPERTIES_CSV_PATH
    try:
        entered = input_fn(
            f"Enter collected CSV path [press Enter for {effective_default}]: "
        ).strip()
    except EOFError:
        return 0

    chosen_source = Path(entered) if entered else effective_default
    chosen_target = Path(target_csv_path) if target_csv_path is not None else chosen_source

    try:
        result = extract_and_store_locations(
            source_csv_path=chosen_source,
            target_csv_path=chosen_target,
            persist=True,
        )
    except DataSourceError as exc:
        output_fn(f"\nError: {exc}")
        return 1

    output_fn("\n" + format_location_extraction_report(result))
    return 0


# --- Interactive Property Specification Extraction Handler (Sprint 02 - User Story 3) ---
# Standalone interactive handler for Sprint 02 US3, also callable from a shared main.py menu.
def handle_extract_property_specifications(
    source_csv_path: str | Path | None = None,
    target_csv_path: str | Path | None = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Extract bedrooms, bathrooms, and property_type details, store with matching records, and report."""
    effective_default = Path(source_csv_path) if source_csv_path is not None else DEFAULT_PROPERTIES_CSV_PATH
    try:
        entered = input_fn(
            f"Enter collected CSV path [press Enter for {effective_default}]: "
        ).strip()
    except EOFError:
        return 0

    chosen_source = Path(entered) if entered else effective_default
    chosen_target = Path(target_csv_path) if target_csv_path is not None else chosen_source

    try:
        result = extract_and_store_specifications(
            source_csv_path=chosen_source,
            target_csv_path=chosen_target,
            persist=True,
        )
    except DataSourceError as exc:
        output_fn(f"\nError: {exc}")
        return 1

    output_fn("\n" + format_specification_extraction_report(result))
    return 0


# --- Interactive Collection Scheduling Handler (Sprint 03 - User Story 1) ---
# Standalone interactive handler for Sprint 03 US1, also callable from a shared main.py menu.
def handle_manage_collection_schedule(
    manager: DataSourceManager | None = None,
    scheduler: CollectionScheduler | None = None,
    target_csv_path: str | Path | None = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Interactive menu for setting collection schedules, picking dates/times, running due jobs, and viewing next run."""
    mgr = manager or DataSourceManager()
    sched_mgr = scheduler or CollectionScheduler()
    sub_menu = (
        "\n" + "=" * 70 + "\n"
        "              AUTOMATED COLLECTION SCHEDULING (SPRINT 03)             \n"
        + "=" * 70 + "\n"
        "  1. Display schedules & next scheduled collection time\n"
        "  2. Set a new collection schedule (dates & time)\n"
        "  3. Start due scheduled collection(s) now\n"
        "  4. Run a specific schedule immediately\n"
        "  5. Remove a collection schedule\n"
        "  6. Return to main menu\n"
        + "=" * 70
    )

    while True:
        output_fn(sub_menu)
        try:
            sub_choice = input_fn("Select a scheduling option (1-6): ").strip()
        except EOFError:
            return 0

        if sub_choice == "1":
            try:
                schedules = sched_mgr.list_schedules()
                output_fn("\n" + format_schedules_table(schedules))
                output_fn("\n" + format_next_schedule_summary(sched_mgr))
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "2":
            try:
                name = input_fn("Schedule name: ")
                freq = input_fn(
                    f"Frequency ({ScheduleFrequency.choices_str()}) [default: daily]: "
                ).strip() or "daily"
                run_time = input_fn("Collection time (HH:MM or e.g. '9:30 AM'): ")
                dates_raw = ""
                days_raw = ""
                dom_val: int | None = None
                start_date = ""
                if freq.lower() == "once":
                    dates_raw = input_fn(
                        "Collection date(s) (YYYY-MM-DD, comma-separated): "
                    )
                elif freq.lower() == "weekly":
                    days_raw = input_fn(
                        "Weekdays (e.g. 'mon,wed,fri', optional): "
                    )
                    start_date = input_fn("Start date (YYYY-MM-DD, optional): ").strip()
                elif freq.lower() == "monthly":
                    dom_raw = input_fn("Day of month (1-31, optional): ").strip()
                    if dom_raw:
                        dom_val = int(dom_raw)
                    start_date = input_fn("Start date (YYYY-MM-DD, optional): ").strip()
                else:
                    start_date = input_fn("Start date (YYYY-MM-DD, optional): ").strip()

                min_rel = _prompt_optional_float(
                    "Minimum source reliability 0.0-1.0 (default 0.5): ",
                    input_fn,
                    output_fn,
                )
                created = sched_mgr.set_schedule(
                    name=name,
                    frequency=freq,
                    run_time=run_time,
                    scheduled_dates=dates_raw,
                    days_of_week=days_raw,
                    day_of_month=dom_val,
                    start_date=start_date,
                    min_reliability=0.5 if min_rel is None else min_rel,
                )
                output_fn(
                    f"\nSaved schedule '{created.name}' (ID: {created.schedule_id}). "
                    f"Next scheduled collection: {created.next_run_at}"
                )
            except ValueError:
                output_fn("\nError: Day of month must be an integer between 1 and 31.")
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "3":
            try:
                now_raw = input_fn(
                    "Reference date/time YYYY-MM-DDTHH:MM:SS [Enter for current time]: "
                ).strip() or None
                cycle = sched_mgr.run_due_collections(
                    now=now_raw,
                    manager=mgr,
                    target_csv_path=target_csv_path,
                )
                output_fn("\n" + format_scheduler_cycle_report(cycle))
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "4":
            try:
                identifier = input_fn("Enter schedule ID or name to run now: ")
                record = sched_mgr.run_schedule_now(
                    identifier,
                    manager=mgr,
                    target_csv_path=target_csv_path,
                )
                output_fn(
                    f"\nRan '{record.schedule_name}': {record.message} "
                    f"Next scheduled run: {record.next_scheduled_at or 'None'}"
                )
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "5":
            try:
                identifier = input_fn("Enter schedule ID or name to remove: ")
                removed = sched_mgr.remove_schedule(identifier)
                output_fn(
                    f"\nRemoved schedule '{removed.name}' (ID: {removed.schedule_id})."
                )
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "6":
            return 0

        else:
            output_fn("Invalid choice. Please enter a number from 1 to 6.")


# --- Interactive Collection Error Handling Handler (Sprint 03 - User Story 2) ---
# Standalone interactive handler for Sprint 03 US2, also callable from a shared main.py menu.
def handle_manage_collection_errors(
    manager: DataSourceManager | None = None,
    error_manager: CollectionErrorManager | None = None,
    target_csv_path: str | Path | None = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Interactive menu for viewing recorded collection errors, clear messages, and retrying failed tasks."""
    mgr = manager or DataSourceManager()
    err_mgr = error_manager if error_manager is not None else CollectionErrorManager()
    sub_menu = (
        "\n" + "=" * 70 + "\n"
        "              COLLECTION ERROR HANDLING & RETRY (SPRINT 03)           \n"
        + "=" * 70 + "\n"
        "  1. View all recorded collection errors & clear messages\n"
        "  2. View pending retry failures only\n"
        "  3. Retry a specific failed collection task\n"
        "  4. Retry all pending failed collection tasks\n"
        "  5. Clear resolved error records\n"
        "  6. Return to main menu\n"
        + "=" * 70
    )

    while True:
        output_fn(sub_menu)
        try:
            sub_choice = input_fn("Select an error-handling option (1-6): ").strip()
        except EOFError:
            return 0

        if sub_choice == "1":
            try:
                failures = err_mgr.list_failures()
                output_fn("\n" + format_collection_errors_report(failures))
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "2":
            try:
                pending = err_mgr.list_failures(status="pending_retry")
                output_fn("\n" + format_collection_errors_report(pending))
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "3":
            try:
                identifier = input_fn("Enter failure ID, source ID, or source name to retry: ")
                outcome = err_mgr.retry_failed_task(
                    identifier,
                    manager=mgr,
                    target_csv_path=target_csv_path,
                )
                output_fn(f"\n{outcome.message} (status={outcome.status})")
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "4":
            try:
                batch = err_mgr.retry_all_pending(
                    manager=mgr,
                    target_csv_path=target_csv_path,
                )
                output_fn("\n" + format_retry_report(batch))
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "5":
            try:
                removed = err_mgr.clear_resolved()
                output_fn(f"\nCleared {removed} resolved failure record(s).")
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "6":
            return 0

        else:
            output_fn("Invalid choice. Please enter a number from 1 to 6.")


# --- Interactive Collection History Handler (Sprint 03 - User Story 3) ---
# Standalone interactive handler for Sprint 03 US3, also callable from a shared main.py menu.
def handle_view_collection_history(
    history_manager: CollectionHistoryManager | None = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Interactive menu for viewing previous property collection records, dates, times, and counts."""
    hist_mgr = history_manager if history_manager is not None else CollectionHistoryManager()
    sub_menu = (
        "\n" + "=" * 70 + "\n"
        "              PROPERTY COLLECTION HISTORY TRACKING (SPRINT 03)        \n"
        + "=" * 70 + "\n"
        "  1. View all previous collection records & totals\n"
        "  2. Filter history by activity type\n"
        "  3. Filter history by date range\n"
        "  4. View full details of a collection record\n"
        "  5. Clear collection history\n"
        "  6. Return to main menu\n"
        + "=" * 70
    )

    while True:
        output_fn(sub_menu)
        try:
            sub_choice = input_fn("Select a history option (1-6): ").strip()
        except EOFError:
            return 0

        if sub_choice == "1":
            try:
                entries = hist_mgr.list_history()
                summary = hist_mgr.get_summary_stats()
                output_fn("\n" + format_collection_history_report(entries, summary=summary))
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "2":
            try:
                act = input_fn(
                    f"Activity type ({'/'.join(sorted(VALID_ACTIVITY_TYPES))}/all) [default: all]: "
                ).strip() or "all"
                entries = hist_mgr.list_history(activity_type=act)
                output_fn("\n" + format_collection_history_report(entries))
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "3":
            try:
                d_from = input_fn("Start date (YYYY-MM-DD, optional): ").strip() or None
                d_to = input_fn("End date (YYYY-MM-DD, optional): ").strip() or None
                entries = hist_mgr.list_history(date_from=d_from, date_to=d_to)
                output_fn("\n" + format_collection_history_report(entries))
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "4":
            try:
                hid = input_fn("Enter History ID: ")
                entry = hist_mgr.get_history_entry(hid)
                output_fn("\n" + format_collection_history_details(entry))
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "5":
            try:
                removed = hist_mgr.clear_history()
                output_fn(f"\nCleared {removed} collection history record(s).")
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif sub_choice == "6":
            return 0

        else:
            output_fn("Invalid choice. Please enter a number from 1 to 6.")


# --- Interactive Console Menu ---
# Menu handler matching Member 2's main.py style for easy fusion into a shared main menu.
def handle_manage_property_data_sources(
    manager: DataSourceManager | None = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
    target_csv_path: str | Path | None = None,
    scheduler: CollectionScheduler | None = None,
    error_manager: CollectionErrorManager | None = None,
    history_manager: CollectionHistoryManager | None = None,
) -> int:
    """Run an interactive menu loop for managing sources, imports, collection, Sprint 02 extractors, and Sprint 03 tools."""
    mgr = manager or DataSourceManager()
    sched_mgr = scheduler or CollectionScheduler()
    err_mgr = error_manager if error_manager is not None else CollectionErrorManager()
    hist_mgr = history_manager if history_manager is not None else CollectionHistoryManager()
    resolved_csv_path = Path(target_csv_path) if target_csv_path is not None else DEFAULT_PROPERTIES_CSV_PATH
    menu = (
        "\n" + "=" * 70 + "\n"
        "         PROPERTY DATA COLLECTION & SOURCE MANAGEMENT          \n"
        + "=" * 70 + "\n"
        "  1. Display available data sources\n"
        "  2. Add a property data source\n"
        "  3. Update a property data source\n"
        "  4. Remove an unwanted data source\n"
        "  5. View data source details\n"
        "  6. Import property data from CSV file\n"
        "  7. Run automated property data collection\n"
        "  8. Extract property prices from collected data\n"
        "  9. Extract property locations from collected data\n"
        " 10. Extract property specifications from collected data\n"
        " 11. Manage automated collection schedule\n"
        " 12. View & retry collection errors\n"
        " 13. View property collection history\n"
        " 14. Exit\n"
        + "=" * 70
    )

    while True:
        output_fn(menu)
        try:
            choice = input_fn("Select an option (1-14): ").strip()
        except EOFError:
            output_fn("Exiting.")
            return 0

        if choice == "1":
            try:
                sources = mgr.list_sources()
                output_fn("\n" + mgr.format_sources_table(sources))
            except DataSourceError as exc:
                output_fn(f"Error: {exc}")

        elif choice == "2":
            try:
                name = input_fn("Source name: ")
                source_type = input_fn(f"Source type ({SourceType.choices_str()}): ")
                location = input_fn("Source URL or feed path: ")
                description = input_fn("Description (optional): ")
                reliability = _prompt_optional_float(
                    "Reliability score 0.0-1.0 (default 1.0): ",
                    input_fn,
                    output_fn,
                )
                active_choice = _prompt_optional_bool(
                    "Active? [Y/n] (default Y): ",
                    input_fn,
                    output_fn,
                )
                created = mgr.add_source(
                    name=name,
                    source_type=source_type,
                    location=location,
                    description=description,
                    reliability_score=1.0 if reliability is None else reliability,
                    is_active=True if active_choice is None else active_choice,
                )
                output_fn(f"\nAdded source '{created.name}' (ID: {created.source_id}).")
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif choice == "3":
            try:
                identifier = input_fn("Enter source ID or name to update: ")
                existing = mgr.get_source(identifier)
                output_fn(f"\nEditing '{existing.name}' (press Enter to keep current value):")
                name = input_fn(f"Name [{existing.name}]: ").strip() or None
                source_type = (
                    input_fn(f"Type [{existing.source_type.value}]: ").strip() or None
                )
                location = input_fn(f"Location [{existing.location}]: ").strip() or None
                description_raw = input_fn(
                    f"Description [{existing.description or '-'}]: "
                )
                description = description_raw if description_raw != "" else None
                reliability = _prompt_optional_float(
                    f"Reliability [{existing.reliability_score:.2f}]: ",
                    input_fn,
                    output_fn,
                )
                is_active = _prompt_optional_bool(
                    f"Active [{'y' if existing.is_active else 'n'}]: ",
                    input_fn,
                    output_fn,
                )
                updated = mgr.update_source(
                    existing.source_id,
                    name=name,
                    source_type=source_type,
                    location=location,
                    description=description,
                    reliability_score=reliability,
                    is_active=is_active,
                )
                output_fn(f"\nUpdated source '{updated.name}' (ID: {updated.source_id}).")
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif choice == "4":
            try:
                identifier = input_fn("Enter source ID or name to remove: ")
                confirm = input_fn(
                    f"Confirm removal of '{identifier}'? [y/N]: "
                ).strip().lower()
                if confirm not in {"y", "yes"}:
                    output_fn("Removal cancelled.")
                    continue
                removed = mgr.remove_source(identifier)
                output_fn(f"\nRemoved source '{removed.name}' (ID: {removed.source_id}).")
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif choice == "5":
            try:
                identifier = input_fn("Enter source ID or name: ")
                source = mgr.get_source(identifier)
                output_fn("\n" + mgr.format_source_details(source))
            except DataSourceError as exc:
                output_fn(f"\nError: {exc}")

        elif choice == "6":
            handle_import_csv_data(
                target_csv_path=resolved_csv_path,
                input_fn=input_fn,
                output_fn=output_fn,
            )

        elif choice == "7":
            handle_run_automated_collection(
                manager=mgr,
                target_csv_path=resolved_csv_path,
                input_fn=input_fn,
                output_fn=output_fn,
                history_manager=hist_mgr,
            )

        elif choice == "8":
            handle_extract_property_prices(
                source_csv_path=resolved_csv_path,
                target_csv_path=resolved_csv_path,
                input_fn=input_fn,
                output_fn=output_fn,
            )

        elif choice == "9":
            handle_extract_property_locations(
                source_csv_path=resolved_csv_path,
                target_csv_path=resolved_csv_path,
                input_fn=input_fn,
                output_fn=output_fn,
            )

        elif choice == "10":
            handle_extract_property_specifications(
                source_csv_path=resolved_csv_path,
                target_csv_path=resolved_csv_path,
                input_fn=input_fn,
                output_fn=output_fn,
            )

        elif choice == "11":
            handle_manage_collection_schedule(
                manager=mgr,
                scheduler=sched_mgr,
                target_csv_path=resolved_csv_path,
                input_fn=input_fn,
                output_fn=output_fn,
            )

        elif choice == "12":
            handle_manage_collection_errors(
                manager=mgr,
                error_manager=err_mgr,
                target_csv_path=resolved_csv_path,
                input_fn=input_fn,
                output_fn=output_fn,
            )

        elif choice == "13":
            handle_view_collection_history(
                history_manager=hist_mgr,
                input_fn=input_fn,
                output_fn=output_fn,
            )

        elif choice == "14":
            output_fn("Goodbye.")
            return 0

        else:
            output_fn("Invalid choice. Please enter a number from 1 to 14.")


# --- CLI Entry Point ---
# Dispatch CLI arguments to either interactive mode or a specific subcommand.
def main(
    argv: Sequence[str] | None = None,
    *,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
    error_fn: Callable[[str], None] | None = None,
) -> int:
    """Entry point for the property data source management CLI."""
    parser = build_parser()
    args = parser.parse_args(argv)
    err_out = error_fn or (lambda msg: print(msg, file=sys.stderr))
    manager = DataSourceManager(JsonSourceRepository(args.storage))
    scheduler = CollectionScheduler(JsonScheduleRepository(args.schedule_storage))
    error_manager = CollectionErrorManager(JsonCollectionErrorRepository(args.error_storage))
    history_manager = CollectionHistoryManager(
        JsonCollectionHistoryRepository(args.history_storage)
    )

    if args.command in (None, "interactive"):
        return handle_manage_property_data_sources(
            manager,
            input_fn=input_fn,
            output_fn=output_fn,
            scheduler=scheduler,
            error_manager=error_manager,
            history_manager=history_manager,
        )

    try:
        if args.command == "add":
            created = manager.add_source(
                name=args.name,
                source_type=args.source_type,
                location=args.location,
                description=args.description,
                reliability_score=args.reliability,
                is_active=not args.inactive,
            )
            output_fn(f"Added source '{created.name}' (ID: {created.source_id}).")
            return 0

        if args.command == "list":
            sources = manager.list_sources(
                active_only=args.active_only,
                source_type=args.source_type,
                min_reliability=args.min_reliability,
            )
            output_fn(manager.format_sources_table(sources))
            return 0

        if args.command == "show":
            source = manager.get_source(args.identifier)
            output_fn(manager.format_source_details(source))
            return 0

        if args.command == "update":
            updated = manager.update_source(
                args.identifier,
                name=args.name,
                source_type=args.source_type,
                location=args.location,
                description=args.description,
                reliability_score=args.reliability,
                is_active=args.is_active,
            )
            output_fn(f"Updated source '{updated.name}' (ID: {updated.source_id}).")
            return 0

        if args.command == "remove":
            removed = manager.remove_source(args.identifier)
            output_fn(f"Removed source '{removed.name}' (ID: {removed.source_id}).")
            return 0

        if args.command == "collect":
            if getattr(args, "seed_defaults", False):
                seed_default_sources(manager)
            managed = run_collection_with_error_handling(
                manager=manager,
                error_manager=error_manager,
                min_reliability=args.min_reliability,
                source_type=args.source_type,
                persist_to_properties_csv=not args.no_save,
                target_csv_path=args.output_csv,
                deduplicate=not args.allow_duplicates,
            )
            history_manager.record_collection_result(
                managed.collection_result,
                activity_type="automated_collection",
            )
            output_fn(format_managed_collection_report(managed))
            return 0

        if args.command == "seed-sources":
            seeded = seed_default_sources(manager, data_dir=args.data_dir)
            if seeded:
                output_fn(f"Seeded {len(seeded)} default data source(s):")
                output_fn(manager.format_sources_table(seeded))
            else:
                output_fn("No new default data sources were added (already present or missing in Data/).")
            return 0

        if args.command == "import-csv":
            result = import_csv_file(
                file_path=args.file_path,
                target_csv_path=args.output_csv,
                persist=not args.no_save,
            )
            if not args.no_save:
                history_manager.record_csv_import(result)
            if args.no_save:
                output_fn(
                    f"Validated {result.records_read} record(s) from '{result.source_path}'."
                )
            else:
                output_fn(
                    f"Imported {result.records_imported} of {result.records_read} record(s) "
                    f"from '{result.source_path}' into '{result.target_path}'."
                )
            output_fn(format_imported_records_table(result.records))
            return 0

        if args.command == "extract-prices":
            result = extract_and_store_prices(
                source_csv_path=args.input_csv,
                target_csv_path=args.output_csv,
                persist=not args.no_save,
            )
            output_fn(format_price_extraction_report(result))
            return 0

        if args.command == "extract-locations":
            result = extract_and_store_locations(
                source_csv_path=args.input_csv,
                target_csv_path=args.output_csv,
                persist=not args.no_save,
                include_component_columns=not args.no_components,
            )
            output_fn(format_location_extraction_report(result))
            return 0

        if args.command == "extract-specs":
            result = extract_and_store_specifications(
                source_csv_path=args.input_csv,
                target_csv_path=args.output_csv,
                persist=not args.no_save,
            )
            output_fn(format_specification_extraction_report(result))
            return 0

        if args.command == "schedule-set":
            created = scheduler.set_schedule(
                name=args.name,
                frequency=args.frequency,
                run_time=args.run_time,
                scheduled_dates=args.dates,
                days_of_week=args.days,
                day_of_month=args.day_of_month,
                start_date=args.start_date,
                min_reliability=args.min_reliability,
                source_type=args.source_type,
                is_active=not args.inactive,
            )
            output_fn(
                f"Saved schedule '{created.name}' (ID: {created.schedule_id}). "
                f"Next scheduled collection: {created.next_run_at or 'None'}"
            )
            return 0

        if args.command == "schedule-list":
            schedules = scheduler.list_schedules(active_only=args.active_only)
            output_fn(format_schedules_table(schedules))
            output_fn(format_next_schedule_summary(scheduler))
            return 0

        if args.command == "schedule-next":
            output_fn(format_next_schedule_summary(scheduler))
            return 0

        if args.command == "schedule-run":
            if args.schedule:
                record = scheduler.run_schedule_now(
                    args.schedule,
                    now=args.now,
                    manager=manager,
                    target_csv_path=args.output_csv,
                    persist_to_properties_csv=not args.no_save,
                )
                if record.collection_result is not None:
                    history_manager.record_collection_result(
                        record.collection_result,
                        activity_type="scheduled_collection",
                        notes=f"Schedule: {record.schedule_name}",
                        collected_at=record.executed_at,
                    )
                output_fn(
                    f"Executed '{record.schedule_name}': {record.message} "
                    f"Next scheduled collection: {record.next_scheduled_at or 'None'}"
                )
                if record.collection_result is not None:
                    output_fn(format_collection_report(record.collection_result))
                return 0
            cycle = scheduler.run_due_collections(
                now=args.now,
                manager=manager,
                target_csv_path=args.output_csv,
                persist_to_properties_csv=not args.no_save,
            )
            for run in cycle.runs:
                if run.collection_result is not None:
                    history_manager.record_collection_result(
                        run.collection_result,
                        activity_type="scheduled_collection",
                        notes=f"Schedule: {run.schedule_name}",
                        collected_at=run.executed_at,
                    )
            output_fn(format_scheduler_cycle_report(cycle))
            return 0

        if args.command == "schedule-remove":
            removed = scheduler.remove_schedule(args.identifier)
            output_fn(
                f"Removed schedule '{removed.name}' (ID: {removed.schedule_id})."
            )
            return 0

        if args.command == "errors-list":
            failures = error_manager.list_failures(status=args.status)
            output_fn(format_collection_errors_report(failures))
            return 0

        if args.command == "errors-retry":
            if args.all:
                batch = error_manager.retry_all_pending(
                    manager=manager,
                    target_csv_path=args.output_csv,
                    persist_to_properties_csv=not args.no_save,
                    max_retries_override=args.max_retries,
                )
                for outcome in batch.outcomes:
                    history_manager.record_retry_outcome(outcome, collected_at=batch.retried_at)
                output_fn(format_retry_report(batch))
                return 0 if batch.failed_count == 0 else 1
            if not args.identifier:
                err_out("Error: Provide a failure/source identifier or pass --all.")
                return 1
            outcome = error_manager.retry_failed_task(
                args.identifier,
                manager=manager,
                target_csv_path=args.output_csv,
                persist_to_properties_csv=not args.no_save,
                max_retries_override=args.max_retries,
            )
            history_manager.record_retry_outcome(outcome)
            output_fn(f"{outcome.message} (status={outcome.status})")
            return 0 if outcome.succeeded else 1

        if args.command == "errors-clear":
            if args.identifier:
                removed = error_manager.dismiss_failure(args.identifier)
                output_fn(
                    f"Dismissed failure '{removed.failure_id}' for '{removed.source_name}'."
                )
            else:
                cleared = error_manager.clear_resolved()
                output_fn(f"Cleared {cleared} resolved failure record(s).")
            return 0

        if args.command == "history-list":
            entries = history_manager.list_history(
                activity_type=args.activity_type,
                status=args.status,
                date_from=args.date_from,
                date_to=args.date_to,
                limit=args.limit,
            )
            summary = history_manager.get_summary_stats()
            output_fn(format_collection_history_report(entries, summary=summary))
            return 0

        if args.command == "history-show":
            entry = history_manager.get_history_entry(args.history_id)
            output_fn(format_collection_history_details(entry))
            return 0

        if args.command == "history-clear":
            cleared = history_manager.clear_history()
            output_fn(f"Cleared {cleared} collection history record(s).")
            return 0
    except DataSourceError as exc:
        err_out(f"Error: {exc}")
        return 1

    return 0
