# ==============================================================================
# File: 259053956_sasidaran66/test/whitebox/branch_and_statement_coverage/test_white_box_coverage.py
# Purpose: White-Box Test Suite (Statement, Branch & Path Coverage)
#          targeting internal decision branches across Sprints 01-03 (Student User ID: 259053956_sasidaran66).
# ==============================================================================

"""
White-Box Test Suite (Statement, Branch, and Path Coverage).

Technique: White-Box Testing -> Control-Flow & Decision/Branch Coverage.
Targets: Internal branches in file_storage, csv_importer, data_collection,
         price_extractor, location_extractor, specification_extractor,
         collection_scheduler, collection_error_handler, and collection_history.
Author: Member 1 (Data Collection - 259053956_sasidaran66)
"""

# --- Imports ---
from datetime import datetime
from pathlib import Path
import tempfile
import unittest

from src.collection_error_handler import CollectionErrorManager, JsonCollectionErrorRepository, classify_collection_error
from src.collection_history import CollectionHistoryManager, JsonCollectionHistoryRepository
from src.collection_scheduler import CollectionSchedule, ScheduleFrequency, compute_next_run_at
from src.csv_importer import check_required_columns
from src.data_collection import (
    _collect_from_single_source,
    _collect_json_candidates,
    _normalize_area_text,
    _normalize_single_record,
    _resolve_local_file_path,
    deduplicate_property_records,
)
from src.data_sources import DataSource, SourceType
from src.exceptions import CollectionRetryError, DataSourceError, InvalidCsvFileError
from src.file_storage import append_properties_csv, load_properties_csv, write_properties_csv
from src.location_extractor import extract_location_details, identify_location_info
from src.price_extractor import extract_property_price, format_extracted_price, identify_price_info
from src.specification_extractor import extract_bathrooms, extract_bedrooms, extract_property_type


