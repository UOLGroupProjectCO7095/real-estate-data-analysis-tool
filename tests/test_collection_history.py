# ==============================================================================
# File: tests/test_collection_history.py
# Purpose: Unit tests for Sprint 03 User Story 3 (Collection History Tracking),
#          verifying AC1 (record each collection activity), AC2 (store collection
#          dates & times), AC3 (record successful property counts), and
#          AC4 (allow users to view previous collection records).
# ==============================================================================

"""Unit tests for src.collection_history."""

# --- Imports ---
from datetime import datetime
from pathlib import Path
import tempfile
import unittest

from src.collection_error_handler import RetryOutcome
from src.collection_history import (
    CollectionHistoryEntry,
    CollectionHistoryManager,
    JsonCollectionHistoryRepository,
    format_collection_history_details,
    format_collection_history_report,
    format_collection_history_table,
)
from src.csv_importer import CsvImportResult
from src.data_collection import CollectionResult, SourceCollectionStatus
from src.exceptions import CollectionHistoryError


# --- Collection History Tracking Test Suite ---
class TestCollectionHistory(unittest.TestCase):
    # Provision an isolated JSON history file per test.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)
        self.history_path = self.tmp / "collection_history.json"
        self.manager = CollectionHistoryManager(
            JsonCollectionHistoryRepository(self.history_path)
        )

    # Acceptance Criteria 1-3: Record activities with explicit dates, times, and property counts.
    def test_record_activity_collection_result_import_and_retry(self) -> None:
        # 1. Automated collection result
        col_res = CollectionResult(
            sources_evaluated=2,
            sources_processed=2,
            sources_succeeded=2,
            sources_failed=0,
            total_extracted=5,
            duplicates_skipped=2,
            new_records_collected=3,
            records_persisted=3,
            target_csv_path=str(self.tmp / "properties.csv"),
            collected_at="2026-12-18T10:15:30+00:00",
            source_statuses=[
                SourceCollectionStatus(
                    source_id="SRC1",
                    source_name="City MLS API",
                    source_type="api",
                    status="success",
                    extracted_count=5,
                    new_count=3,
                    duplicates_skipped=2,
                )
            ],
        )
        entry_auto = self.manager.record_collection_result(col_res)
        self.assertEqual(entry_auto.activity_type, "automated_collection")
        self.assertEqual(entry_auto.collection_date, "2026-12-18")
        self.assertEqual(entry_auto.collection_time, "10:15:30")
        self.assertEqual(entry_auto.properties_collected, 3)
        self.assertEqual(entry_auto.records_persisted, 3)
        self.assertEqual(entry_auto.duplicates_skipped, 2)
        self.assertEqual(entry_auto.status, "success")
        self.assertEqual(entry_auto.source_names, ["City MLS API"])

        # 2. CSV import result
        csv_res = CsvImportResult(
            source_path=str(self.tmp / "upload.csv"),
            target_path=str(self.tmp / "properties.csv"),
            records_read=4,
            records_imported=4,
            records=[],
        )
        entry_csv = self.manager.record_csv_import(
            csv_res,
            collected_at=datetime(2026, 12, 19, 14, 5, 0),
        )
        self.assertEqual(entry_csv.activity_type, "csv_import")
        self.assertEqual(entry_csv.collection_date, "2026-12-19")
        self.assertEqual(entry_csv.collection_time, "14:05:00")
        self.assertEqual(entry_csv.properties_collected, 4)

        # 3. Retry outcome
        retry_res = RetryOutcome(
            failure_id="FAIL01",
            source_id="SRC2",
            source_name="Backup Scraper",
            attempt_number=2,
            succeeded=True,
            extracted_count=2,
            new_records_collected=2,
            duplicates_skipped=0,
            records_persisted=2,
            target_csv_path=str(self.tmp / "properties.csv"),
            status="resolved",
            message="Recovered 2 listings",
        )
        entry_retry = self.manager.record_retry_outcome(
            retry_res,
            collected_at="2026-12-20T08:45:12",
        )
        self.assertEqual(entry_retry.activity_type, "error_retry")
        self.assertEqual(entry_retry.collection_date, "2026-12-20")
        self.assertEqual(entry_retry.collection_time, "08:45:12")
        self.assertEqual(entry_retry.properties_collected, 2)

        # Re-open from JSON on disk to verify persistence.
        reloaded = CollectionHistoryManager(
            JsonCollectionHistoryRepository(self.history_path)
        )
        self.assertEqual(len(reloaded.list_history()), 3)

    # Acceptance Criterion 4: View, filter, inspect details, summarize, and clear previous records.
    def test_view_filter_details_and_summary_report(self) -> None:
        self.assertIn(
            "No collection history records found.",
            format_collection_history_table([]),
        )

        e1 = self.manager.record_activity(
            activity_type="automated_collection",
            properties_collected=5,
            duplicates_skipped=1,
            records_persisted=5,
            source_names=["API One"],
            status="success",
            collected_at="2026-12-10T09:00:00",
        )
        self.manager.record_activity(
            activity_type="scheduled_collection",
            properties_collected=2,
            duplicates_skipped=0,
            records_persisted=2,
            sources_succeeded=1,
            sources_failed=1,
            source_names=["Scheduled Feed"],
            status="partial",
            notes="Schedule: Morning Run",
            collected_at="2026-12-15T08:30:00",
        )
        e3 = self.manager.record_activity(
            activity_type="csv_import",
            properties_collected=7,
            records_persisted=7,
            source_names=["upload.csv"],
            status="success",
            collected_at="2026-12-18T16:45:00",
        )

        # Newest-first listing and limit
        recent = self.manager.list_history(limit=2)
        self.assertEqual([e.history_id for e in recent], [e3.history_id, recent[1].history_id])
        self.assertEqual(len(recent), 2)

        # Filter by activity_type, status, and date range
        scheduled = self.manager.list_history(activity_type="scheduled_collection")
        self.assertEqual(len(scheduled), 1)
        self.assertEqual(scheduled[0].status, "partial")

        date_filtered = self.manager.list_history(
            date_from="2026-12-14",
            date_to="2026-12-18",
        )
        self.assertEqual(len(date_filtered), 2)

        # Details view & summary report formatting
        fetched = self.manager.get_history_entry(e1.history_id)
        details = format_collection_history_details(fetched)
        self.assertIn("2026-12-10", details)
        self.assertIn("09:00:00", details)
        self.assertIn("API One", details)

        summary = self.manager.get_summary_stats()
        self.assertEqual(summary["total_activities"], 3)
        self.assertEqual(summary["total_properties_collected"], 14)
        self.assertEqual(summary["total_persisted"], 14)
        self.assertEqual(summary["total_duplicates_skipped"], 1)

        report = format_collection_history_report(
            self.manager.list_history(),
            summary=summary,
        )
        self.assertIn("PROPERTY COLLECTION HISTORY REPORT", report)
        self.assertIn("Total Collected      : 14", report)
        self.assertIn("Scheduled Feed", report)

        cleared = self.manager.clear_history()
        self.assertEqual(cleared, 3)
        self.assertEqual(self.manager.list_history(), [])

    # Reject invalid activity types, negative counts, bad timestamps, and missing IDs.
    def test_error_conditions(self) -> None:
        with self.assertRaises(CollectionHistoryError):
            CollectionHistoryEntry(
                activity_type="unknown_type",
                collected_at="2026-12-18T10:00:00",
                collection_date="2026-12-18",
                collection_time="10:00:00",
                properties_collected=1,
            )
        with self.assertRaises(CollectionHistoryError):
            self.manager.record_activity(
                activity_type="automated_collection",
                properties_collected=-1,
            )
        with self.assertRaises(CollectionHistoryError):
            self.manager.record_activity(
                activity_type="automated_collection",
                properties_collected=1,
                collected_at="not-a-timestamp",
            )
        with self.assertRaises(CollectionHistoryError):
            self.manager.get_history_entry("NONEXISTENT_ID")


if __name__ == "__main__":
    unittest.main()
