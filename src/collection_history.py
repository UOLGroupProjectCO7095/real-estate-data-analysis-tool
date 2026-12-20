# ==============================================================================
# File: src/collection_history.py
# Purpose: Implements Sprint 03 User Story 3 (Collection History Tracking): records
#          each property collection activity, stores collection dates and times,
#          tracks successful property counts, and lets users view past records.
# ==============================================================================

"""Collection History Tracking Module (Sprint 03 - User Story 3 - Member 1: Data Collection)."""

# --- Imports ---
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import tempfile
from typing import Any
import uuid

from src.collection_error_handler import RetryOutcome
from src.collection_scheduler import parse_schedule_date
from src.csv_importer import CsvImportResult
from src.data_collection import CollectionResult
from src.exceptions import CollectionHistoryError
from src.file_storage import DEFAULT_COLLECTION_HISTORY_PATH

# --- History Constants & Helpers ---
# Recognized activity types recorded during automated collection, imports, scheduling, or retries.
VALID_ACTIVITY_TYPES: frozenset[str] = frozenset(
    {
        "automated_collection",
        "csv_import",
        "scheduled_collection",
        "error_retry",
    }
)

# Valid summary statuses for recorded collection activities.
VALID_HISTORY_STATUSES: frozenset[str] = frozenset({"success", "partial", "failed"})


def _parse_timestamp_parts(value: datetime | str | None) -> tuple[str, str, str]:
    """
    Normalize a timestamp (or current UTC time) into:
    (iso_timestamp, collection_date 'YYYY-MM-DD', collection_time 'HH:MM:SS').
    """
    if value is None:
        dt = datetime.now(timezone.utc).replace(microsecond=0)
    elif isinstance(value, datetime):
        dt = value.replace(microsecond=0)
    elif isinstance(value, str):
        cleaned = value.strip()
        if not cleaned:
            raise CollectionHistoryError("Collection timestamp cannot be blank.")
        try:
            dt = datetime.fromisoformat(cleaned.replace("Z", "+00:00")).replace(microsecond=0)
        except ValueError as exc:
            raise CollectionHistoryError(
                f"Invalid ISO collection timestamp '{value}': {exc}"
            ) from exc
    else:
        raise CollectionHistoryError(
            f"Expected datetime or ISO timestamp string, got {type(value).__name__}."
        )

    return dt.isoformat(), dt.date().isoformat(), dt.time().strftime("%H:%M:%S")


