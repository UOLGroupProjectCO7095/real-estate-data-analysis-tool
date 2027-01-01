# ==============================================================================
# File: 259053956_sasidaran66/test/user_stories/test_s3_us2_collection_error_handler.py
# Purpose: Acceptance tests for Sprint 03 User Story 2
#          (Collection Error Handling: detect, clear errors, log failures, retry).
# ==============================================================================

"""Sprint 03 User Story 2 Tests (Student User ID: 259053956_sasidaran66)."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.collection_error_handler import (
    CollectionErrorManager,
    JsonCollectionErrorRepository,
    classify_collection_error,
    format_clear_error_message,
    format_collection_errors_report,
    run_collection_with_error_handling,
)
from src.data_sources import DataSource, DataSourceManager
from src.exceptions import CollectionRetryError
from src.file_storage import JsonSourceRepository


# --- Test Suite ---
class TestS3US2CollectionErrorHandling(unittest.TestCase):
    """Acceptance criteria tests for Collection Error Handling."""

    # Initialize isolated source and error repositories.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)
        self.manager = DataSourceManager(
            JsonSourceRepository(self.tmp / "data_sources.json")
        )
        self.error_mgr = CollectionErrorManager(
            JsonCollectionErrorRepository(self.tmp / "collection_errors.json")
        )

    # AC1: Detect failures during collection and categorize root causes accurately.
    def test_detect_and_classify_collection_errors(self) -> None:
        self.assertEqual(classify_collection_error(TimeoutError("timed out")), "timeout_error")
        self.assertEqual(classify_collection_error(FileNotFoundError("no such file")), "file_not_found")
        self.assertEqual(classify_collection_error("HTTP 503 connection refused"), "network_error")
        self.assertEqual(classify_collection_error("missing required column: price"), "invalid_csv")

    # AC2: Display clear, actionable error messages explaining cause and remediation.
    def test_format_clear_actionable_error_messages(self) -> None:
        msg = format_clear_error_message("Broken API", "network_error", "HTTP 502")
        self.assertIn("Broken API", msg)
        self.assertIn("HTTP 502", msg)
        self.assertIn("retry", msg.lower())

    # AC3: Persist detailed failure records during managed collection runs.
    def test_record_failure_details_persistently(self) -> None:
        self.manager.add_source(
            name="Missing Local CSV",
            source_type="csv_feed",
            location=str(self.tmp / "nonexistent.csv"),
            reliability_score=0.9,
        )
        managed = run_collection_with_error_handling(
            manager=self.manager,
            error_manager=self.error_mgr,
            target_csv_path=self.tmp / "properties.csv",
        )
        self.assertEqual(len(managed.detected_errors), 1)
        stored = self.error_mgr.list_failures(status="pending_retry")
        self.assertEqual(len(stored), 1)
        self.assertEqual(stored[0].source_name, "Missing Local CSV")
        report = format_collection_errors_report(stored)
        self.assertIn("COLLECTION ERROR & FAILURE LOG", report)

    # AC4: Allow failed collection tasks to be retried and transition to resolved/permanently_failed.
    def test_retry_failed_task_and_enforce_limit(self) -> None:
        missing_csv = self.tmp / "delayed_feed.csv"
        self.manager.add_source(
            name="Delayed CSV",
            source_type="csv_feed",
            location=str(missing_csv),
            reliability_score=0.9,
        )
        managed = run_collection_with_error_handling(
            manager=self.manager,
            error_manager=self.error_mgr,
            target_csv_path=self.tmp / "properties.csv",
            max_retries=2,
        )
        failure_id = managed.detected_errors[0].failure_id

        # Supply the missing file before retrying so recovery succeeds.
        missing_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "RETRY1,studio,Leeds LS1,145,1,1,https://example.com/retry1\n",
            encoding="utf-8",
        )

        def _read_fixed(src: DataSource) -> str:
            return Path(src.location).read_text(encoding="utf-8")

        outcome = self.error_mgr.retry_failed_task(
            failure_id,
            manager=self.manager,
            target_csv_path=self.tmp / "properties.csv",
            fetch_fn=_read_fixed,
        )
        self.assertTrue(outcome.succeeded)
        self.assertEqual(outcome.status, "resolved")

        with self.assertRaises(CollectionRetryError):
            self.error_mgr.retry_failed_task(failure_id, manager=self.manager)


if __name__ == "__main__":
    unittest.main()