# --- White-Box Branch & Path Test Suite ---
class TestWhiteBoxBranchCoverage(unittest.TestCase):
    """Covers decision branches and internal control paths across all Member 1 modules."""

    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)

    # Branch coverage for _resolve_local_file_path, _normalize_area_text, and _collect_json_candidates.
    def test_data_collection_internal_branches(self) -> None:
        # HTTP(S) URLs -> None; file:// URI & local paths -> Path
        self.assertIsNone(_resolve_local_file_path("https://example.com/feed.csv"))
        win_file_uri = _resolve_local_file_path("file:///C:/data/listings.csv")
        self.assertIsNotNone(win_file_uri)
        self.assertTrue(str(win_file_uri).endswith("listings.csv"))

        # _normalize_area_text branches: None, dict, suffixed text, plain string
        self.assertEqual(_normalize_area_text(None), "")
        self.assertEqual(_normalize_area_text({"value": "85.5"}), "85.5")
        self.assertEqual(_normalize_area_text("72.0 sqm"), "72.0")

        # _collect_json_candidates branches: depth limit, @graph, Next.js props, fallback scalar
        self.assertEqual(_collect_json_candidates([], depth=7), [])
        self.assertEqual(_collect_json_candidates("scalar"), [])
        nested = {"props": {"pageProps": {"listings": [{"id": "N1", "price": "100000"}]}}}
        self.assertEqual(len(_collect_json_candidates(nested)), 1)

        # _normalize_single_record: non-dict & blank dict return None
        self.assertIsNone(_normalize_single_record("not-a-dict"))  # type: ignore[arg-type]
        self.assertIsNone(_normalize_single_record({"notes": "only irrelevant fields"}))

        # _collect_from_single_source local file missing branch -> DataSourceError
        missing_api = DataSource(name="Local Missing", source_type=SourceType.API, location=str(self.tmp / "absent.json"))
        with self.assertRaises(DataSourceError):
            _collect_from_single_source(missing_api)

        # Deduplication signature fallback branch when both ID and URL are missing/ignored
        dup_batch = [
            {"property_type": "studio", "location": "York", "price": "140", "bedrooms": "1", "bathrooms": "1", "listing_url": "https://feed.root"},
            {"property_type": "studio", "location": "York", "price": "140", "bedrooms": "1", "bathrooms": "1", "listing_url": "https://feed.root"},
        ]
        uniq, skipped = deduplicate_property_records(dup_batch, ignored_urls={"https://feed.root"})
        self.assertEqual((len(uniq), skipped), (1, 1))

    # Branch coverage for file_storage (7 vs 9 header append, atomic write) & csv_importer column check.
    def test_file_storage_and_csv_column_branches(self) -> None:
        csv_path = self.tmp / "store.csv"
        # Branch 1: new file with 7-col row -> writes 7 columns
        append_properties_csv(
            [{"property_id": "A1", "property_type": "studio", "location": "Leeds", "price": "150", "bedrooms": "1", "bathrooms": "1", "listing_url": "https://e.com/1"}],
            csv_path,
        )
        # Branch 2: write_properties_csv expands header cleanly when extra columns appear
        write_properties_csv(
            [{"property_id": "A1", "property_type": "studio", "location": "Leeds", "price": "150", "bedrooms": "1", "bathrooms": "1", "listing_url": "https://e.com/1", "area_sqm": "22.0", "floor_area": "22.0"}],
            csv_path,
        )
        # Branch 3: appending to existing 9-col CSV preserves all 9 columns
        append_properties_csv(
            [{"property_id": "A2", "property_type": "house", "location": "York", "price": "300000", "bedrooms": "3", "bathrooms": "2", "listing_url": "https://e.com/2"}],
            csv_path,
        )
        loaded = load_properties_csv(csv_path)
        self.assertEqual(loaded[0]["area_sqm"], "22.0")
        self.assertEqual(loaded[1]["floor_area"], "")

        with self.assertRaises(InvalidCsvFileError):
            check_required_columns(None)

    # Branch coverage for Sprint 02 extractors (prices, locations, specs).
    def test_sprint02_extractor_branches(self) -> None:
        # Price: non-dict, multi-price range rejection, rounding format
        self.assertEqual(identify_price_info("bad"), (None, None))  # type: ignore[arg-type]
        self.assertIsNone(extract_property_price("£100k - £200k"))
        self.assertEqual(format_extracted_price(120000.0), "120000")
        self.assertEqual(format_extracted_price(125.5), "125.5")

        # Location: split keys, postcode prefix inference, non-string
        self.assertEqual(identify_location_info({"city": "Leeds", "postcode": "LS1 2AB"})[0], "city+postcode")
        inferred = extract_location_details("OX1 2JD")
        self.assertIsNotNone(inferred)
        assert inferred is not None
        self.assertEqual(inferred.city, "Oxford")

        # Specs: studio word, number word, invalid property type
        self.assertEqual(extract_bedrooms("Studio apartment"), 0)
        self.assertEqual(extract_bedrooms("three bedroom house"), 3)
        self.assertEqual(extract_bathrooms("1.5 baths"), 1.5)
        self.assertEqual(extract_property_type("Town House"), "townhouse")

    # Branch coverage for Sprint 03 scheduler, error handler, and history.
    def test_sprint03_branches(self) -> None:
        # Monthly day clamping in February (day 31 -> Feb 28 in non-leap 2027)
        monthly = CollectionSchedule(
            name="Month End",
            frequency=ScheduleFrequency.MONTHLY,
            run_time="10:00",
            day_of_month=31,
            start_date="2027-02-01",
        )
        self.assertEqual(
            compute_next_run_at(monthly, after=datetime(2027, 2, 1, 9, 0, 0)),
            datetime(2027, 2, 28, 10, 0, 0),
        )

        # All 7 error classification branches
        self.assertEqual(classify_collection_error(InvalidCsvFileError("bad csv")), "invalid_csv")
        self.assertEqual(classify_collection_error(TimeoutError("timed out")), "timeout_error")
        self.assertEqual(classify_collection_error(FileNotFoundError("no such file")), "file_not_found")
        self.assertEqual(classify_collection_error("JSONDecodeError"), "parse_error")
        self.assertEqual(classify_collection_error("HTTP 500"), "network_error")
        self.assertEqual(classify_collection_error("validation error"), "validation_error")
        self.assertEqual(classify_collection_error("other"), "unexpected_error")

        # Error retry limit branch -> permanently_failed
        err_mgr = CollectionErrorManager(JsonCollectionErrorRepository(self.tmp / "errs.json"))
        from src.data_collection import CollectionResult, SourceCollectionStatus
        col_res = CollectionResult(1, 1, 0, 1, 0, 0, 0, 0, str(self.tmp / "p.csv"), "2026-12-27T10:00:00+00:00", [SourceCollectionStatus("S1", "Broken", "api", "error", error_message="HTTP 503")])
        recs = err_mgr.record_collection_result(col_res, max_retries=1)
        with self.assertRaises(CollectionRetryError):
            err_mgr.retry_failed_task(recs[0].failure_id)

        # History summary on empty repository branch
        hist_mgr = CollectionHistoryManager(JsonCollectionHistoryRepository(self.tmp / "h.json"))
        self.assertEqual(hist_mgr.get_summary_stats()["total_activities"], 0)


if __name__ == "__main__":
    unittest.main()