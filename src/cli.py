# ==============================================================================
# File: src/cli.py
# Purpose: Provides CLI subcommands and interactive console handlers for Sprint 01 (US1-US3)
#          and Sprint 02 (US1: Price Extraction, US2: Location Extraction, US3: Spec Extraction).
# ==============================================================================

"""Command-line and interactive interface for Property Data Source Management."""

# --- Imports ---
from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Callable, Sequence

from src.csv_importer import format_imported_records_table, import_csv_file
from src.data_collection import format_collection_report, run_automated_collection
from src.data_sources import DataSourceManager, SourceType
from src.exceptions import DataSourceError
from src.file_storage import DEFAULT_PROPERTIES_CSV_PATH, DEFAULT_STORAGE_PATH, JsonSourceRepository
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
) -> int:
    """Run automated property collection across configured sources and print a report."""
    mgr = manager or DataSourceManager()
    min_rel = _prompt_optional_float(
        "Minimum source reliability 0.0-1.0 (default 0.5): ",
        input_fn,
        output_fn,
    )
    threshold = 0.5 if min_rel is None else min_rel

    try:
        result = run_automated_collection(
            manager=mgr,
            min_reliability=threshold,
            persist_to_properties_csv=True,
            target_csv_path=target_csv_path,
            deduplicate=True,
        )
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


# --- Interactive Console Menu ---
# Menu handler matching Member 2's main.py style for easy fusion into a shared main menu.
def handle_manage_property_data_sources(
    manager: DataSourceManager | None = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
    target_csv_path: str | Path | None = None,
) -> int:
    """Run an interactive menu loop for managing sources, CSV imports, collection, prices, locations, and specs."""
    mgr = manager or DataSourceManager()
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
        " 11. Exit\n"
        + "=" * 70
    )

    while True:
        output_fn(menu)
        try:
            choice = input_fn("Select an option (1-11): ").strip()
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
            output_fn("Goodbye.")
            return 0

        else:
            output_fn("Invalid choice. Please enter a number from 1 to 11.")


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

    if args.command in (None, "interactive"):
        return handle_manage_property_data_sources(
            manager,
            input_fn=input_fn,
            output_fn=output_fn,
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
            result = run_automated_collection(
                manager=manager,
                min_reliability=args.min_reliability,
                source_type=args.source_type,
                persist_to_properties_csv=not args.no_save,
                target_csv_path=args.output_csv,
                deduplicate=not args.allow_duplicates,
            )
            output_fn(format_collection_report(result))
            return 0

        if args.command == "import-csv":
            result = import_csv_file(
                file_path=args.file_path,
                target_csv_path=args.output_csv,
                persist=not args.no_save,
            )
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
    except DataSourceError as exc:
        err_out(f"Error: {exc}")
        return 1

    return 0
