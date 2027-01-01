# ==============================================================================
# File: 259053956_sasidaran66/test/user_stories/test_s3_us1_collection_scheduling.py
# Purpose: Acceptance tests for Sprint 03 User Story 1
#          (Collection Scheduling: set schedule, select dates/times, run due, next run).
# ==============================================================================

"""Sprint 03 User Story 1 Tests (Student User ID: 259053956_sasidaran66)."""

# --- Imports ---
from datetime import datetime
from pathlib import Path
import tempfile
import unittest

from src.collection_scheduler import (
    CollectionScheduler,
    JsonScheduleRepository,
    ScheduleFrequency,
    format_next_schedule_summary,
    format_scheduler_cycle_report,
    parse_schedule_date,
    parse_schedule_time,
)
from src.data_sources import DataSourceManager
from src.exceptions import ScheduleError
from src.file_storage import JsonSourceRepository


# --- Test Suite ---
class TestS3US1CollectionScheduling(unittest.TestCase):
    """Acceptance criteria tests for Collection Scheduling."""

    # Initialize isolated schedule and data-source repositories per test.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)
        self.scheduler = CollectionScheduler(
            JsonScheduleRepository(self.tmp / "schedules.json")
        )
        self.manager = DataSourceManager(
            JsonSourceRepository(self.tmp / "data_sources.json")
        )

    # AC1: Set and persist recurring or one-time collection schedules.
    def test_set_and_persist_collection_schedule(self) -> None:
        sched = self.scheduler.set_schedule(
            name="Morning Property Sync",
            frequency=ScheduleFrequency.DAILY,
            run_time="08:30",
            start_date="2026-12-28",
            reference_now=datetime(2026, 12, 27, 10, 0, 0),
        )
        self.assertEqual(sched.frequency, ScheduleFrequency.DAILY)
        self.assertEqual(sched.next_run_at, "2026-12-28T08:30:00")

        loaded = self.scheduler.list_schedules()
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0].name, "Morning Property Sync")

    # AC2: Validate and normalize selected dates and times (including 12-hour formats).
    def test_select_and_normalize_dates_and_times(self) -> None:
        self.assertEqual(parse_schedule_date("28/12/2026"), "2026-12-28")
        self.assertEqual(parse_schedule_time("2:45 PM"), "14:45")

        weekly = self.scheduler.set_schedule(
            name="Mon Wed Run",
            frequency="weekly",
            run_time="9:15 AM",
            days_of_week="mon,wed",
            start_date="2026-12-28",
            reference_now=datetime(2026, 12, 27, 9, 0, 0),
        )
        self.assertEqual(weekly.days_of_week, [0, 2])
        self.assertEqual(weekly.run_time, "09:15")

        with self.assertRaises(ScheduleError):
            parse_schedule_time("25:99")

    # AC3: Start data collection automatically when schedule becomes due.
    def test_start_collection_when_schedule_due(self) -> None:
        self.manager.add_source(
            name="Scheduled API",
            source_type="api",
            location="https://api.example.com/scheduled",
            reliability_score=0.95,
            metadata={"records": [{"id": "SCH1", "type": "apartment", "location": "London", "price": "350000", "beds": 2, "baths": 1, "url": "https://example.com/sch1"}]},
        )
        self.scheduler.set_schedule(
            name="Due Job",
            frequency="daily",
            run_time="09:00",
            start_date="2026-12-27",
            reference_now=datetime(2026, 12, 27, 8, 0, 0),
        )

        cycle = self.scheduler.run_due_collections(
            now=datetime(2026, 12, 27, 9, 5, 0),
            manager=self.manager,
            target_csv_path=self.tmp / "properties.csv",
        )
        self.assertEqual(cycle.due_count, 1)
        self.assertEqual(cycle.executed_count, 1)
        self.assertEqual(cycle.runs[0].status, "completed")
        self.assertEqual(cycle.runs[0].next_scheduled_at, "2026-12-28T09:00:00")
        self.assertIn("SCHEDULED COLLECTION EXECUTION REPORT", format_scheduler_cycle_report(cycle))

    # AC4: Display the next scheduled collection time with countdown summary.
    def test_display_next_scheduled_collection_time(self) -> None:
        self.scheduler.set_schedule(
            name="Evening Run",
            frequency="daily",
            run_time="18:00",
            start_date="2026-12-27",
            reference_now=datetime(2026, 12, 27, 10, 0, 0),
        )
        summary = format_next_schedule_summary(
            self.scheduler,
            now=datetime(2026, 12, 27, 12, 0, 0),
        )
        self.assertIn("Evening Run", summary)
        self.assertIn("2026-12-27T18:00:00", summary)


if __name__ == "__main__":
    unittest.main()