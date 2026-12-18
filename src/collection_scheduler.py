# ==============================================================================
# File: src/collection_scheduler.py
# Purpose: Implements Sprint 03 User Story 1 (Collection Scheduling): lets users set
#          collection schedules with specific dates and times, executes automated
#          data collection when due, and displays upcoming scheduled collection times.
# ==============================================================================

"""Collection Scheduling Module (Sprint 03 - User Story 1 - Member 1: Data Collection)."""

# --- Imports ---
from __future__ import annotations

import calendar
from dataclasses import dataclass, field
from datetime import date, datetime, time as dt_time, timedelta
from enum import Enum
import json
import os
from pathlib import Path
import re
import tempfile
from typing import Any, Callable
import uuid

from src.data_collection import (
    CollectionResult,
    format_collection_report,
    run_automated_collection,
)
from src.data_sources import DataSourceManager, SourceType, validate_reliability_score
from src.exceptions import ScheduleError
from src.file_storage import DEFAULT_SCHEDULES_PATH

# --- Schedule Constants & Helpers ---
# Supported weekday abbreviations and full names mapped to Python weekday ints (Monday=0 .. Sunday=6).
WEEKDAY_MAP: dict[str, int] = {
    "0": 0,
    "mon": 0,
    "monday": 0,
    "1": 1,
    "tue": 1,
    "tues": 1,
    "tuesday": 1,
    "2": 2,
    "wed": 2,
    "wednesday": 2,
    "3": 3,
    "thu": 3,
    "thur": 3,
    "thurs": 3,
    "thursday": 3,
    "4": 4,
    "fri": 4,
    "friday": 4,
    "5": 5,
    "sat": 5,
    "saturday": 5,
    "6": 6,
    "sun": 6,
    "sunday": 6,
}
WEEKDAY_NAMES: tuple[str, ...] = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


def _now_naive() -> datetime:
    """Return the current local date-time truncated to seconds (naive for consistent comparison)."""
    return datetime.now().replace(microsecond=0)


def _to_naive_datetime(value: datetime | str | None) -> datetime:
    """Normalize a datetime or ISO-8601 string into a second-precision naive datetime."""
    if value is None:
        return _now_naive()
    if isinstance(value, datetime):
        return value.replace(tzinfo=None, microsecond=0)
    if isinstance(value, str):
        cleaned = value.strip()
        if not cleaned:
            raise ScheduleError("Datetime string cannot be blank.")
        try:
            parsed = datetime.fromisoformat(cleaned.replace("Z", ""))
            return parsed.replace(tzinfo=None, microsecond=0)
        except ValueError as exc:
            raise ScheduleError(f"Invalid ISO datetime '{value}': {exc}") from exc
    raise ScheduleError(f"Expected datetime or ISO string, got {type(value).__name__}.")


# --- Schedule Frequency Enum & Data Models ---
# Supported recurrence cadences for property collection schedules.
class ScheduleFrequency(str, Enum):
    """Recurrence cadence for automated property data collection."""

    ONCE = "once"
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"

    @classmethod
    def from_value(cls, raw: str | ScheduleFrequency) -> ScheduleFrequency:
        """Normalize a user-provided string or enum into a ScheduleFrequency."""
        if isinstance(raw, cls):
            return raw
        if not isinstance(raw, str):
            raise ScheduleError(f"Invalid schedule frequency: {raw!r}.")
        normalized = raw.strip().lower()
        for item in cls:
            if item.value == normalized:
                return item
        valid = ", ".join(item.value for item in cls)
        raise ScheduleError(f"Unsupported schedule frequency '{raw}'. Valid options: {valid}.")

    @classmethod
    def choices_str(cls) -> str:
        """Return a comma-separated string of allowed frequencies."""
        return ", ".join(item.value for item in cls)