# --- Collection History Data Model (Acceptance Criteria 1-3) ---
# Persistent record capturing one property data collection activity, date, time, and counts.
@dataclass
class CollectionHistoryEntry:
    """Audit record representing a single property data collection activity."""

    activity_type: str
    collected_at: str
    collection_date: str
    collection_time: str
    properties_collected: int
    total_extracted: int = 0
    duplicates_skipped: int = 0
    records_persisted: int = 0
    sources_evaluated: int = 0
    sources_succeeded: int = 0
    sources_failed: int = 0
    source_names: list[str] = field(default_factory=list)
    target_csv_path: str = ""
    status: str = "success"
    notes: str = ""
    history_id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])

    def __post_init__(self) -> None:
        if not isinstance(self.activity_type, str) or not self.activity_type.strip():
            raise CollectionHistoryError("activity_type cannot be blank.")
        self.activity_type = self.activity_type.strip().lower()
        if self.activity_type not in VALID_ACTIVITY_TYPES:
            raise CollectionHistoryError(
                f"Invalid activity_type '{self.activity_type}'. "
                f"Valid options: {sorted(VALID_ACTIVITY_TYPES)}."
            )

        iso_ts, iso_date, iso_time = _parse_timestamp_parts(self.collected_at)
        self.collected_at = iso_ts
        self.collection_date = (
            self.collection_date.strip() if self.collection_date else iso_date
        )
        self.collection_time = (
            self.collection_time.strip() if self.collection_time else iso_time
        )

        for count_name in (
            "properties_collected",
            "total_extracted",
            "duplicates_skipped",
            "records_persisted",
            "sources_evaluated",
            "sources_succeeded",
            "sources_failed",
        ):
            val = getattr(self, count_name)
            if isinstance(val, bool) or not isinstance(val, int) or val < 0:
                raise CollectionHistoryError(
                    f"{count_name} must be a non-negative integer."
                )

        if self.status not in VALID_HISTORY_STATUSES:
            raise CollectionHistoryError(
                f"Invalid history status '{self.status}'. "
                f"Valid options: {sorted(VALID_HISTORY_STATUSES)}."
            )
        if not isinstance(self.history_id, str) or not self.history_id.strip():
            raise CollectionHistoryError("history_id cannot be blank.")
        self.history_id = self.history_id.strip()
        self.source_names = [str(name).strip() for name in self.source_names if str(name).strip()]
        self.target_csv_path = str(self.target_csv_path).strip()
        self.notes = str(self.notes).strip()

    def to_dict(self) -> dict[str, Any]:
        """Serialize history entry into a JSON-compatible dictionary."""
        return {
            "history_id": self.history_id,
            "activity_type": self.activity_type,
            "collected_at": self.collected_at,
            "collection_date": self.collection_date,
            "collection_time": self.collection_time,
            "properties_collected": self.properties_collected,
            "total_extracted": self.total_extracted,
            "duplicates_skipped": self.duplicates_skipped,
            "records_persisted": self.records_persisted,
            "sources_evaluated": self.sources_evaluated,
            "sources_succeeded": self.sources_succeeded,
            "sources_failed": self.sources_failed,
            "source_names": list(self.source_names),
            "target_csv_path": self.target_csv_path,
            "status": self.status,
            "notes": self.notes,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> CollectionHistoryEntry:
        """Deserialize a history entry dictionary loaded from JSON storage."""
        if not isinstance(payload, dict):
            raise CollectionHistoryError("Each history record must be a JSON object.")
        required = {"activity_type", "collected_at", "properties_collected"}
        missing = [k for k in sorted(required) if k not in payload]
        if missing:
            raise CollectionHistoryError(
                "Missing required history field(s): " + ", ".join(missing)
            )
        return cls(
            history_id=str(payload.get("history_id") or uuid.uuid4().hex[:8]),
            activity_type=str(payload["activity_type"]),
            collected_at=str(payload["collected_at"]),
            collection_date=str(payload.get("collection_date") or ""),
            collection_time=str(payload.get("collection_time") or ""),
            properties_collected=int(payload["properties_collected"]),
            total_extracted=int(payload.get("total_extracted", 0)),
            duplicates_skipped=int(payload.get("duplicates_skipped", 0)),
            records_persisted=int(payload.get("records_persisted", 0)),
            sources_evaluated=int(payload.get("sources_evaluated", 0)),
            sources_succeeded=int(payload.get("sources_succeeded", 0)),
            sources_failed=int(payload.get("sources_failed", 0)),
            source_names=list(payload.get("source_names") or []),
            target_csv_path=str(payload.get("target_csv_path") or ""),
            status=str(payload.get("status") or "success"),
            notes=str(payload.get("notes") or ""),
        )


# --- JSON Repository for Collection History ---
# Persists chronological property collection activities in Data/collection_history.json.
class JsonCollectionHistoryRepository:
    """JSON file-backed repository for property collection history records."""

    # Initialize with optional path; None defers to DEFAULT_COLLECTION_HISTORY_PATH at call time.
    def __init__(self, file_path: str | Path | None = None) -> None:
        self._explicit_path = Path(file_path) if file_path is not None else None

    @property
    def file_path(self) -> Path:
        """Resolve active JSON storage path (supports pytest monkeypatching)."""
        if self._explicit_path is not None:
            return self._explicit_path
        return Path(DEFAULT_COLLECTION_HISTORY_PATH)

    def load_all(self) -> list[CollectionHistoryEntry]:
        """Load all recorded history entries from JSON, returning [] if file is missing."""
        path = self.file_path
        if not path.exists():
            return []
        try:
            raw_text = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise CollectionHistoryError(
                f"Failed to read collection history file '{path}': {exc}"
            ) from exc

        if not raw_text.strip():
            return []

        try:
            payload = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            raise CollectionHistoryError(
                f"Corrupted JSON in collection history file '{path}': {exc}"
            ) from exc

        if not isinstance(payload, dict) or not isinstance(payload.get("history"), list):
            raise CollectionHistoryError(
                f"Invalid format in collection history file '{path}': expected {{\"history\": [...]}}."
            )

        return [CollectionHistoryEntry.from_dict(item) for item in payload["history"]]

    def save_all(self, entries: list[CollectionHistoryEntry]) -> None:
        """Atomically persist all collection history records to JSON."""
        path = self.file_path
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"history": [item.to_dict() for item in entries]}
        serialized = json.dumps(payload, indent=2, sort_keys=False) + "\n"

        fd, tmp_path = tempfile.mkstemp(
            dir=str(path.parent),
            prefix=".collection_history_",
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


# --- Collection History Manager (Acceptance Criteria 1-4) ---
# Records collection activities with dates/times/counts and supports querying past records.
class CollectionHistoryManager:
    """Service for recording and viewing property data collection history."""

    def __init__(self, repository: JsonCollectionHistoryRepository | None = None) -> None:
        self.repository = (
            repository if repository is not None else JsonCollectionHistoryRepository()
        )

    # Acceptance Criteria 1-3: Record an arbitrary collection activity with date, time, and counts.
    def record_activity(
        self,
        *,
        activity_type: str = "automated_collection",
        properties_collected: int,
        total_extracted: int | None = None,
        duplicates_skipped: int = 0,
        records_persisted: int | None = None,
        sources_evaluated: int = 0,
        sources_succeeded: int = 0,
        sources_failed: int = 0,
        source_names: list[str] | None = None,
        target_csv_path: str | Path = "",
        status: str = "success",
        notes: str = "",
        collected_at: datetime | str | None = None,
    ) -> CollectionHistoryEntry:
        """Record a property collection activity with date, time, and successful count."""
        iso_ts, iso_date, iso_time = _parse_timestamp_parts(collected_at)
        entry = CollectionHistoryEntry(
            activity_type=activity_type,
            collected_at=iso_ts,
            collection_date=iso_date,
            collection_time=iso_time,
            properties_collected=properties_collected,
            total_extracted=(
                properties_collected if total_extracted is None else total_extracted
            ),
            duplicates_skipped=duplicates_skipped,
            records_persisted=(
                properties_collected if records_persisted is None else records_persisted
            ),
            sources_evaluated=sources_evaluated,
            sources_succeeded=sources_succeeded,
            sources_failed=sources_failed,
            source_names=list(source_names or []),
            target_csv_path=str(target_csv_path),
            status=status,
            notes=notes,
        )
        entries = self.repository.load_all()
        entries.append(entry)
        self.repository.save_all(entries)
        return entry

    # Acceptance Criteria 1-3: Record history from an automated CollectionResult.
    def record_collection_result(
        self,
        result: CollectionResult,
        *,
        activity_type: str = "automated_collection",
        notes: str = "",
        collected_at: datetime | str | None = None,
    ) -> CollectionHistoryEntry:
        """Record one automated or scheduled CollectionResult into persistent collection history."""
        if not isinstance(result, CollectionResult):
            raise CollectionHistoryError("Expected a CollectionResult instance.")

        if result.sources_failed > 0 and result.sources_succeeded == 0:
            status = "failed"
        elif result.sources_failed > 0:
            status = "partial"
        else:
            status = "success"

        src_names = [
            st.source_name
            for st in result.source_statuses
            if st.status != "skipped"
        ]
        timestamp = collected_at if collected_at is not None else (result.collected_at or None)
        return self.record_activity(
            activity_type=activity_type,
            properties_collected=result.new_records_collected,
            total_extracted=result.total_extracted,
            duplicates_skipped=result.duplicates_skipped,
            records_persisted=result.records_persisted,
            sources_evaluated=result.sources_evaluated,
            sources_succeeded=result.sources_succeeded,
            sources_failed=result.sources_failed,
            source_names=src_names,
            target_csv_path=result.target_csv_path,
            status=status,
            notes=notes,
            collected_at=timestamp,
        )

    # Acceptance Criteria 1-3: Record history from a CSV upload/import operation.
    def record_csv_import(
        self,
        import_result: CsvImportResult,
        *,
        notes: str = "",
        collected_at: datetime | str | None = None,
    ) -> CollectionHistoryEntry:
        """Record a Sprint 01 US2 CSV import operation into collection history."""
        if not isinstance(import_result, CsvImportResult):
            raise CollectionHistoryError("Expected a CsvImportResult instance.")
        return self.record_activity(
            activity_type="csv_import",
            properties_collected=import_result.records_read,
            total_extracted=import_result.records_read,
            duplicates_skipped=0,
            records_persisted=import_result.records_imported,
            sources_evaluated=1,
            sources_succeeded=1,
            sources_failed=0,
            source_names=[Path(import_result.source_path).name],
            target_csv_path=import_result.target_path,
            status="success",
            notes=notes or f"Imported from {import_result.source_path}",
            collected_at=collected_at,
        )

    # Acceptance Criteria 1-3: Record history from a retried failed collection task.
    def record_retry_outcome(
        self,
        outcome: RetryOutcome,
        *,
        collected_at: datetime | str | None = None,
    ) -> CollectionHistoryEntry:
        """Record a Sprint 03 US2 error-retry outcome into collection history."""
        if not isinstance(outcome, RetryOutcome):
            raise CollectionHistoryError("Expected a RetryOutcome instance.")
        return self.record_activity(
            activity_type="error_retry",
            properties_collected=outcome.new_records_collected if outcome.succeeded else 0,
            total_extracted=outcome.extracted_count,
            duplicates_skipped=outcome.duplicates_skipped,
            records_persisted=outcome.records_persisted,
            sources_evaluated=1,
            sources_succeeded=1 if outcome.succeeded else 0,
            sources_failed=0 if outcome.succeeded else 1,
            source_names=[outcome.source_name],
            target_csv_path=outcome.target_csv_path,
            status="success" if outcome.succeeded else "failed",
            notes=outcome.message,
            collected_at=collected_at,
        )

    # Acceptance Criterion 4: Retrieve and filter previous collection history entries.
    def list_history(
        self,
        *,
        activity_type: str | None = None,
        status: str | None = None,
        date_from: str | None = None,
        date_to: str | None = None,
        limit: int | None = None,
        newest_first: bool = True,
    ) -> list[CollectionHistoryEntry]:
        """List previous collection records with optional activity, status, date-range, and limit filters."""
        entries = self.repository.load_all()

        if activity_type is not None and activity_type != "all":
            normalized_type = activity_type.strip().lower()
            if normalized_type not in VALID_ACTIVITY_TYPES:
                raise CollectionHistoryError(
                    f"Invalid activity_type '{activity_type}'. "
                    f"Valid options: {sorted(VALID_ACTIVITY_TYPES)} or 'all'."
                )
            entries = [e for e in entries if e.activity_type == normalized_type]

        if status is not None and status != "all":
            normalized_status = status.strip().lower()
            if normalized_status not in VALID_HISTORY_STATUSES:
                raise CollectionHistoryError(
                    f"Invalid history status '{status}'. "
                    f"Valid options: {sorted(VALID_HISTORY_STATUSES)} or 'all'."
                )
            entries = [e for e in entries if e.status == normalized_status]

        if date_from:
            from_iso = parse_schedule_date(date_from)
            entries = [e for e in entries if e.collection_date >= from_iso]

        if date_to:
            to_iso = parse_schedule_date(date_to)
            entries = [e for e in entries if e.collection_date <= to_iso]

        if newest_first:
            entries = list(reversed(entries))

        if limit is not None:
            if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
                raise CollectionHistoryError("limit must be a positive integer.")
            entries = entries[:limit]

        return entries

    # Acceptance Criterion 4: Look up one previous collection record by history_id.
    def get_history_entry(self, history_id: str) -> CollectionHistoryEntry:
        """Retrieve a specific previous collection record by its history_id."""
        if not isinstance(history_id, str) or not history_id.strip():
            raise CollectionHistoryError("history_id cannot be blank.")
        key = history_id.strip().lower()
        for entry in self.repository.load_all():
            if entry.history_id.lower() == key:
                return entry
        raise CollectionHistoryError(
            f"Collection history record '{history_id}' was not found."
        )

    # Compute aggregate totals across all historical collection runs.
    def get_summary_stats(self) -> dict[str, Any]:
        """Compute aggregate counts across all recorded collection activities."""
        entries = self.repository.load_all()
        by_type: dict[str, int] = {}
        for entry in entries:
            by_type[entry.activity_type] = by_type.get(entry.activity_type, 0) + 1
        return {
            "total_activities": len(entries),
            "total_properties_collected": sum(e.properties_collected for e in entries),
            "total_extracted": sum(e.total_extracted for e in entries),
            "total_persisted": sum(e.records_persisted for e in entries),
            "total_duplicates_skipped": sum(e.duplicates_skipped for e in entries),
            "latest_collected_at": entries[-1].collected_at if entries else None,
            "by_activity_type": by_type,
        }

    def clear_history(self) -> int:
        """Remove all stored history entries and return how many records were deleted."""
        entries = self.repository.load_all()
        count = len(entries)
        if count > 0:
            self.repository.save_all([])
        return count


# --- Display Formatters (Acceptance Criterion 4) ---
def format_collection_history_table(entries: list[CollectionHistoryEntry]) -> str:
    """Format previous collection records into an aligned table with dates, times, and counts."""
    if not entries:
        return "No collection history records found."

    lines = [
        f"{'ID':<10} | {'Date':<10} | {'Time':<8} | {'Activity':<20} | {'Status':<7} | {'Collected':>9} | {'Persisted':>9} | {'Sources'}",
        "-" * 104,
    ]
    for entry in entries:
        sources_str = ", ".join(entry.source_names) if entry.source_names else "-"
        lines.append(
            f"{entry.history_id:<10} | {entry.collection_date:<10} | {entry.collection_time:<8} | "
            f"{entry.activity_type:<20} | {entry.status:<7} | "
            f"{entry.properties_collected:>9} | {entry.records_persisted:>9} | {sources_str[:32]}"
        )
    return "\n".join(lines)


def format_collection_history_details(entry: CollectionHistoryEntry) -> str:
    """Format full details for a single historical collection record."""
    sources = ", ".join(entry.source_names) if entry.source_names else "-"
    lines = [
        f"History ID           : {entry.history_id}",
        f"Activity Type        : {entry.activity_type}",
        f"Status               : {entry.status}",
        f"Collection Date      : {entry.collection_date}",
        f"Collection Time      : {entry.collection_time}",
        f"Timestamp (ISO)      : {entry.collected_at}",
        f"Properties Collected : {entry.properties_collected}",
        f"Total Extracted      : {entry.total_extracted}",
        f"Duplicates Skipped   : {entry.duplicates_skipped}",
        f"Records Persisted    : {entry.records_persisted}",
        f"Sources              : {sources} (ok={entry.sources_succeeded}, failed={entry.sources_failed})",
        f"Target CSV           : {entry.target_csv_path or '-'}",
        f"Notes                : {entry.notes or '-'}",
    ]
    return "\n".join(lines)


def format_collection_history_report(
    entries: list[CollectionHistoryEntry],
    *,
    summary: dict[str, Any] | None = None,
) -> str:
    """Format a complete report of previous property collection records and totals."""
    lines = [
        "=" * 70,
        "                   PROPERTY COLLECTION HISTORY REPORT                 ",
        "=" * 70,
    ]
    if summary is not None:
        lines.append(f"Total Activities     : {summary.get('total_activities', len(entries))}")
        lines.append(
            f"Total Collected      : {summary.get('total_properties_collected', 0)} "
            f"(persisted: {summary.get('total_persisted', 0)}, "
            f"duplicates_skipped: {summary.get('total_duplicates_skipped', 0)})"
        )
        lines.append(f"Latest Collection    : {summary.get('latest_collected_at') or 'None'}")
        lines.append("-" * 70)

    lines.append(format_collection_history_table(entries))
    lines.append("=" * 70)
    return "\n".join(lines)
