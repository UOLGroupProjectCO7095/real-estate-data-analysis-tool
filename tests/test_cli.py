# ==============================================================================
# File: tests/test_cli.py
# Purpose: Verifies end-to-end CLI subcommands and the interactive console menu workflow.
# ==============================================================================

"""Unit tests for src.cli and the interactive management menu."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.cli import (
    handle_extract_property_locations,
    handle_extract_property_prices,
    handle_extract_property_specifications,
    handle_manage_collection_errors,
    handle_manage_collection_schedule,
    handle_manage_property_data_sources,
    handle_run_automated_collection,
    handle_view_collection_history,
    main,
)
from src.data_sources import DataSourceManager
from src.file_storage import JsonSourceRepository


# --- CLI & Interactive Menu Test Suite ---
class TestCli(unittest.TestCase):
    # Provision a temporary JSON storage path and helper to invoke CLI commands.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.storage_path = str(Path(self._tmpdir.name) / "data_sources.json")

    def _run(self, *args: str) -> tuple[int, list[str], list[str]]:
        out: list[str] = []
        err: list[str] = []
        prefix = ["--storage", self.storage_path]
        if "--schedule-storage" not in args:
            prefix.extend(
                ["--schedule-storage", str(Path(self._tmpdir.name) / "default_schedules.json")]
            )
        if "--error-storage" not in args:
            prefix.extend(
                ["--error-storage", str(Path(self._tmpdir.name) / "default_errors.json")]
            )
        if "--history-storage" not in args:
            prefix.extend(
                ["--history-storage", str(Path(self._tmpdir.name) / "default_history.json")]
            )
        code = main(
            [*prefix, *args],
            output_fn=out.append,
            error_fn=err.append,
        )
        return code, out, err

    # Verify full CLI lifecycle: list (empty) -> add -> list -> update -> show -> remove.
    def test_cli_crud_workflow(self) -> None:
        # Empty list
        code, out, err = self._run("list")
        self.assertEqual(code, 0)
        self.assertEqual(err, [])
        self.assertIn("No property data sources found.", out[0])

        # Add
        code, out, _ = self._run(
            "add",
            "--name",
            "City MLS",
            "--type",
            "mls",
            "--location",
            "https://mls.city.example.com",
            "--reliability",
            "0.9",
        )
        self.assertEqual(code, 0)
        self.assertIn("Added source 'City MLS'", out[0])

        # List
        code, out, _ = self._run("list")
        self.assertEqual(code, 0)
        self.assertIn("City MLS", out[0])
        self.assertIn("0.90", out[0])

        # Update
        code, out, _ = self._run(
            "update",
            "City MLS",
            "--location",
            "https://v2.mls.city.example.com",
            "--inactive",
        )
        self.assertEqual(code, 0)
        self.assertIn("Updated source 'City MLS'", out[0])

        # Show
        code, out, _ = self._run("show", "City MLS")
        self.assertEqual(code, 0)
        self.assertIn("https://v2.mls.city.example.com", out[0])
        self.assertIn("inactive", out[0])

        # Remove
        code, out, _ = self._run("remove", "City MLS")
        self.assertEqual(code, 0)
        self.assertIn("Removed source 'City MLS'", out[0])

        # Removing again fails cleanly
        code, _, err = self._run("remove", "City MLS")
        self.assertEqual(code, 1)
        self.assertIn("was not found", err[0])

    # Verify CLI import-csv subcommand handles valid uploads and displays errors for invalid CSVs.
    def test_cli_import_csv_valid_and_invalid(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        valid_csv = tmp_dir / "valid_upload.csv"
        target_csv = tmp_dir / "stored_properties.csv"
        valid_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP9001,house,Birmingham,320000,3,2,https://example.com/9001\n",
            encoding="utf-8",
        )

        code, out, err = self._run(
            "import-csv",
            str(valid_csv),
            "--output-csv",
            str(target_csv),
        )
        self.assertEqual(code, 0)
        self.assertEqual(err, [])
        self.assertIn("Imported 1 of 1 record(s)", out[0])
        self.assertIn("PROP9001", out[1])

        bad_csv = tmp_dir / "bad_upload.csv"
        bad_csv.write_text("property_id,location\nPROP1,London\n", encoding="utf-8")
        code, _, err = self._run(
            "import-csv",
            str(bad_csv),
            "--output-csv",
            str(target_csv),
        )
        self.assertEqual(code, 1)
        self.assertIn("missing required column(s)", err[0])

    # Verify CLI collect subcommand runs automated collection, avoids duplicates, and prints report.
    def test_cli_automated_collect_and_report(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        feed_csv = tmp_dir / "source_feed.csv"
        target_csv = tmp_dir / "collected_properties.csv"
        feed_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP7001,apartment,Oxford OX1,395000,2,1,https://example.com/7001\n",
            encoding="utf-8",
        )
        code, _, _ = self._run(
            "add",
            "--name",
            "Oxford Feed",
            "--type",
            "csv_feed",
            "--location",
            str(feed_csv),
            "--reliability",
            "0.95",
        )
        self.assertEqual(code, 0)

        code, out, err = self._run("collect", "--output-csv", str(target_csv))
        self.assertEqual(code, 0)
        self.assertEqual(err, [])
        self.assertIn("AUTOMATED PROPERTY COLLECTION REPORT", out[0])
        self.assertIn("New Records Added  : 1", out[0])

        # Second collect run should skip the already-collected property.
        code, out, _ = self._run("collect", "--output-csv", str(target_csv))
        self.assertEqual(code, 0)
        self.assertIn("Duplicates Skipped : 1", out[0])
        self.assertIn("New Records Added  : 0", out[0])

    # Verify CLI extract-prices subcommand extracts, stores, and reports missing/invalid prices.
    def test_cli_extract_prices_and_report(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        in_csv = tmp_dir / "collected.csv"
        out_csv = tmp_dir / "extracted.csv"
        in_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP8101,apartment,London,£380k,2,1,https://example.com/8101\n"
            "PROP8102,house,Leeds,N/A,3,2,https://example.com/8102\n",
            encoding="utf-8",
        )

        code, out, err = self._run(
            "extract-prices",
            "--input-csv",
            str(in_csv),
            "--output-csv",
            str(out_csv),
        )
        self.assertEqual(code, 0)
        self.assertEqual(err, [])
        self.assertIn("PROPERTY PRICE EXTRACTION REPORT", out[0])
        self.assertIn("Extracted Valid    : 1", out[0])
        self.assertIn("Missing Prices     : 1", out[0])
        self.assertIn("380000", out_csv.read_text(encoding="utf-8"))

    # Verify CLI extract-locations subcommand extracts city/area/postcode and reports missing items.
    def test_cli_extract_locations_and_report(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        in_csv = tmp_dir / "collected_locations.csv"
        out_csv = tmp_dir / "extracted_locations.csv"
        in_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP8301,apartment,\"Camden, London NW1 8QH\",380000,2,1,https://example.com/8301\n"
            "PROP8302,house,Unknown,295000,3,2,https://example.com/8302\n",
            encoding="utf-8",
        )

        code, out, err = self._run(
            "extract-locations",
            "--input-csv",
            str(in_csv),
            "--output-csv",
            str(out_csv),
        )
        self.assertEqual(code, 0)
        self.assertEqual(err, [])
        self.assertIn("PROPERTY LOCATION EXTRACTION REPORT", out[0])
        self.assertIn("Extracted Valid    : 1", out[0])
        self.assertIn("Missing Locations  : 1", out[0])
        saved_text = out_csv.read_text(encoding="utf-8")
        self.assertIn("Camden", saved_text)
        self.assertIn("London", saved_text)
        self.assertIn("NW1 8QH", saved_text)

    # Verify CLI extract-specs subcommand extracts bedrooms, bathrooms, and property_type.
    def test_cli_extract_specs_and_report(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        in_csv = tmp_dir / "collected_specs.csv"
        out_csv = tmp_dir / "extracted_specs.csv"
        in_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP8501,Semi Detached,Leeds LS6,340000,3 beds,1.5 baths,https://example.com/8501\n"
            "PROP8502,N/A,Manchester,210000,,unknown,https://example.com/8502\n",
            encoding="utf-8",
        )

        code, out, err = self._run(
            "extract-specs",
            "--input-csv",
            str(in_csv),
            "--output-csv",
            str(out_csv),
        )
        self.assertEqual(code, 0)
        self.assertEqual(err, [])
        self.assertIn("PROPERTY SPECIFICATION EXTRACTION REPORT", out[0])
        self.assertIn("Complete Specs       : 1", out[0])
        self.assertIn("All Missing Specs    : 1", out[0])
        saved_text = out_csv.read_text(encoding="utf-8")
        self.assertIn("semi-detached", saved_text)
        self.assertIn(",3,1.5,", saved_text)

    # Verify interactive console menu prompts for adding, listing, updating, and removing.
    def test_interactive_menu_flow(self) -> None:
        answers = iter(
            [
                "2",  # Add
                "County CSV",
                "csv_feed",
                "Data/county.csv",
                "Weekly county export",
                "0.88",
                "y",
                "1",  # Display
                "3",  # Update
                "County CSV",
                "",  # keep name
                "",  # keep type
                "",  # keep location
                "Updated export notes",
                "0.91",
                "",  # keep active
                "4",  # Remove
                "County CSV",
                "y",
                "14",  # Exit
            ]
        )
        outputs: list[str] = []
        code = main(
            ["--storage", self.storage_path, "interactive"],
            input_fn=lambda _prompt: next(answers),
            output_fn=outputs.append,
        )
        self.assertEqual(code, 0)
        joined = "\n".join(outputs)
        self.assertIn("Added source 'County CSV'", joined)
        self.assertIn("County CSV", joined)
        self.assertIn("Updated source 'County CSV'", joined)
        self.assertIn("Removed source 'County CSV'", joined)
        self.assertIn("Goodbye.", joined)

    # Verify interactive option 6 imports a valid CSV and prints an error for an invalid CSV.
    def test_interactive_import_csv_menu_option(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        valid_csv = tmp_dir / "menu_upload.csv"
        bad_csv = tmp_dir / "menu_invalid.txt"
        target_csv = tmp_dir / "menu_properties.csv"
        valid_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP9002,studio,Leeds LS1,145,1,1,https://example.com/9002\n",
            encoding="utf-8",
        )
        bad_csv.write_text("not a csv", encoding="utf-8")

        answers = iter(
            [
                "6",
                str(bad_csv),
                "6",
                str(valid_csv),
                "14",
            ]
        )
        outputs: list[str] = []
        manager = DataSourceManager(JsonSourceRepository(self.storage_path))
        code = handle_manage_property_data_sources(
            manager=manager,
            input_fn=lambda _prompt: next(answers),
            output_fn=outputs.append,
            target_csv_path=target_csv,
        )
        self.assertEqual(code, 0)
        joined = "\n".join(outputs)
        self.assertIn("Error: Invalid file type '.txt'", joined)
        self.assertIn("Imported 1 of 1 record(s)", joined)
        self.assertIn("PROP9002", joined)

    # Verify interactive automated collection handler and menu option 7 produce a collection report.
    def test_interactive_automated_collection_option(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        feed_csv = tmp_dir / "interactive_feed.csv"
        target_csv = tmp_dir / "interactive_collected.csv"
        feed_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP7002,studio,Cardiff CF1,150,1,1,https://example.com/7002\n",
            encoding="utf-8",
        )
        manager = DataSourceManager(JsonSourceRepository(self.storage_path))
        manager.add_source(
            name="Cardiff Feed",
            source_type="csv_feed",
            location=str(feed_csv),
            reliability_score=0.9,
        )

        answers = iter(["7", "", "14"])
        outputs: list[str] = []
        code = handle_manage_property_data_sources(
            manager=manager,
            input_fn=lambda _prompt: next(answers),
            output_fn=outputs.append,
            target_csv_path=target_csv,
        )
        self.assertEqual(code, 0)
        joined = "\n".join(outputs)
        self.assertIn("AUTOMATED PROPERTY COLLECTION REPORT", joined)
        self.assertIn("Cardiff Feed", joined)
        self.assertIn("New Records Added  : 1", joined)

        direct_outputs: list[str] = []
        direct_code = handle_run_automated_collection(
            manager=manager,
            target_csv_path=target_csv,
            input_fn=lambda _prompt: "",
            output_fn=direct_outputs.append,
        )
        self.assertEqual(direct_code, 0)
        self.assertIn("Duplicates Skipped : 1", direct_outputs[0])

    # Verify interactive option 8 extracts prices and handles missing CSV files cleanly.
    def test_interactive_extract_prices_option(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        target_csv = tmp_dir / "menu_prices.csv"
        target_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP8201,studio,Bristol,£160 pw,1,1,https://example.com/8201\n"
            "PROP8202,house,Bristol,bad_price,3,2,https://example.com/8202\n",
            encoding="utf-8",
        )
        manager = DataSourceManager(JsonSourceRepository(self.storage_path))
        answers = iter(["8", "", "14"])
        outputs: list[str] = []
        code = handle_manage_property_data_sources(
            manager=manager,
            input_fn=lambda _prompt: next(answers),
            output_fn=outputs.append,
            target_csv_path=target_csv,
        )
        self.assertEqual(code, 0)
        joined = "\n".join(outputs)
        self.assertIn("PROPERTY PRICE EXTRACTION REPORT", joined)
        self.assertIn("Extracted Valid    : 1", joined)
        self.assertIn("Invalid Prices     : 1", joined)
        self.assertIn(",160,", target_csv.read_text(encoding="utf-8"))

        err_outputs: list[str] = []
        err_code = handle_extract_property_prices(
            source_csv_path=tmp_dir / "missing.csv",
            input_fn=lambda _prompt: "",
            output_fn=err_outputs.append,
        )
        self.assertEqual(err_code, 1)
        self.assertIn("Error: Property data file not found", err_outputs[0])

    # Verify interactive option 9 extracts locations and handles missing CSV files cleanly.
    def test_interactive_extract_locations_option(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        target_csv = tmp_dir / "menu_locations.csv"
        target_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP8401,studio,\"Clifton, Bristol BS8 4AB\",160,1,1,https://example.com/8401\n"
            "PROP8402,house,N/A,250000,3,2,https://example.com/8402\n",
            encoding="utf-8",
        )
        manager = DataSourceManager(JsonSourceRepository(self.storage_path))
        answers = iter(["9", "", "14"])
        outputs: list[str] = []
        code = handle_manage_property_data_sources(
            manager=manager,
            input_fn=lambda _prompt: next(answers),
            output_fn=outputs.append,
            target_csv_path=target_csv,
        )
        self.assertEqual(code, 0)
        joined = "\n".join(outputs)
        self.assertIn("PROPERTY LOCATION EXTRACTION REPORT", joined)
        self.assertIn("Extracted Valid    : 1", joined)
        self.assertIn("Missing Locations  : 1", joined)
        saved_text = target_csv.read_text(encoding="utf-8")
        self.assertIn("Bristol", saved_text)
        self.assertIn("BS8 4AB", saved_text)

        err_outputs: list[str] = []
        err_code = handle_extract_property_locations(
            source_csv_path=tmp_dir / "missing_locations.csv",
            input_fn=lambda _prompt: "",
            output_fn=err_outputs.append,
        )
        self.assertEqual(err_code, 1)
        self.assertIn("Error: Property data file not found", err_outputs[0])

    # Verify interactive option 10 extracts specifications and handles missing CSV files cleanly.
    def test_interactive_extract_specs_option(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        target_csv = tmp_dir / "menu_specs.csv"
        target_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP8601,en suite,Bristol BS8,165,1,1 bath,https://example.com/8601\n"
            "PROP8602,house,Bristol,250000,TBD,2,https://example.com/8602\n",
            encoding="utf-8",
        )
        manager = DataSourceManager(JsonSourceRepository(self.storage_path))
        answers = iter(["10", "", "14"])
        outputs: list[str] = []
        code = handle_manage_property_data_sources(
            manager=manager,
            input_fn=lambda _prompt: next(answers),
            output_fn=outputs.append,
            target_csv_path=target_csv,
        )
        self.assertEqual(code, 0)
        joined = "\n".join(outputs)
        self.assertIn("PROPERTY SPECIFICATION EXTRACTION REPORT", joined)
        self.assertIn("Complete Specs       : 1", joined)
        self.assertIn("Partial Specs        : 1", joined)
        self.assertIn(",ensuite,", target_csv.read_text(encoding="utf-8"))

        err_outputs: list[str] = []
        err_code = handle_extract_property_specifications(
            source_csv_path=tmp_dir / "missing_specs.csv",
            input_fn=lambda _prompt: "",
            output_fn=err_outputs.append,
        )
        self.assertEqual(err_code, 1)
        self.assertIn("Error: Property data file not found", err_outputs[0])

    # Verify CLI schedule subcommands (set, list, next, run, remove) and interactive option 11.
    def test_cli_and_interactive_collection_scheduling(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        sched_path = tmp_dir / "schedules.json"
        feed_csv = tmp_dir / "sched_feed.csv"
        out_csv = tmp_dir / "sched_out.csv"
        feed_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP9501,studio,Leeds LS1,145,1,1,https://example.com/9501\n",
            encoding="utf-8",
        )
        self._run(
            "add",
            "--name",
            "Leeds Feed",
            "--type",
            "csv_feed",
            "--location",
            str(feed_csv),
            "--reliability",
            "0.95",
        )

        # CLI schedule-set
        code, out, err = self._run(
            "--schedule-storage",
            str(sched_path),
            "schedule-set",
            "--name",
            "Daily Sync",
            "--frequency",
            "daily",
            "--time",
            "09:00",
            "--start-date",
            "2099-01-01",
        )
        self.assertEqual(code, 0)
        self.assertEqual(err, [])
        self.assertIn("Saved schedule 'Daily Sync'", out[0])
        self.assertIn("2099-01-01T09:00:00", out[0])

        # CLI schedule-next
        code, out, _ = self._run("--schedule-storage", str(sched_path), "schedule-next")
        self.assertEqual(code, 0)
        self.assertIn("2099-01-01T09:00:00", out[0])

        # CLI schedule-run using --now when due
        code, out, _ = self._run(
            "--schedule-storage",
            str(sched_path),
            "schedule-run",
            "--now",
            "2099-01-01T09:05:00",
            "--output-csv",
            str(out_csv),
        )
        self.assertEqual(code, 0)
        self.assertIn("Executed Runs      : 1", out[0])
        self.assertIn("PROP9501", out_csv.read_text(encoding="utf-8"))

        # CLI schedule-remove
        code, out, _ = self._run(
            "--schedule-storage",
            str(sched_path),
            "schedule-remove",
            "Daily Sync",
        )
        self.assertEqual(code, 0)
        self.assertIn("Removed schedule 'Daily Sync'", out[0])

        # Interactive scheduling handler (and menu option 11)
        from src.collection_scheduler import CollectionScheduler, JsonScheduleRepository

        manager = DataSourceManager(JsonSourceRepository(self.storage_path))
        scheduler = CollectionScheduler(JsonScheduleRepository(sched_path))
        answers = iter(
            [
                "11",  # Open scheduling submenu
                "2",   # Set schedule
                "Menu Daily",
                "daily",
                "10:15",
                "2099-05-01",
                "",    # default reliability
                "1",   # View schedules & next run
                "6",   # Back to main menu
                "14",  # Exit
            ]
        )
        outputs: list[str] = []
        menu_code = handle_manage_property_data_sources(
            manager=manager,
            input_fn=lambda _prompt: next(answers),
            output_fn=outputs.append,
            target_csv_path=out_csv,
            scheduler=scheduler,
        )
        self.assertEqual(menu_code, 0)
        joined = "\n".join(outputs)
        self.assertIn("Saved schedule 'Menu Daily'", joined)
        self.assertIn("2099-05-01T10:15:00", joined)
        self.assertTrue(callable(handle_manage_collection_schedule))

    # Verify CLI error-handling subcommands (errors-list, errors-retry, errors-clear) & option 12.
    def test_cli_and_interactive_collection_error_handling(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        err_path = tmp_dir / "errors.json"
        feed_csv = tmp_dir / "retry_feed.csv"
        out_csv = tmp_dir / "recovered.csv"

        # Register a CSV feed pointing to a initially-missing path, then collect -> records error!
        self._run(
            "add",
            "--name",
            "Recoverable CSV",
            "--type",
            "csv_feed",
            "--location",
            str(feed_csv),
            "--reliability",
            "0.95",
        )
        code, out, _ = self._run(
            "--error-storage",
            str(err_path),
            "collect",
            "--output-csv",
            str(out_csv),
        )
        self.assertEqual(code, 0)
        self.assertIn("COLLECTION ERROR & FAILURE LOG", out[0])
        self.assertIn("Recoverable CSV", out[0])

        # List recorded failures
        code, out, _ = self._run(
            "--error-storage",
            str(err_path),
            "errors-list",
            "--status",
            "pending_retry",
        )
        self.assertEqual(code, 0)
        self.assertIn("PENDING_RETRY", out[0])

        # Fix underlying CSV file, then retry via CLI errors-retry --all
        feed_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP9801,house,York YO1,330000,3,2,https://example.com/9801\n",
            encoding="utf-8",
        )
        code, out, _ = self._run(
            "--error-storage",
            str(err_path),
            "errors-retry",
            "--all",
            "--output-csv",
            str(out_csv),
        )
        self.assertEqual(code, 0)
        self.assertIn("Resolved           : 1", out[0])
        self.assertIn("PROP9801", out_csv.read_text(encoding="utf-8"))

        # Clear resolved errors via CLI errors-clear
        code, out, _ = self._run("--error-storage", str(err_path), "errors-clear")
        self.assertEqual(code, 0)
        self.assertIn("Cleared 1 resolved failure record(s).", out[0])

        # Interactive error handling handler & menu option 12
        from src.collection_error_handler import CollectionErrorManager, JsonCollectionErrorRepository

        manager = DataSourceManager(JsonSourceRepository(self.storage_path))
        err_mgr = CollectionErrorManager(JsonCollectionErrorRepository(err_path))
        err_mgr.record_failure(
            source_id="SRC_MENU",
            source_name="Recoverable CSV",
            source_type="csv_feed",
            source_location=str(feed_csv),
            error="Temporary failure",
        )
        answers = iter(
            [
                "12",  # Open error handling submenu
                "2",   # View pending failures
                "4",   # Retry all pending
                "5",   # Clear resolved
                "6",   # Back to main menu
                "14",  # Exit
            ]
        )
        outputs: list[str] = []
        menu_code = handle_manage_property_data_sources(
            manager=manager,
            input_fn=lambda _prompt: next(answers),
            output_fn=outputs.append,
            target_csv_path=out_csv,
            error_manager=err_mgr,
        )
        self.assertEqual(menu_code, 0)
        joined = "\n".join(outputs)
        self.assertIn("COLLECTION ERROR & FAILURE LOG", joined)
        self.assertIn("COLLECTION RETRY EXECUTION REPORT", joined)
        self.assertIn("Cleared 1 resolved failure record(s).", joined)
        self.assertTrue(callable(handle_manage_collection_errors))

    # Verify CLI history subcommands (history-list, history-show, history-clear) & interactive option 13.
    def test_cli_and_interactive_collection_history(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        hist_path = tmp_dir / "history.json"
        feed_csv = tmp_dir / "hist_feed.csv"
        out_csv = tmp_dir / "hist_out.csv"
        feed_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP9901,flat,Sheffield S1,215000,2,1,https://example.com/9901\n",
            encoding="utf-8",
        )
        self._run(
            "add",
            "--name",
            "Sheffield Feed",
            "--type",
            "csv_feed",
            "--location",
            str(feed_csv),
            "--reliability",
            "0.95",
        )

        # Running collect automatically records a collection history entry.
        code, _, _ = self._run(
            "--history-storage",
            str(hist_path),
            "collect",
            "--output-csv",
            str(out_csv),
        )
        self.assertEqual(code, 0)

        code, out, err = self._run(
            "--history-storage",
            str(hist_path),
            "history-list",
        )
        self.assertEqual(code, 0)
        self.assertEqual(err, [])
        self.assertIn("PROPERTY COLLECTION HISTORY REPORT", out[0])
        self.assertIn("automated_collection", out[0])
        self.assertIn("Sheffield Feed", out[0])

        from src.collection_history import CollectionHistoryManager, JsonCollectionHistoryRepository

        hist_mgr = CollectionHistoryManager(JsonCollectionHistoryRepository(hist_path))
        latest = hist_mgr.list_history(limit=1)[0]

        code, out, _ = self._run(
            "--history-storage",
            str(hist_path),
            "history-show",
            latest.history_id,
        )
        self.assertEqual(code, 0)
        self.assertIn(f"History ID           : {latest.history_id}", out[0])
        self.assertIn("Properties Collected : 1", out[0])

        # Interactive menu option 13 views history and clears it cleanly.
        manager = DataSourceManager(JsonSourceRepository(self.storage_path))
        answers = iter(
            [
                "13",              # Open history submenu
                "1",               # View all history
                "4",               # Inspect entry by ID
                latest.history_id,
                "5",               # Clear history
                "6",               # Return to main menu
                "14",              # Exit
            ]
        )
        outputs: list[str] = []
        menu_code = handle_manage_property_data_sources(
            manager=manager,
            input_fn=lambda _prompt: next(answers),
            output_fn=outputs.append,
            target_csv_path=out_csv,
            history_manager=hist_mgr,
        )
        self.assertEqual(menu_code, 0)
        joined = "\n".join(outputs)
        self.assertIn("PROPERTY COLLECTION HISTORY REPORT", joined)
        self.assertIn("Cleared 1 collection history record(s).", joined)
        self.assertTrue(callable(handle_view_collection_history))

    # Verify seed-sources CLI command and collect --seed-defaults workflow.
    def test_cli_seed_sources_and_collect(self) -> None:
        tmp_dir = Path(self._tmpdir.name)
        seed_dir = tmp_dir / "custom_data"
        seed_dir.mkdir()
        (seed_dir / "sample_properties.csv").write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "CLI_SEED_1,apartment,London E1,420000,2,1,https://example.com/cliseed1\n",
            encoding="utf-8",
        )
        (seed_dir / "student_accommodations.json").write_text(
            '[{"property_id":"CLI_SEED_2","property_type":"studio","location":"Leeds LS1","price":140,"bedrooms":1,"bathrooms":1,"listing_url":"https://example.com/cliseed2"}]',
            encoding="utf-8",
        )

        code, out, err = self._run("seed-sources", "--data-dir", str(seed_dir))
        self.assertEqual(code, 0)
        self.assertEqual(err, [])
        self.assertIn("Seeded 2 default data source(s):", out[0])

        out_csv = tmp_dir / "seeded_props.csv"
        c_code, c_out, c_err = self._run("collect", "--output-csv", str(out_csv))
        self.assertEqual(c_code, 0)
        self.assertEqual(c_err, [])
        self.assertIn("New Records Added  : 2", c_out[0])


if __name__ == "__main__":
    unittest.main()