# --- Date & Time Parsing (Acceptance Criterion 2) ---
# Acceptance Criterion 2: Validate and normalize user-selected collection dates.
def parse_schedule_date(raw_date: str | date) -> str:
    """
    Parse a collection date (YYYY-MM-DD, DD/MM/YYYY, or DD-MM-YYYY) and return 'YYYY-MM-DD'.
    Raises ScheduleError if the date is empty or invalid.
    """
    if isinstance(raw_date, datetime):
        return raw_date.date().isoformat()
    if isinstance(raw_date, date):
        return raw_date.isoformat()
    if not isinstance(raw_date, str) or not raw_date.strip():
        raise ScheduleError("Collection date cannot be blank.")

    text = raw_date.strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(text, fmt).date().isoformat()
        except ValueError:
            continue
    raise ScheduleError(
        f"Invalid collection date '{raw_date}'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    )


# Acceptance Criterion 2: Validate and normalize user-selected collection times.
def parse_schedule_time(raw_time: str | dt_time) -> str:
    """
    Parse a collection time ('HH:MM', 'HH:MM:SS', or 12-hour 'HH:MM AM/PM')
    and return normalized 24-hour 'HH:MM'.
    """
    if isinstance(raw_time, dt_time):
        return raw_time.strftime("%H:%M")
    if not isinstance(raw_time, str) or not raw_time.strip():
        raise ScheduleError("Collection time cannot be blank.")

    text = re.sub(r"\s+", " ", raw_time.strip().upper())
    for fmt in ("%H:%M", "%H:%M:%S", "%I:%M %p", "%I %p"):
        try:
            return datetime.strptime(text, fmt).strftime("%H:%M")
        except ValueError:
            continue
    raise ScheduleError(
        f"Invalid collection time '{raw_time}'. Use 24-hour HH:MM (e.g. '09:30') or '9:30 AM'."
    )


def parse_weekdays(raw_days: Any) -> list[int]:
    """Normalize weekday names or numbers (0=Mon..6=Sun) into sorted unique ints."""
    if raw_days is None or raw_days == "":
        return []
    if isinstance(raw_days, str):
        tokens = [tok.strip().lower() for tok in raw_days.split(",") if tok.strip()]
    elif isinstance(raw_days, (list, tuple, set)):
        tokens = [str(item).strip().lower() for item in raw_days if str(item).strip()]
    else:
        raise ScheduleError("Weekdays must be a comma-separated string or list of days.")

    parsed: list[int] = []
    for tok in tokens:
        if tok not in WEEKDAY_MAP:
            raise ScheduleError(
                f"Invalid weekday '{tok}'. Use Mon..Sun (e.g. 'mon,wed,fri') or 0..6."
            )
        day_int = WEEKDAY_MAP[tok]
        if day_int not in parsed:
            parsed.append(day_int)
    return sorted(parsed)


def parse_schedule_dates(raw_dates: Any) -> list[str]:
    """Normalize one or more collection dates into a sorted deduplicated list of YYYY-MM-DD."""
    if raw_dates is None or raw_dates == "":
        return []
    if isinstance(raw_dates, (str, date, datetime)):
        if isinstance(raw_dates, str):
            items: list[Any] = [part.strip() for part in raw_dates.split(",") if part.strip()]
        else:
            items = [raw_dates]
    elif isinstance(raw_dates, (list, tuple, set)):
        items = list(raw_dates)
    else:
        raise ScheduleError("Scheduled dates must be a date, string, or sequence of dates.")

    normalized = sorted({parse_schedule_date(item) for item in items})
    return normalized


# --- Schedule Domain Model ---
# Represents one configured collection schedule with dates, time, recurrence, and run state.
@dataclass
class CollectionSchedule:
    """Domain model representing a scheduled property data collection plan."""

    name: str
    frequency: ScheduleFrequency | str = ScheduleFrequency.DAILY
    run_time: str = "09:00"
    scheduled_dates: list[str] = field(default_factory=list)
    days_of_week: list[int] = field(default_factory=list)
    day_of_month: int | None = None
    start_date: str = ""
    min_reliability: float = 0.5
    source_type: str | None = None
    is_active: bool = True
    schedule_id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])
    last_run_at: str | None = None
    next_run_at: str | None = None
    created_at: str = field(default_factory=lambda: _now_naive().isoformat())
    updated_at: str = field(default_factory=lambda: _now_naive().isoformat())

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ScheduleError("Schedule name is required and cannot be blank.")
        self.name = self.name.strip()
        self.frequency = ScheduleFrequency.from_value(self.frequency)
        self.run_time = parse_schedule_time(self.run_time)
        self.scheduled_dates = parse_schedule_dates(self.scheduled_dates)
        self.days_of_week = parse_weekdays(self.days_of_week)

        if self.start_date:
            self.start_date = parse_schedule_date(self.start_date)
        elif self.scheduled_dates:
            self.start_date = self.scheduled_dates[0]
        else:
            self.start_date = _now_naive().date().isoformat()

        if self.day_of_month is not None:
            if isinstance(self.day_of_month, bool) or not isinstance(self.day_of_month, int):
                raise ScheduleError("day_of_month must be an integer between 1 and 31.")
            if not 1 <= self.day_of_month <= 31:
                raise ScheduleError("day_of_month must be between 1 and 31.")

        if self.frequency == ScheduleFrequency.ONCE and not self.scheduled_dates:
            self.scheduled_dates = [self.start_date]

        if self.frequency == ScheduleFrequency.WEEKLY and not self.days_of_week:
            anchor = date.fromisoformat(self.start_date)
            self.days_of_week = [anchor.weekday()]

        if self.frequency == ScheduleFrequency.MONTHLY and self.day_of_month is None:
            anchor = date.fromisoformat(self.start_date)
            self.day_of_month = anchor.day

        self.min_reliability = validate_reliability_score(self.min_reliability)

        if self.source_type is not None and self.source_type != "":
            self.source_type = SourceType.from_value(self.source_type).value
        else:
            self.source_type = None

        if not isinstance(self.is_active, bool):
            raise ScheduleError("is_active must be a boolean.")
        if not isinstance(self.schedule_id, str) or not self.schedule_id.strip():
            raise ScheduleError("schedule_id cannot be blank.")
        self.schedule_id = self.schedule_id.strip()

        if self.next_run_at is None and self.is_active:
            computed = compute_next_run_at(self, after=_now_naive() - timedelta(seconds=1))
            self.next_run_at = computed.isoformat() if computed is not None else None

    def to_dict(self) -> dict[str, Any]:
        """Serialize schedule into a JSON-compatible dictionary."""
        return {
            "schedule_id": self.schedule_id,
            "name": self.name,
            "frequency": self.frequency.value,
            "run_time": self.run_time,
            "scheduled_dates": list(self.scheduled_dates),
            "days_of_week": list(self.days_of_week),
            "day_of_month": self.day_of_month,
            "start_date": self.start_date,
            "min_reliability": self.min_reliability,
            "source_type": self.source_type,
            "is_active": self.is_active,
            "last_run_at": self.last_run_at,
            "next_run_at": self.next_run_at,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> CollectionSchedule:
        """Deserialize a schedule dictionary loaded from JSON storage."""
        if not isinstance(payload, dict):
            raise ScheduleError("Each stored schedule must be a JSON object.")
        required = {"name", "frequency", "run_time"}
        missing = [k for k in sorted(required) if k not in payload]
        if missing:
            raise ScheduleError(
                "Missing required schedule field(s): " + ", ".join(missing)
            )
        return cls(
            schedule_id=str(payload.get("schedule_id") or uuid.uuid4().hex[:8]),
            name=str(payload["name"]),
            frequency=payload["frequency"],
            run_time=payload["run_time"],
            scheduled_dates=payload.get("scheduled_dates") or [],
            days_of_week=payload.get("days_of_week") or [],
            day_of_month=payload.get("day_of_month"),
            start_date=str(payload.get("start_date") or ""),
            min_reliability=payload.get("min_reliability", 0.5),
            source_type=payload.get("source_type"),
            is_active=bool(payload.get("is_active", True)),
            last_run_at=payload.get("last_run_at"),
            next_run_at=payload.get("next_run_at"),
            created_at=str(payload.get("created_at") or _now_naive().isoformat()),
            updated_at=str(payload.get("updated_at") or _now_naive().isoformat()),
        )


# --- Execution Result Models ---
# Records a single scheduled collection execution and resulting next run timestamp.
@dataclass
class ScheduledRunRecord:
    """Outcome of running (or evaluating) one scheduled collection job."""

    schedule_id: str
    schedule_name: str
    executed_at: str
    previous_scheduled_at: str
    next_scheduled_at: str | None
    collection_result: CollectionResult | None
    status: str
    message: str


# Summary report returned after checking/running due scheduled collections.
@dataclass
class SchedulerCycleResult:
    """Summary of one scheduler evaluation cycle across configured schedules."""

    evaluated_at: str
    total_schedules: int
    due_count: int
    executed_count: int
    runs: list[ScheduledRunRecord] = field(default_factory=list)
    upcoming_runs: list[dict[str, Any]] = field(default_factory=list)


# --- Next Scheduled Run Calculation (Acceptance Criteria 2 & 4) ---
def _combine_date_and_time(target_date: date, run_time_str: str) -> datetime:
    """Combine a date and validated 'HH:MM' string into a naive datetime."""
    hour_str, minute_str = run_time_str.split(":", 1)
    return datetime(target_date.year, target_date.month, target_date.day, int(hour_str), int(minute_str), 0)


# Acceptance Criteria 2 & 4: Calculate next scheduled run datetime strictly after reference timestamp.
def compute_next_run_at(
    schedule: CollectionSchedule,
    *,
    after: datetime | str | None = None,
) -> datetime | None:
    """
    Compute the next scheduled collection datetime strictly after `after`.
    Returns None for inactive schedules or 'once' schedules whose selected dates have elapsed.
    """
    if not schedule.is_active:
        return None

    ref = _to_naive_datetime(after)
    start_d = date.fromisoformat(schedule.start_date)

    # One-time / specific-date runs: pick the earliest selected date+time strictly after `ref`.
    if schedule.frequency == ScheduleFrequency.ONCE:
        for date_str in sorted(schedule.scheduled_dates):
            candidate = _combine_date_and_time(date.fromisoformat(date_str), schedule.run_time)
            if candidate > ref:
                return candidate
        return None

    # Daily runs: start on or after start_date and ref.date().
    if schedule.frequency == ScheduleFrequency.DAILY:
        base_date = max(ref.date(), start_d)
        candidate = _combine_date_and_time(base_date, schedule.run_time)
        if candidate <= ref:
            candidate = _combine_date_and_time(base_date + timedelta(days=1), schedule.run_time)
        return candidate

    # Weekly runs: find the earliest matching weekday >= start_date and strictly after `ref`.
    if schedule.frequency == ScheduleFrequency.WEEKLY:
        allowed_days = set(schedule.days_of_week or [start_d.weekday()])
        base_date = max(ref.date(), start_d)
        for offset in range(15):
            day = base_date + timedelta(days=offset)
            if day.weekday() not in allowed_days:
                continue
            candidate = _combine_date_and_time(day, schedule.run_time)
            if candidate > ref:
                return candidate
        return None

    # Monthly runs: advance month-by-month, clamping target day to each month's length.
    if schedule.frequency == ScheduleFrequency.MONTHLY:
        target_day = schedule.day_of_month or start_d.day
        anchor_date = max(ref.date(), start_d)
        year, month = anchor_date.year, anchor_date.month
        for _ in range(24):
            max_day = calendar.monthrange(year, month)[1]
            clamped_day = min(target_day, max_day)
            candidate_date = date(year, month, clamped_day)
            candidate = _combine_date_and_time(candidate_date, schedule.run_time)
            if candidate_date >= start_d and candidate > ref:
                return candidate
            if month == 12:
                year += 1
                month = 1
            else:
                month += 1
        return None

    return None


# --- JSON Repository for Schedules ---
# Persistent repository storing configured collection schedules in Data/collection_schedules.json.
class JsonScheduleRepository:
    """JSON file-backed repository for property collection schedules."""

    # Initialize with optional path; None defers to DEFAULT_SCHEDULES_PATH at call time.
    def __init__(self, file_path: str | Path | None = None) -> None:
        self._explicit_path = Path(file_path) if file_path is not None else None

    @property
    def file_path(self) -> Path:
        """Resolve active JSON storage path (supports test monkeypatching)."""
        if self._explicit_path is not None:
            return self._explicit_path
        return Path(DEFAULT_SCHEDULES_PATH)

    def load_all(self) -> list[CollectionSchedule]:
        """Load all configured schedules from JSON, returning [] if not created yet."""
        path = self.file_path
        if not path.exists():
            return []
        try:
            raw_text = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise ScheduleError(f"Failed to read schedules file '{path}': {exc}") from exc

        if not raw_text.strip():
            return []

        try:
            payload = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            raise ScheduleError(f"Corrupted JSON in schedules file '{path}': {exc}") from exc

        if not isinstance(payload, dict) or not isinstance(payload.get("schedules"), list):
            raise ScheduleError(
                f"Invalid format in schedules file '{path}': expected {{\"schedules\": [...]}}."
            )

        return [CollectionSchedule.from_dict(item) for item in payload["schedules"]]

    def save_all(self, schedules: list[CollectionSchedule]) -> None:
        """Atomically persist all schedules to the JSON file."""
        path = self.file_path
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"schedules": [item.to_dict() for item in schedules]}
        serialized = json.dumps(payload, indent=2, sort_keys=False) + "\n"

        fd, tmp_path = tempfile.mkstemp(
            dir=str(path.parent),
            prefix=".collection_schedules_",
            suffix=".tmp",
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                handle.write(serialized)
            os.replace(tmp_path, path)
        except Exception:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
            raise


# --- Collection Scheduler Service (Acceptance Criteria 1-4) ---
# Manages schedule creation, date/time calculation, due execution, and next-run display.
class CollectionScheduler:
    """Service orchestrating property data collection schedules."""

    def __init__(self, repository: JsonScheduleRepository | None = None) -> None:
        self.repository = repository or JsonScheduleRepository()

    def _find_index(self, schedules: list[CollectionSchedule], identifier: str) -> int:
        if not isinstance(identifier, str) or not identifier.strip():
            raise ScheduleError("Schedule ID or name cannot be blank.")
        key = identifier.strip().lower()
        for idx, sched in enumerate(schedules):
            if sched.schedule_id.lower() == key or sched.name.lower() == key:
                return idx
        raise ScheduleError(f"Collection schedule '{identifier}' was not found.")

    # Acceptance Criteria 1 & 2: Create and save a collection schedule with selected dates/times.
    def set_schedule(
        self,
        name: str,
        frequency: str | ScheduleFrequency = ScheduleFrequency.DAILY,
        run_time: str = "09:00",
        *,
        scheduled_dates: Any = None,
        days_of_week: Any = None,
        day_of_month: int | None = None,
        start_date: str = "",
        min_reliability: float = 0.5,
        source_type: str | None = None,
        is_active: bool = True,
        reference_now: datetime | str | None = None,
    ) -> CollectionSchedule:
        """Create and persist a new property data collection schedule."""
        schedules = self.repository.load_all()
        cleaned_name = name.strip() if isinstance(name, str) else ""
        if any(item.name.lower() == cleaned_name.lower() for item in schedules):
            raise ScheduleError(
                f"A collection schedule named '{cleaned_name}' already exists."
            )

        ref = _to_naive_datetime(reference_now)
        schedule = CollectionSchedule(
            name=name,
            frequency=frequency,
            run_time=run_time,
            scheduled_dates=parse_schedule_dates(scheduled_dates),
            days_of_week=parse_weekdays(days_of_week),
            day_of_month=day_of_month,
            start_date=start_date,
            min_reliability=min_reliability,
            source_type=source_type,
            is_active=is_active,
            created_at=ref.isoformat(),
            updated_at=ref.isoformat(),
        )
        next_dt = compute_next_run_at(schedule, after=ref - timedelta(seconds=1))
        schedule.next_run_at = next_dt.isoformat() if next_dt is not None else None
        if schedule.frequency == ScheduleFrequency.ONCE and schedule.next_run_at is None:
            raise ScheduleError(
                "All selected dates/times for a one-time schedule are already in the past."
            )

        schedules.append(schedule)
        self.repository.save_all(schedules)
        return schedule

    def list_schedules(self, *, active_only: bool = False) -> list[CollectionSchedule]:
        """Return configured schedules, optionally filtering to active ones."""
        schedules = self.repository.load_all()
        if active_only:
            schedules = [s for s in schedules if s.is_active]
        return schedules

    def get_schedule(self, identifier: str) -> CollectionSchedule:
        """Retrieve a schedule by ID or name."""
        schedules = self.repository.load_all()
        idx = self._find_index(schedules, identifier)
        return schedules[idx]

    def update_schedule(
        self,
        identifier: str,
        *,
        name: str | None = None,
        frequency: str | ScheduleFrequency | None = None,
        run_time: str | None = None,
        scheduled_dates: Any = None,
        days_of_week: Any = None,
        day_of_month: int | None = None,
        start_date: str | None = None,
        min_reliability: float | None = None,
        source_type: str | None = None,
        is_active: bool | None = None,
        reference_now: datetime | str | None = None,
    ) -> CollectionSchedule:
        """Update an existing collection schedule and recompute its next run timestamp."""
        schedules = self.repository.load_all()
        idx = self._find_index(schedules, identifier)
        current = schedules[idx]

        new_name = current.name if name is None else name.strip()
        if not new_name:
            raise ScheduleError("Schedule name cannot be blank.")
        for other_idx, other in enumerate(schedules):
            if other_idx != idx and other.name.lower() == new_name.lower():
                raise ScheduleError(
                    f"Another collection schedule named '{new_name}' already exists."
                )

        ref = _to_naive_datetime(reference_now)
        updated = CollectionSchedule(
            schedule_id=current.schedule_id,
            name=new_name,
            frequency=current.frequency if frequency is None else frequency,
            run_time=current.run_time if run_time is None else run_time,
            scheduled_dates=(
                current.scheduled_dates if scheduled_dates is None else scheduled_dates
            ),
            days_of_week=current.days_of_week if days_of_week is None else days_of_week,
            day_of_month=current.day_of_month if day_of_month is None else day_of_month,
            start_date=current.start_date if start_date is None else start_date,
            min_reliability=(
                current.min_reliability if min_reliability is None else min_reliability
            ),
            source_type=current.source_type if source_type is None else source_type,
            is_active=current.is_active if is_active is None else is_active,
            last_run_at=current.last_run_at,
            created_at=current.created_at,
            updated_at=ref.isoformat(),
        )
        next_dt = compute_next_run_at(updated, after=ref - timedelta(seconds=1))
        updated.next_run_at = next_dt.isoformat() if next_dt is not None else None

        schedules[idx] = updated
        self.repository.save_all(schedules)
        return updated

    def remove_schedule(self, identifier: str) -> CollectionSchedule:
        """Delete a schedule by ID or name and persist the updated registry."""
        schedules = self.repository.load_all()
        idx = self._find_index(schedules, identifier)
        removed = schedules.pop(idx)
        self.repository.save_all(schedules)
        return removed

    # Acceptance Criterion 3: Determine whether a configured schedule is due to execute.
    def is_due(
        self,
        schedule: CollectionSchedule,
        *,
        now: datetime | str | None = None,
    ) -> bool:
        """Return True if an active schedule's next_run_at is at or before `now`."""
        if not schedule.is_active or not schedule.next_run_at:
            return False
        current = _to_naive_datetime(now)
        scheduled_dt = _to_naive_datetime(schedule.next_run_at)
        return scheduled_dt <= current

    # Acceptance Criterion 3: Automatically execute all due scheduled collections and advance schedules.
    def run_due_collections(
        self,
        *,
        now: datetime | str | None = None,
        manager: DataSourceManager | None = None,
        target_csv_path: str | Path | None = None,
        persist_to_properties_csv: bool = True,
        deduplicate: bool = True,
        fetch_fn: Callable[[Any], str] | None = None,
    ) -> SchedulerCycleResult:
        """Check all schedules against `now`, run automated collection for due ones, and advance next_run_at."""
        current = _to_naive_datetime(now)
        schedules = self.repository.load_all()
        mgr = manager or DataSourceManager()
        runs: list[ScheduledRunRecord] = []
        due_count = 0
        executed_count = 0

        for schedule in schedules:
            if not self.is_due(schedule, now=current):
                continue

            due_count += 1
            prev_scheduled = schedule.next_run_at or current.isoformat()
            try:
                collection_res = run_automated_collection(
                    manager=mgr,
                    min_reliability=schedule.min_reliability,
                    source_type=schedule.source_type,
                    persist_to_properties_csv=persist_to_properties_csv,
                    target_csv_path=target_csv_path,
                    deduplicate=deduplicate,
                    fetch_fn=fetch_fn,
                )
                schedule.last_run_at = current.isoformat()
                schedule.updated_at = current.isoformat()
                next_dt = compute_next_run_at(schedule, after=current)
                schedule.next_run_at = next_dt.isoformat() if next_dt is not None else None
                if schedule.frequency == ScheduleFrequency.ONCE and schedule.next_run_at is None:
                    schedule.is_active = False

                executed_count += 1
                runs.append(
                    ScheduledRunRecord(
                        schedule_id=schedule.schedule_id,
                        schedule_name=schedule.name,
                        executed_at=current.isoformat(),
                        previous_scheduled_at=prev_scheduled,
                        next_scheduled_at=schedule.next_run_at,
                        collection_result=collection_res,
                        status="completed",
                        message=(
                            f"Collected {collection_res.new_records_collected} new record(s) "
                            f"({collection_res.duplicates_skipped} duplicate(s) skipped)."
                        ),
                    )
                )
            except Exception as exc:
                runs.append(
                    ScheduledRunRecord(
                        schedule_id=schedule.schedule_id,
                        schedule_name=schedule.name,
                        executed_at=current.isoformat(),
                        previous_scheduled_at=prev_scheduled,
                        next_scheduled_at=schedule.next_run_at,
                        collection_result=None,
                        status="error",
                        message=str(exc),
                    )
                )

        if due_count > 0:
            self.repository.save_all(schedules)

        upcoming = self.get_upcoming_runs(after=current, schedules=schedules)
        return SchedulerCycleResult(
            evaluated_at=current.isoformat(),
            total_schedules=len(schedules),
            due_count=due_count,
            executed_count=executed_count,
            runs=runs,
            upcoming_runs=upcoming,
        )

    # Acceptance Criterion 3: Trigger a specific schedule immediately and update its next run timestamp.
    def run_schedule_now(
        self,
        identifier: str,
        *,
        now: datetime | str | None = None,
        manager: DataSourceManager | None = None,
        target_csv_path: str | Path | None = None,
        persist_to_properties_csv: bool = True,
        deduplicate: bool = True,
        fetch_fn: Callable[[Any], str] | None = None,
    ) -> ScheduledRunRecord:
        """Execute a named schedule immediately regardless of due timestamp, then update next_run_at."""
        current = _to_naive_datetime(now)
        schedules = self.repository.load_all()
        idx = self._find_index(schedules, identifier)
        schedule = schedules[idx]
        mgr = manager or DataSourceManager()
        prev_scheduled = schedule.next_run_at or current.isoformat()

        collection_res = run_automated_collection(
            manager=mgr,
            min_reliability=schedule.min_reliability,
            source_type=schedule.source_type,
            persist_to_properties_csv=persist_to_properties_csv,
            target_csv_path=target_csv_path,
            deduplicate=deduplicate,
            fetch_fn=fetch_fn,
        )
        schedule.last_run_at = current.isoformat()
        schedule.updated_at = current.isoformat()
        next_dt = compute_next_run_at(schedule, after=current)
        schedule.next_run_at = next_dt.isoformat() if next_dt is not None else None
        if schedule.frequency == ScheduleFrequency.ONCE and schedule.next_run_at is None:
            schedule.is_active = False

        self.repository.save_all(schedules)
        return ScheduledRunRecord(
            schedule_id=schedule.schedule_id,
            schedule_name=schedule.name,
            executed_at=current.isoformat(),
            previous_scheduled_at=prev_scheduled,
            next_scheduled_at=schedule.next_run_at,
            collection_result=collection_res,
            status="completed",
            message=(
                f"Collected {collection_res.new_records_collected} new record(s) "
                f"({collection_res.duplicates_skipped} duplicate(s) skipped)."
            ),
        )

    # Acceptance Criterion 4: Identify the earliest upcoming scheduled collection across all active schedules.
    def get_upcoming_runs(
        self,
        *,
        after: datetime | str | None = None,
        schedules: list[CollectionSchedule] | None = None,
    ) -> list[dict[str, Any]]:
        """Return upcoming active runs sorted chronologically with next run time and countdown."""
        ref = _to_naive_datetime(after)
        items = schedules if schedules is not None else self.repository.load_all()
        upcoming: list[dict[str, Any]] = []

        for sched in items:
            if not sched.is_active:
                continue
            next_dt: datetime | None = None
            if sched.next_run_at:
                parsed = _to_naive_datetime(sched.next_run_at)
                if parsed >= ref:
                    next_dt = parsed
            if next_dt is None:
                next_dt = compute_next_run_at(sched, after=ref - timedelta(seconds=1))
            if next_dt is None:
                continue

            delta_seconds = max(0, int((next_dt - ref).total_seconds()))
            upcoming.append(
                {
                    "schedule_id": sched.schedule_id,
                    "name": sched.name,
                    "frequency": sched.frequency.value,
                    "next_run_at": next_dt.isoformat(),
                    "seconds_until_run": delta_seconds,
                }
            )

        upcoming.sort(key=lambda item: item["next_run_at"])
        return upcoming

    def get_next_scheduled_run(
        self,
        *,
        after: datetime | str | None = None,
    ) -> dict[str, Any] | None:
        """Return the soonest upcoming scheduled collection entry, or None if none are active."""
        upcoming = self.get_upcoming_runs(after=after)
        return upcoming[0] if upcoming else None


# --- Display Formatters (Acceptance Criterion 4) ---
def _format_countdown(seconds: int) -> str:
    """Format a positive second offset into a readable countdown string (e.g. '2d 03h 15m')."""
    if seconds <= 0:
        return "due now"
    days, rem = divmod(seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, secs = divmod(rem, 60)
    parts: list[str] = []
    if days:
        parts.append(f"{days}d")
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    if not parts:
        parts.append(f"{secs}s")
    return " ".join(parts)


# Acceptance Criterion 4: Display configured schedules and their next scheduled collection times.
def format_schedules_table(
    schedules: list[CollectionSchedule],
    *,
    now: datetime | str | None = None,
) -> str:
    """Format configured schedules with recurrence, run time, status, and next collection time."""
    if not schedules:
        return "No collection schedules configured."

    ref = _to_naive_datetime(now)
    lines = [
        f"{'ID':<10} | {'Name':<24} | {'Frequency':<9} | {'Time':<5} | {'Status':<8} | {'Next Scheduled Run'}",
        "-" * 96,
    ]
    for sched in schedules:
        status = "Active" if sched.is_active else "Inactive"
        if sched.is_active and sched.next_run_at:
            next_dt = _to_naive_datetime(sched.next_run_at)
            secs = int((next_dt - ref).total_seconds())
            next_text = (
                f"{sched.next_run_at} ({'DUE NOW' if secs <= 0 else 'in ' + _format_countdown(secs)})"
            )
        else:
            next_text = "None"
        lines.append(
            f"{sched.schedule_id:<10} | {sched.name[:24]:<24} | {sched.frequency.value:<9} "
            f"| {sched.run_time:<5} | {status:<8} | {next_text}"
        )
    return "\n".join(lines)


# Acceptance Criterion 4: Format a highlighted display banner showing the next scheduled collection time.
def format_next_schedule_summary(
    scheduler: CollectionScheduler,
    *,
    now: datetime | str | None = None,
) -> str:
    """Format a console display showing the soonest and all upcoming collection times."""
    ref = _to_naive_datetime(now)
    schedules = scheduler.list_schedules()
    upcoming = scheduler.get_upcoming_runs(after=ref, schedules=schedules)
    next_run = upcoming[0] if upcoming else None

    lines = [
        "=" * 70,
        "                   NEXT SCHEDULED PROPERTY COLLECTION                 ",
        "=" * 70,
    ]
    if next_run is None:
        lines.append("Next Scheduled Run : None (no active upcoming schedules configured)")
    else:
        countdown = _format_countdown(next_run["seconds_until_run"])
        lines.append(
            f"Next Scheduled Run : {next_run['next_run_at']} ({countdown})"
        )
        lines.append(
            f"Schedule           : {next_run['name']} (ID: {next_run['schedule_id']}, "
            f"frequency: {next_run['frequency']})"
        )

    if len(upcoming) > 1:
        lines.append("-" * 70)
        lines.append("Further Upcoming Runs:")
        for item in upcoming[1:]:
            lines.append(
                f"  - {item['next_run_at']} | {item['name']} ({item['frequency']}, "
                f"in {_format_countdown(item['seconds_until_run'])})"
            )

    lines.append("=" * 70)
    return "\n".join(lines)


# Format a console summary of a scheduler evaluation cycle and resulting next runs.
def format_scheduler_cycle_report(result: SchedulerCycleResult) -> str:
    """Format a human-readable report after executing due scheduled collections."""
    lines = [
        "=" * 70,
        "                 SCHEDULED COLLECTION EXECUTION REPORT                ",
        "=" * 70,
        f"Evaluated At       : {result.evaluated_at}",
        f"Total Schedules    : {result.total_schedules}",
        f"Due Schedules      : {result.due_count}",
        f"Executed Runs      : {result.executed_count}",
        "-" * 70,
    ]
    if not result.runs:
        lines.append("No scheduled collections were due at this time.")
    else:
        for run in result.runs:
            next_label = run.next_scheduled_at or "None (completed)"
            lines.append(
                f"  [{run.status.upper()}] {run.schedule_name} (ID: {run.schedule_id}) -> "
                f"{run.message} Next: {next_label}"
            )
            if run.collection_result is not None:
                lines.append(format_collection_report(run.collection_result))

    if result.upcoming_runs:
        soonest = result.upcoming_runs[0]
        lines.append("-" * 70)
        lines.append(
            f"Next Scheduled Run : {soonest['next_run_at']} "
            f"({soonest['name']}, in {_format_countdown(soonest['seconds_until_run'])})"
        )
    lines.append("=" * 70)
    return "\n".join(lines)
