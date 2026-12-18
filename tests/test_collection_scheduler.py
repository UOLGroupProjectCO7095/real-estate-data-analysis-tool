# ==============================================================================
# File: tests/test_collection_scheduler.py
# Purpose: Unit tests for Sprint 03 User Story 1 (Collection Scheduling),
#          verifying AC1 (set schedule), AC2 (select dates & times),
#          AC3 (start collection on schedule), and AC4 (display next scheduled time).
# ==============================================================================

"""Unit tests for src.collection_scheduler."""

# --- Imports ---
from datetime import datetime
from pathlib import Path
import tempfile
import unittest

from src.collection_scheduler import (
    CollectionSchedule,
    CollectionScheduler,
    JsonScheduleRepository,
    ScheduleFrequency,
    compute_next_run_at,
    format_next_schedule_summary,
    format_scheduler_cycle_report,
    format_schedules_table,
    parse_schedule_date,
    parse_schedule_dates,
    parse_schedule_time,
    parse_weekdays,
)
from src.data_sources import DataSourceManager
from src.exceptions import ScheduleError
from src.file_storage import JsonSourceRepository, load_properties_csv


# --- Collection Scheduling Test Suite ---
class TestCollectionScheduler(unittest.TestCase):
    # Provision isolated schedule and data source repositories per test.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)
        self.sched_path = self.tmp / "collection_schedules.json"
        self.sources_path = self.tmp / "data_sources.json"
        self.csv_path = self.tmp / "properties.csv"
        self.scheduler = CollectionScheduler(JsonScheduleRepository(self.sched_path))
        self.source_manager = DataSourceManager(JsonSourceRepository(self.sources_path))

    # Acceptance Criterion 2: Validate and normalize user-selected collection dates and times.
    def test_date_time_and_weekday_parsing(self) -> None:
        self.assertEqual(parse_schedule_date("2026-12-25"), "2026-12-25")
        self.assertEqual(parse_schedule_date("25/12/2026"), "2026-12-25")
        self.assertEqual(parse_schedule_date("25-12-2026"), "2026-12-25")
        self.assertEqual(
            parse_schedule_dates("2026-12-28, 25/12/2026, 2026-12-25"),
            ["2026-12-25", "2026-12-28"],
        )

        self.assertEqual(parse_schedule_time("08:30"), "08:30")
        self.assertEqual(parse_schedule_time("2:45 PM"), "14:45")
        self.assertEqual(parse_schedule_time("9 am"), "09:00")

        self.assertEqual(parse_weekdays("Fri, Mon, Wed"), [0, 2, 4])

        with self.assertRaises(ScheduleError):
            parse_schedule_date("not-a-date")
        with self.assertRaises(ScheduleError):
            parse_schedule_time("25:99")
        with self.assertRaises(ScheduleError):
            parse_weekdays("funday")

    # Acceptance Criteria 1 & 2: Set, list, update, and remove schedules with selected dates/times.
    def test_set_update_list_and_remove_schedules(self) -> None:
        ref_now = datetime(2026, 12, 18, 8, 0, 0)

        created = self.scheduler.set_schedule(
            name="Morning Feed Sync",
            frequency="daily",
            run_time="09:30",
            start_date="2026-12-18",
            min_reliability=0.8,
            reference_now=ref_now,
        )
        self.assertEqual(created.frequency, ScheduleFrequency.DAILY)
        self.assertEqual(created.next_run_at, "2026-12-18T09:30:00")

        # Duplicate schedule names are rejected.
        with self.assertRaises(ScheduleError):
            self.scheduler.set_schedule(
                name="morning feed sync",
                frequency="daily",
                run_time="10:00",
                reference_now=ref_now,
            )

        # Updating changes recurrence/time and recalculates next_run_at.
        updated = self.scheduler.update_schedule(
            created.schedule_id,
            frequency="weekly",
            days_of_week="mon,wed",
            run_time="14:00",
            reference_now=ref_now,  # 2026-12-18 is Friday -> next Mon is 2026-12-21
        )
        self.assertEqual(updated.frequency, ScheduleFrequency.WEEKLY)
        self.assertEqual(updated.next_run_at, "2026-12-21T14:00:00")

        # Monthly schedule handles 31st day cleanly on shorter months (Feb -> 28th).
        monthly = CollectionSchedule(
            name="Month End Audit",
            frequency="monthly",
            day_of_month=31,
            run_time="23:00",
            start_date="2026-01-31",
        )
        feb_run = compute_next_run_at(monthly, after=datetime(2026, 2, 1, 0, 0, 0))
        self.assertEqual(feb_run, datetime(2026, 2, 28, 23, 0, 0))

        self.assertEqual(len(self.scheduler.list_schedules()), 1)
        removed = self.scheduler.remove_schedule("Morning Feed Sync")
        self.assertEqual(removed.schedule_id, created.schedule_id)
        self.assertEqual(self.scheduler.list_schedules(), [])

    # Acceptance Criterion 3: Execute automated data collection when schedule is due and advance state.
    def test_start_collection_according_to_schedule(self) -> None:
        feed_csv = self.tmp / "feed.csv"
        feed_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "SCHED101,apartment,Oxford OX1,365000,2,1,https://example.com/sched101\n",
            encoding="utf-8",
        )
        self.source_manager.add_source(
            name="Oxford CSV",
            source_type="csv_feed",
            location=str(feed_csv),
            reliability_score=0.95,
        )

        # Configure one daily schedule due at 09:00 and one once-schedule for multiple selected dates.
        t0 = datetime(2026, 12, 19, 8, 0, 0)
        daily_sched = self.scheduler.set_schedule(
            name="Daily Morning",
            frequency="daily",
            run_time="09:00",
            start_date="2026-12-19",
            reference_now=t0,
        )
        once_sched = self.scheduler.set_schedule(
            name="Holiday Run",
            frequency="once",
            run_time="18:00",
            scheduled_dates=["2026-12-19", "2026-12-20"],
            reference_now=t0,
        )

        # Before 09:00 -> nothing is due yet.
        early_cycle = self.scheduler.run_due_collections(
            now=datetime(2026, 12, 19, 8, 30, 0),
            manager=self.source_manager,
            target_csv_path=self.csv_path,
        )
        self.assertEqual(early_cycle.due_count, 0)
        self.assertEqual(early_cycle.executed_count, 0)

        # At 09:05 -> Daily Morning is due and runs automated collection!
        due_cycle = self.scheduler.run_due_collections(
            now=datetime(2026, 12, 19, 9, 5, 0),
            manager=self.source_manager,
            target_csv_path=self.csv_path,
        )
        self.assertEqual(due_cycle.due_count, 1)
        self.assertEqual(due_cycle.executed_count, 1)
        self.assertEqual(due_cycle.runs[0].schedule_name, "Daily Morning")
        self.assertEqual(due_cycle.runs[0].next_scheduled_at, "2026-12-20T09:00:00")

        stored = load_properties_csv(self.csv_path)
        self.assertEqual(len(stored), 1)
        self.assertEqual(stored[0]["property_id"], "SCHED101")

        # Refresh daily schedule and verify next_run_at advanced to next day.
        refreshed_daily = self.scheduler.get_schedule(daily_sched.schedule_id)
        self.assertEqual(refreshed_daily.last_run_at, "2026-12-19T09:05:00")
        self.assertEqual(refreshed_daily.next_run_at, "2026-12-20T09:00:00")

        # After 2026-12-20 18:00 -> Holiday Run executes its last selected date and deactivates.
        final_cycle = self.scheduler.run_due_collections(
            now=datetime(2026, 12, 20, 18, 1, 0),
            manager=self.source_manager,
            target_csv_path=self.csv_path,
        )
        self.assertEqual(final_cycle.due_count, 2)
        self.assertEqual(final_cycle.executed_count, 2)
        refreshed_once = self.scheduler.get_schedule(once_sched.schedule_id)
        self.assertFalse(refreshed_once.is_active)
        self.assertIsNone(refreshed_once.next_run_at)

        report = format_scheduler_cycle_report(due_cycle)
        self.assertIn("SCHEDULED COLLECTION EXECUTION REPORT", report)
        self.assertIn("Daily Morning", report)

    # Acceptance Criterion 4: Display next scheduled collection time and table summary.
    def test_display_next_scheduled_collection_time(self) -> None:
        ref = datetime(2026, 12, 19, 8, 0, 0)
        self.assertIn(
            "Next Scheduled Run : None",
            format_next_schedule_summary(self.scheduler, now=ref),
        )

        self.scheduler.set_schedule(
            name="Evening Scrape",
            frequency="daily",
            run_time="20:00",
            start_date="2026-12-19",
            reference_now=ref,
        )
        self.scheduler.set_schedule(
            name="Midday Check",
            frequency="daily",
            run_time="12:30",
            start_date="2026-12-19",
            reference_now=ref,
        )

        soonest = self.scheduler.get_next_scheduled_run(after=ref)
        assert soonest is not None
        self.assertEqual(soonest["name"], "Midday Check")
        self.assertEqual(soonest["next_run_at"], "2026-12-19T12:30:00")

        summary = format_next_schedule_summary(self.scheduler, now=ref)
        self.assertIn("2026-12-19T12:30:00", summary)
        self.assertIn("Midday Check", summary)
        self.assertIn("Evening Scrape", summary)

        table = format_schedules_table(self.scheduler.list_schedules(), now=ref)
        self.assertIn("Midday Check", table)
        self.assertIn("2026-12-19T20:00:00", table)

    # Reject past one-time schedules and missing schedule identifiers.
    def test_error_conditions(self) -> None:
        ref = datetime(2026, 12, 20, 12, 0, 0)
        with self.assertRaises(ScheduleError):
            self.scheduler.set_schedule(
                name="Past Run",
                frequency="once",
                run_time="09:00",
                scheduled_dates="2026-12-20",
                reference_now=ref,
            )

        with self.assertRaises(ScheduleError):
            self.scheduler.get_schedule("DOES_NOT_EXIST")


if __name__ == "__main__":
    unittest.main()
