# ==============================================================================
# File: 259053956_sasidaran66/test/user_stories/test_s3_us3_collection_history.py
# Purpose: Acceptance tests for Sprint 03 User Story 3
#          (Collection History Tracking: record activities, date/time, counts, view).
# ==============================================================================

"""Sprint 03 User Story 3 Tests (Student User ID: 259053956_sasidaran66)."""

# --- Imports ---
from datetime import datetime
from pathlib import Path
import tempfile
import unittest

from src.collection_history import (
    CollectionHistoryManager,
    JsonCollectionHistoryRepository,
    format_collection_history_details,
    format_collection_history_report,
)
from src.csv_importer import CsvImportResult
from src.data_collection import CollectionResult, SourceCollectionStatus
from src.exceptions import CollectionHistoryError


# --- Test Suite ---
class TestS3US3CollectionHistoryTracking(unittest.TestCase):
    """Acceptance criteria tests for Collection History Tracking."""

    # Initialize isolated history repository per test.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)
        self.history_mgr = CollectionHistoryManager(
            JsonCollectionHistoryRepository(self.tmp / "collection_history.json")
        )

    # AC1: Record each collection activity (automated collection, CSV import, etc.).
    def test_record_multiple_collection_activities(self) -> None:
        col_res = CollectionResult(
            sources_evaluated=1,
            sources_processed=1,
            sources_succeeded=1,
            sources_failed=0,
            total_extracted=5,
            duplicates_skipped=2,
            new_records_collected=3,
            records_persisted=3,
            target_csv_path=str(self.tmp / "properties.csv"),
            collected_at="2026-12-27T10:15:00+00:00",
            source_statuses=[
                SourceCollectionStatus("S1", "Primary API", "api", "success", 5, 3, 2)
            ],
        )
        e1 = self.history_mgr.record_collection_result(col_res)
        e2 = self.history_mgr.record_csv_import(
            CsvImportResult("upload.csv", str(self.tmp / "properties.csv"), 4, 4, [])
        )
        self.assertEqual(e1.activity_type, "automated_collection")
        self.assertEqual(e2.activity_type, "csv_import")
        self.assertEqual(len(self.history_mgr.list_history()), 2)

    # AC2: Store normalized collection date and time fields accurately.
    def test_store_collection_date_and_time(self) -> None:
        entry = self.history_mgr.record_activity(
            activity_type="scheduled_collection",
            properties_collected=6,
            collected_at=datetime(2026, 12, 27, 14, 30, 45),
        )
        self.assertEqual(entry.collection_date, "2026-12-27")
        self.assertEqual(entry.collection_time, "14:30:45")

    # AC3: Record successful collected counts and compute aggregate summary stats.
    def test_record_counts_and_summary_statistics(self) -> None:
        self.history_mgr.record_activity(
            activity_type="automated_collection",
            properties_collected=5,
            duplicates_skipped=1,
            records_persisted=5,
            status="success",
            collected_at="2026-12-27T09:00:00",
        )
        self.history_mgr.record_activity(
            activity_type="error_retry",
            properties_collected=2,
            records_persisted=2,
            status="success",
            collected_at="2026-12-27T11:00:00",
        )
        stats = self.history_mgr.get_summary_stats()
        self.assertEqual(stats["total_activities"], 2)
        self.assertEqual(stats["total_properties_collected"], 7)

    # AC4: Allow users to view, filter, inspect by ID, and clear previous history records.
    def test_view_filter_details_and_clear_history(self) -> None:
        entry = self.history_mgr.record_activity(
            activity_type="automated_collection",
            properties_collected=4,
            source_names=["City Feed"],
            collected_at="2026-12-27T12:00:00",
        )
        filtered = self.history_mgr.list_history(activity_type="automated_collection")
        self.assertEqual(len(filtered), 1)

        report = format_collection_history_report(filtered, summary=self.history_mgr.get_summary_stats())
        self.assertIn("PROPERTY COLLECTION HISTORY REPORT", report)
        details = format_collection_history_details(self.history_mgr.get_history_entry(entry.history_id))
        self.assertIn("City Feed", details)

        self.assertEqual(self.history_mgr.clear_history(), 1)
        with self.assertRaises(CollectionHistoryError):
            self.history_mgr.get_history_entry(entry.history_id)


if __name__ == "__main__":
    unittest.main()