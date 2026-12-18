# ==============================================================================
# File: tests/test_collection_error_handler.py
# Purpose: Unit tests for Sprint 03 User Story 2 (Collection Error Handling),
#          verifying AC1 (detect collection errors), AC2 (clear error messages),
#          AC3 (record failure details persistently), and AC4 (retry failed tasks).
# ==============================================================================

"""Unit tests for src.collection_error_handler."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest
from urllib.error import URLError

from src.collection_error_handler import (
    CollectionErrorManager,
    CollectionFailureRecord,
    JsonCollectionErrorRepository,
    classify_collection_error,
    format_clear_error_message,
    format_collection_errors_report,
    format_managed_collection_report,
    format_retry_report,
    run_collection_with_error_handling,
)
from src.data_sources import DataSourceManager
from src.exceptions import CollectionRetryError, InvalidCsvFileError
from src.file_storage import JsonSourceRepository, load_properties_csv


# --- Collection Error Handling Test Suite ---
class TestCollectionErrorHandler(unittest.TestCase):
    # Provision isolated error log, source registry, and target CSV storage per test.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)
        self.errors_path = self.tmp / "collection_errors.json"
        self.sources_path = self.tmp / "data_sources.json"
        self.csv_path = self.tmp / "properties.csv"
        self.error_manager = CollectionErrorManager(
            JsonCollectionErrorRepository(self.errors_path)
        )
        self.source_manager = DataSourceManager(JsonSourceRepository(self.sources_path))

    # Acceptance Criteria 1 & 2: Detect/classify error causes and produce clear error messages.
    def test_classify_errors_and_format_clear_messages(self) -> None:
        self.assertEqual(
            classify_collection_error(InvalidCsvFileError("CSV missing required column(s): price")),
            "invalid_csv",
        )
        self.assertEqual(classify_collection_error(TimeoutError("request timed out")), "timeout_error")
        self.assertEqual(classify_collection_error(FileNotFoundError("no such file")), "file_not_found")
        self.assertEqual(classify_collection_error(URLError("urlopen error 503")), "network_error")
        self.assertEqual(classify_collection_error(ValueError("JSON decode error")), "parse_error")

        msg = format_clear_error_message("Rightmove API", "network_error", "HTTP 503")
        self.assertIn("Rightmove API", msg)
        self.assertIn("network or HTTP connection issue", msg)
        self.assertIn("HTTP 503", msg)

    # Acceptance Criteria 1-3: Detect errors during collection and record detailed failure logs.
    def test_detect_and_record_collection_failures(self) -> None:
        good_csv = self.tmp / "good.csv"
        good_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "ERR_OK_1,apartment,London E1,420000,2,1,https://example.com/ok1\n",
            encoding="utf-8",
        )
        bad_csv = self.tmp / "bad.csv"
        bad_csv.write_text("property_id,location\nBAD_1,Leeds\n", encoding="utf-8")

        self.source_manager.add_source(
            name="Working Feed",
            source_type="csv_feed",
            location=str(good_csv),
            reliability_score=0.95,
        )
        broken_src = self.source_manager.add_source(
            name="Broken Feed",
            source_type="csv_feed",
            location=str(bad_csv),
            reliability_score=0.90,
        )
        remote_src = self.source_manager.add_source(
            name="Timeout API",
            source_type="api",
            location="https://api.example.com/listings",
            reliability_score=0.90,
        )

        def fake_fetch(src):
            if src.source_id == remote_src.source_id:
                raise TimeoutError("Read timed out after 10s")
            return good_csv.read_text(encoding="utf-8")

        # Force bad_csv through read_properties_from_csv failure by not intercepting csv_feed if fetch_fn is selective:
        # Note run_automated_collection calls fetch_fn for all sources when supplied; raise InvalidCsvFileError for Broken Feed too.
        def selective_fetch(src):
            if src.source_id == broken_src.source_id:
                raise InvalidCsvFileError("CSV file is missing required column(s): price")
            if src.source_id == remote_src.source_id:
                raise TimeoutError("Read timed out after 10s")
            return good_csv.read_text(encoding="utf-8")

        managed = run_collection_with_error_handling(
            manager=self.source_manager,
            error_manager=self.error_manager,
            target_csv_path=self.csv_path,
            fetch_fn=selective_fetch,
        )
        self.assertEqual(managed.collection_result.sources_succeeded, 1)
        self.assertEqual(managed.collection_result.sources_failed, 2)
        self.assertEqual(len(managed.detected_errors), 2)

        stored_failures = self.error_manager.list_failures()
        self.assertEqual(len(stored_failures), 2)
        self.assertEqual(stored_failures[0].source_name, "Broken Feed")
        self.assertEqual(stored_failures[0].error_category, "invalid_csv")
        self.assertEqual(stored_failures[0].status, "pending_retry")
        self.assertEqual(stored_failures[1].source_name, "Timeout API")
        self.assertEqual(stored_failures[1].error_category, "timeout_error")

        report = format_managed_collection_report(managed)
        self.assertIn("AUTOMATED PROPERTY COLLECTION REPORT", report)
        self.assertIn("COLLECTION ERROR & FAILURE LOG", report)
        self.assertIn("Broken Feed", report)
        self.assertIn("Timeout API", report)

    # Acceptance Criterion 4: Retry failed tasks (single and batch), mark resolved or permanently failed.
    def test_retry_failed_tasks_and_batch_retry(self) -> None:
        api_src = self.source_manager.add_source(
            name="Retry API",
            source_type="api",
            location="https://api.example.com/retry",
            reliability_score=0.95,
        )
        dead_src = self.source_manager.add_source(
            name="Dead API",
            source_type="api",
            location="https://api.example.com/dead",
            reliability_score=0.95,
        )

        f_retry = self.error_manager.record_failure(
            source_id=api_src.source_id,
            source_name=api_src.name,
            source_type=api_src.source_type.value,
            source_location=api_src.location,
            error=URLError("Temporary 503"),
            max_retries=3,
        )
        f_dead = self.error_manager.record_failure(
            source_id=dead_src.source_id,
            source_name=dead_src.name,
            source_type=dead_src.source_type.value,
            source_location=dead_src.location,
            error=TimeoutError("Timed out"),
            max_retries=2,
        )

        # Retry batch: Retry API recovers valid property record; Dead API fails 2nd attempt -> permanently_failed.
        def retry_fetch(src):
            if src.source_id == dead_src.source_id:
                raise TimeoutError("Still timing out")
            return [
                {
                    "id": "RETRY_PROP_1",
                    "type": "house",
                    "location": "Oxford OX1",
                    "price": "395000",
                    "beds": 3,
                    "baths": 2,
                    "url": "https://api.example.com/retry/1",
                }
            ]

        batch = self.error_manager.retry_all_pending(
            manager=self.source_manager,
            target_csv_path=self.csv_path,
            fetch_fn=retry_fetch,
        )
        self.assertEqual(batch.total_pending, 2)
        self.assertEqual(batch.attempted_count, 2)
        self.assertEqual(batch.resolved_count, 1)
        self.assertEqual(batch.failed_count, 1)

        resolved_entry = self.error_manager.get_failure(f_retry.failure_id)
        self.assertEqual(resolved_entry.status, "resolved")
        self.assertEqual(resolved_entry.attempt_count, 2)

        perm_entry = self.error_manager.get_failure(f_dead.failure_id)
        self.assertEqual(perm_entry.status, "permanently_failed")
        self.assertEqual(perm_entry.attempt_count, 2)

        stored_rows = load_properties_csv(self.csv_path)
        self.assertEqual(len(stored_rows), 1)
        self.assertEqual(stored_rows[0]["property_id"], "RETRY_PROP_1")

        retry_report = format_retry_report(batch)
        self.assertIn("COLLECTION RETRY EXECUTION REPORT", retry_report)
        self.assertIn("Retry API", retry_report)
        self.assertIn("Dead API", retry_report)

        # Clearing resolved leaves only permanently_failed entry.
        cleared = self.error_manager.clear_resolved()
        self.assertEqual(cleared, 1)
        remaining = self.error_manager.list_failures()
        self.assertEqual([f.failure_id for f in remaining], [f_dead.failure_id])

        # Retrying an already resolved or maxed-out task raises CollectionRetryError.
        with self.assertRaises(CollectionRetryError):
            self.error_manager.retry_failed_task(f_dead.failure_id, manager=self.source_manager)

    # Verify error log formatting and validation errors on invalid inputs.
    def test_error_report_and_validation_edges(self) -> None:
        self.assertIn(
            "No collection errors recorded.",
            format_collection_errors_report([]),
        )
        with self.assertRaises(CollectionRetryError):
            CollectionFailureRecord(
                source_id="S1",
                source_name="",
                source_type="api",
                source_location="https://example.com",
                error_category="network_error",
                raw_error="boom",
                clear_message="boom",
            )
        with self.assertRaises(CollectionRetryError):
            self.error_manager.list_failures(status="invalid_status")
        with self.assertRaises(CollectionRetryError):
            self.error_manager.get_failure("MISSING_FAIL_ID")


if __name__ == "__main__":
    unittest.main()
