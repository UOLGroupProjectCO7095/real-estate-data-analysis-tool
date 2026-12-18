# ==============================================================================
# File: src/cli.py
# Purpose: Provides CLI subcommands and an interactive console handler for User Story 1
#          (Property Data Source Management) that plugs directly into the main project menu.
# ==============================================================================

"""Command-line and interactive interface for Property Data Source Management."""

# --- Imports ---
from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Callable, Sequence

from src.data_collection import collect_from_registered_sources
from src.data_sources import DataSourceManager, SourceType
from src.exceptions import DataSourceError
from src.file_storage import DEFAULT_PROPERTIES_CSV_PATH, DEFAULT_STORAGE_PATH, JsonSourceRepository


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

    # collect
    collect_parser = subparsers.add_parser(
        "collect",
        help="Collect property rows from active reliable CSV sources into Data/properties.csv.",
    )
    collect_parser.add_argument(
        "--min-reliability",
        type=float,
        default=0.5,
        help="Minimum reliability threshold (default: 0.5).",
    )
    collect_parser.add_argument(
        "--persist",
        action="store_true",
        help="Append collected rows to Data/properties.csv.",
    )
    collect_parser.add_argument(
        "--output-csv",
        type=Path,
        default=DEFAULT_PROPERTIES_CSV_PATH,
        help=f"Target CSV path when --persist is set (default: {DEFAULT_PROPERTIES_CSV_PATH})",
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


# --- Interactive Console Menu ---
# Menu handler matching Member 2's main.py style for easy fusion into a shared main menu.
def handle_manage_property_data_sources(
    manager: DataSourceManager | None = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Run an interactive menu loop for managing property data sources."""
    mgr = manager or DataSourceManager()
    menu = (
        "\n" + "=" * 70 + "\n"
        "              PROPERTY DATA SOURCE MANAGEMENT              \n"
        + "=" * 70 + "\n"
        "  1. Display available data sources\n"
        "  2. Add a property data source\n"
        "  3. Update a property data source\n"
        "  4. Remove an unwanted data source\n"
        "  5. View data source details\n"
        "  6. Return / Exit\n"
        + "=" * 70
    )

    while True:
        output_fn(menu)
        try:
            choice = input_fn("Select an option (1-6): ").strip()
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
            output_fn("Goodbye.")
            return 0

        else:
            output_fn("Invalid choice. Please enter a number from 1 to 6.")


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
            records = collect_from_registered_sources(
                manager=manager,
                min_reliability=args.min_reliability,
                persist_to_properties_csv=args.persist,
                target_csv_path=args.output_csv,
            )
            output_fn(f"Collected {len(records)} property records from reliable sources.")
            return 0
    except DataSourceError as exc:
        err_out(f"Error: {exc}")
        return 1

    return 0
