# ==============================================================================
# File: src/collection_error_handler.py
# Purpose: Implements Sprint 03 User Story 2 (Collection Error Handling): detects
#          errors during property data collection, builds clear error messages,
#          records failure details persistently, and allows failed tasks to be retried.
# ==============================================================================

"""Collection Error Handling & Retry Module (Sprint 03 - User Story 2 - Member 1: Data Collection)."""

# --- Imports ---
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import tempfile
from typing import Any, Callable
import uuid

from src.data_collection import (
    CollectionResult,
    collect_records_from_source,
    deduplicate_property_records,
    format_collection_report,
    run_automated_collection,
)
from src.data_sources import DataSource, DataSourceManager, SourceType
from src.exceptions import (
    CollectionRetryError,
    DataSourceError,
    InvalidCsvFileError,
    SourceNotFoundError,
)
from src.file_storage import (
    DEFAULT_COLLECTION_ERRORS_PATH,
    DEFAULT_PROPERTIES_CSV_PATH,
    append_properties_csv,
    load_properties_csv,
)

# --- Error Classification & Status Constants ---
# Valid lifecycle statuses tracked for recorded collection failures.
VALID_FAILURE_STATUSES: frozenset[str] = frozenset(
    {"pending_retry", "resolved", "permanently_failed"}
)

# Default maximum retry attempts permitted per failed task before marking permanently failed.
DEFAULT_MAX_RETRIES = 3


def _now_utc_iso() -> str:
    """Return current UTC ISO-8601 timestamp truncated to whole seconds."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _to_timestamp_str(value: datetime | str | None) -> str:
    """Normalize an optional datetime or string timestamp for failure recording."""
    if value is None:
        return _now_utc_iso()
    if isinstance(value, datetime):
        return value.replace(microsecond=0).isoformat()
    if isinstance(value, str):
        cleaned = value.strip()
        if not cleaned:
            raise CollectionRetryError("Timestamp cannot be blank.")
        return cleaned
    raise CollectionRetryError(f"Expected datetime or string, got {type(value).__name__}.")


# --- Error Detection & Clear Message Formatting (Acceptance Criteria 1 & 2) ---
# Acceptance Criterion 1: Classify raw exceptions or error strings into clear error categories.
def classify_collection_error(error: Exception | str) -> str:
    """
    Detect and categorize the root cause of a property data collection error
    into a descriptive category label.
    """
    if isinstance(error, InvalidCsvFileError):
        return "invalid_csv"
    if isinstance(error, TimeoutError):
        return "timeout_error"
    if isinstance(error, FileNotFoundError):
        return "file_not_found"

    raw = str(error).strip().lower()
    if "timed out" in raw or "timeout" in raw:
        return "timeout_error"
    if "missing required column" in raw or "csv" in raw or "malformed" in raw:
        return "invalid_csv"
    if "no such file" in raw or "not found" in raw or "cannot find" in raw:
        return "file_not_found"
    if "json" in raw or "parse" in raw or "decode" in raw or "expecting value" in raw:
        return "parse_error"
    if "url" in raw or "http" in raw or "connection" in raw or "network" in raw or "urlopen" in raw:
        return "network_error"
    if "validation" in raw or "invalid" in raw or "empty" in raw:
        return "validation_error"
    return "unexpected_error"


# Acceptance Criterion 2: Turn low-level exceptions into clear, actionable error messages.
def format_clear_error_message(
    source_name: str,
    error_category: str,
    raw_error: str,
) -> str:
    """
    Build a clear, human-readable error message summarizing what failed,
    the source name, and recommended remediation.
    """
    clean_name = source_name.strip() or "Unknown Source"
    detail = raw_error.strip() or "No additional error detail provided."

    guidance_map: dict[str, str] = {
        "network_error": (
            f"Collection failed for '{clean_name}' due to a network or HTTP connection issue "
            f"({detail}). Verify connectivity/URL availability and retry."
        ),
        "timeout_error": (
            f"Collection timed out while waiting for '{clean_name}' ({detail}). "
            f"The remote feed may be slow or temporarily unavailable; retry later."
        ),
        "file_not_found": (
            f"Collection failed for '{clean_name}' because the target file could not be found "
            f"({detail}). Check the configured file path and retry."
        ),
        "invalid_csv": (
            f"Collection failed for '{clean_name}' because the CSV data is invalid or missing "
            f"required columns ({detail}). Correct the CSV schema before retrying."
        ),
        "parse_error": (
            f"Collection failed for '{clean_name}' because the response could not be parsed "
            f"({detail}). Check the JSON/HTML/CSV format."
        ),
        "validation_error": (
            f"Collection failed for '{clean_name}' due to invalid source configuration "
            f"({detail}). Update source settings and retry."
        ),
        "unexpected_error": (
            f"Unexpected collection error on '{clean_name}' ({detail}). "
            f"Review source details and retry the failed task."
        ),
    }
    return guidance_map.get(error_category, guidance_map["unexpected_error"])


# --- Failure & Retry Data Models (Acceptance Criteria 3 & 4) ---
# Persistent record capturing full context for a failed property collection attempt.
@dataclass
class CollectionFailureRecord:
    """Detailed audit entry for a failed property data collection attempt."""

    source_id: str
    source_name: str
    source_type: str
    source_location: str
    error_category: str
    raw_error: str
    clear_message: str
    failure_id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])
    occurred_at: str = field(default_factory=_now_utc_iso)
    last_retried_at: str | None = None
    attempt_count: int = 1
    max_retries: int = DEFAULT_MAX_RETRIES
    status: str = "pending_retry"  # pending_retry | resolved | permanently_failed
    schedule_name: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.source_name, str) or not self.source_name.strip():
            raise CollectionRetryError("source_name cannot be blank.")
        self.source_name = self.source_name.strip()
        self.source_id = str(self.source_id).strip()
        self.source_type = str(self.source_type).strip() or "unknown"
        self.source_location = str(self.source_location).strip()
        self.error_category = str(self.error_category).strip() or "unexpected_error"
        self.raw_error = str(self.raw_error).strip()
        if not self.clear_message or not isinstance(self.clear_message, str):
            self.clear_message = format_clear_error_message(
                self.source_name, self.error_category, self.raw_error
            )
        if isinstance(self.attempt_count, bool) or not isinstance(self.attempt_count, int) or self.attempt_count < 1:
            raise CollectionRetryError("attempt_count must be an integer >= 1.")
        if isinstance(self.max_retries, bool) or not isinstance(self.max_retries, int) or self.max_retries < 1:
            raise CollectionRetryError("max_retries must be an integer >= 1.")
        if self.status not in VALID_FAILURE_STATUSES:
            raise CollectionRetryError(
                f"Invalid failure status '{self.status}'. Must be one of {sorted(VALID_FAILURE_STATUSES)}."
            )
        if not isinstance(self.failure_id, str) or not self.failure_id.strip():
            raise CollectionRetryError("failure_id cannot be blank.")
        self.failure_id = self.failure_id.strip()

    def to_dict(self) -> dict[str, Any]:
        """Serialize failure record into a JSON-compatible dictionary."""
        return {
            "failure_id": self.failure_id,
            "source_id": self.source_id,
            "source_name": self.source_name,
            "source_type": self.source_type,
            "source_location": self.source_location,
            "error_category": self.error_category,
            "raw_error": self.raw_error,
            "clear_message": self.clear_message,
            "occurred_at": self.occurred_at,
            "last_retried_at": self.last_retried_at,
            "attempt_count": self.attempt_count,
            "max_retries": self.max_retries,
            "status": self.status,
            "schedule_name": self.schedule_name,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> CollectionFailureRecord:
        """Deserialize a failure record dictionary loaded from JSON storage."""
        if not isinstance(payload, dict):
            raise CollectionRetryError("Each stored failure record must be a JSON object.")
        required = {"source_name", "raw_error"}
        missing = [k for k in sorted(required) if k not in payload]
        if missing:
            raise CollectionRetryError(
                "Missing required failure field(s): " + ", ".join(missing)
            )
        return cls(
            failure_id=str(payload.get("failure_id") or uuid.uuid4().hex[:8]),
            source_id=str(payload.get("source_id") or ""),
            source_name=str(payload["source_name"]),
            source_type=str(payload.get("source_type") or "unknown"),
            source_location=str(payload.get("source_location") or ""),
            error_category=str(payload.get("error_category") or "unexpected_error"),
            raw_error=str(payload["raw_error"]),
            clear_message=str(payload.get("clear_message") or ""),
            occurred_at=str(payload.get("occurred_at") or _now_utc_iso()),
            last_retried_at=payload.get("last_retried_at"),
            attempt_count=int(payload.get("attempt_count", 1)),
            max_retries=int(payload.get("max_retries", DEFAULT_MAX_RETRIES)),
            status=str(payload.get("status") or "pending_retry"),
            schedule_name=payload.get("schedule_name"),
        )


# Outcome returned after retrying one failed collection task.
@dataclass
class RetryOutcome:
    """Result of retrying a single previously failed property collection task."""

    failure_id: str
    source_id: str
    source_name: str
    attempt_number: int
    succeeded: bool
    extracted_count: int
    new_records_collected: int
    duplicates_skipped: int
    records_persisted: int
    target_csv_path: str
    status: str
    message: str


# Summary returned after retrying all pending failed tasks.
@dataclass
class BatchRetryResult:
    """Summary report for retrying all pending failed collection tasks."""

    retried_at: str
    total_pending: int
    attempted_count: int
    resolved_count: int
    failed_count: int
    outcomes: list[RetryOutcome] = field(default_factory=list)


# Summary returned when running collection wrapped with full error detection and logging.
@dataclass
class ManagedCollectionResult:
    """Combines automated CollectionResult with detected and recorded error records."""

    collection_result: CollectionResult
    detected_errors: list[CollectionFailureRecord] = field(default_factory=list)
    clear_error_messages: list[str] = field(default_factory=list)


# --- JSON Repository for Collection Errors (Acceptance Criterion 3) ---
# Stores failed collection records persistently in Data/collection_errors.json.
class JsonCollectionErrorRepository:
    """JSON file-backed repository for property collection failures."""

    # Initialize with optional path; None defers to DEFAULT_COLLECTION_ERRORS_PATH at call time.
    def __init__(self, file_path: str | Path | None = None) -> None:
        self._explicit_path = Path(file_path) if file_path is not None else None

    @property
    def file_path(self) -> Path:
        """Resolve active JSON storage path (supports pytest monkeypatching)."""
        if self._explicit_path is not None:
            return self._explicit_path
        return Path(DEFAULT_COLLECTION_ERRORS_PATH)

    def load_all(self) -> list[CollectionFailureRecord]:
        """Load all recorded failures from JSON, returning [] if file does not exist yet."""
        path = self.file_path
        if not path.exists():
            return []
        try:
            raw_text = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise CollectionRetryError(
                f"Failed to read collection errors file '{path}': {exc}"
            ) from exc

        if not raw_text.strip():
            return []

        try:
            payload = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            raise CollectionRetryError(
                f"Corrupted JSON in collection errors file '{path}': {exc}"
            ) from exc

        if not isinstance(payload, dict) or not isinstance(payload.get("errors"), list):
            raise CollectionRetryError(
                f"Invalid format in collection errors file '{path}': expected {{\"errors\": [...]}}."
            )

        return [CollectionFailureRecord.from_dict(item) for item in payload["errors"]]

    def save_all(self, failures: list[CollectionFailureRecord]) -> None:
        """Atomically persist all failure records to JSON."""
        path = self.file_path
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"errors": [item.to_dict() for item in failures]}
        serialized = json.dumps(payload, indent=2, sort_keys=False) + "\n"

        fd, tmp_path = tempfile.mkstemp(
            dir=str(path.parent),
            prefix=".collection_errors_",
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


# --- Collection Error Manager (Acceptance Criteria 1-4) ---
# Detects failures, builds clear messages, persists failure logs, and retries failed tasks.
class CollectionErrorManager:
    """Service for recording, reporting, and retrying failed property collection tasks."""

    def __init__(self, repository: JsonCollectionErrorRepository | None = None) -> None:
        self.repository = (
            repository if repository is not None else JsonCollectionErrorRepository()
        )

    def _find_index(self, failures: list[CollectionFailureRecord], identifier: str) -> int:
        if not isinstance(identifier, str) or not identifier.strip():
            raise CollectionRetryError("Failure ID or source identifier cannot be blank.")
        key = identifier.strip().lower()
        # Prefer exact failure_id match first, then pending/latest match by source_id or source_name.
        for idx, item in enumerate(failures):
            if item.failure_id.lower() == key:
                return idx
        for idx in range(len(failures) - 1, -1, -1):
            item = failures[idx]
            if item.source_id.lower() == key or item.source_name.lower() == key:
                return idx
        raise CollectionRetryError(
            f"Collection failure record '{identifier}' was not found."
        )

    # Acceptance Criteria 1-3: Record details and clear message for a single collection failure.
    def record_failure(
        self,
        *,
        source_id: str,
        source_name: str,
        source_type: str = "unknown",
        source_location: str = "",
        error: Exception | str = "Collection failed",
        max_retries: int = DEFAULT_MAX_RETRIES,
        schedule_name: str | None = None,
        occurred_at: datetime | str | None = None,
    ) -> CollectionFailureRecord:
        """Detect category, generate a clear error message, and persist the failure record."""
        category = classify_collection_error(error)
        raw_msg = str(error).strip() or "Collection failed"
        clear_msg = format_clear_error_message(source_name, category, raw_msg)
        ts = _to_timestamp_str(occurred_at)

        failures = self.repository.load_all()
        record = CollectionFailureRecord(
            source_id=source_id,
            source_name=source_name,
            source_type=source_type,
            source_location=source_location,
            error_category=category,
            raw_error=raw_msg,
            clear_message=clear_msg,
            occurred_at=ts,
            attempt_count=1,
            max_retries=max_retries,
            status="pending_retry",
            schedule_name=schedule_name,
        )
        failures.append(record)
        self.repository.save_all(failures)
        return record

    # Acceptance Criteria 1-3: Inspect a CollectionResult and persist any failed source entries.
    def record_collection_result(
        self,
        collection_result: CollectionResult,
        *,
        manager: DataSourceManager | None = None,
        max_retries: int = DEFAULT_MAX_RETRIES,
        schedule_name: str | None = None,
    ) -> list[CollectionFailureRecord]:
        """Detect failed sources in a CollectionResult and persist detailed failure records."""
        if not isinstance(collection_result, CollectionResult):
            raise CollectionRetryError("Expected a CollectionResult instance.")

        error_statuses = [
            st for st in collection_result.source_statuses if st.status == "error"
        ]
        if not error_statuses:
            return []

        mgr = manager or DataSourceManager()
        sources_by_id = {src.source_id: src for src in mgr.list_sources()}
        failures = self.repository.load_all()
        recorded: list[CollectionFailureRecord] = []

        for st in error_statuses:
            src = sources_by_id.get(st.source_id)
            location = src.location if src is not None else ""
            raw_err = st.error_message or "Source collection error."
            category = classify_collection_error(raw_err)
            clear_msg = format_clear_error_message(st.source_name, category, raw_err)
            entry = CollectionFailureRecord(
                source_id=st.source_id,
                source_name=st.source_name,
                source_type=st.source_type,
                source_location=location,
                error_category=category,
                raw_error=raw_err,
                clear_message=clear_msg,
                occurred_at=collection_result.collected_at or _now_utc_iso(),
                attempt_count=1,
                max_retries=max_retries,
                status="pending_retry",
                schedule_name=schedule_name,
            )
            failures.append(entry)
            recorded.append(entry)

        self.repository.save_all(failures)
        return recorded

    def list_failures(
        self,
        *,
        status: str | None = None,
        source_id: str | None = None,
    ) -> list[CollectionFailureRecord]:
        """List recorded collection failures, optionally filtered by status or source_id."""
        failures = self.repository.load_all()
        if status is not None and status != "all":
            if status not in VALID_FAILURE_STATUSES:
                raise CollectionRetryError(
                    f"Invalid failure status '{status}'. Must be one of {sorted(VALID_FAILURE_STATUSES)} or 'all'."
                )
            failures = [f for f in failures if f.status == status]
        if source_id is not None and source_id.strip():
            key = source_id.strip().lower()
            failures = [
                f
                for f in failures
                if f.source_id.lower() == key or f.source_name.lower() == key
            ]
        return failures

    def get_failure(self, identifier: str) -> CollectionFailureRecord:
        """Retrieve a recorded failure by failure_id, source_id, or source_name."""
        failures = self.repository.load_all()
        idx = self._find_index(failures, identifier)
        return failures[idx]

    def clear_resolved(self) -> int:
        """Remove all resolved failure entries from storage and return count removed."""
        failures = self.repository.load_all()
        remaining = [item for item in failures if item.status != "resolved"]
        removed_count = len(failures) - len(remaining)
        if removed_count > 0:
            self.repository.save_all(remaining)
        return removed_count

    def dismiss_failure(self, identifier: str) -> CollectionFailureRecord:
        """Delete a single recorded failure entry by ID or source name."""
        failures = self.repository.load_all()
        idx = self._find_index(failures, identifier)
        removed = failures.pop(idx)
        self.repository.save_all(failures)
        return removed

    # Acceptance Criterion 4: Retry a specific failed collection task and update its stored status.
    def retry_failed_task(
        self,
        identifier: str,
        *,
        manager: DataSourceManager | None = None,
        target_csv_path: str | Path | None = None,
        persist_to_properties_csv: bool = True,
        deduplicate: bool = True,
        fetch_fn: Callable[[DataSource], Any] | None = None,
        timeout: float = 10.0,
        max_retries_override: int | None = None,
        now: datetime | str | None = None,
    ) -> RetryOutcome:
        """
        Retry a previously failed property data collection task by failure ID, source ID, or source name.
        Persists newly recovered unique records and updates failure status ('resolved' or 'permanently_failed').
        """
        failures = self.repository.load_all()
        idx = self._find_index(failures, identifier)
        entry = failures[idx]

        if entry.status == "resolved":
            raise CollectionRetryError(
                f"Failure '{entry.failure_id}' for '{entry.source_name}' is already resolved."
            )

        effective_max = (
            max_retries_override if max_retries_override is not None else entry.max_retries
        )
        if (
            isinstance(effective_max, bool)
            or not isinstance(effective_max, int)
            or effective_max < 1
        ):
            raise CollectionRetryError("max_retries_override must be an integer >= 1.")

        if entry.attempt_count >= effective_max:
            entry.status = "permanently_failed"
            self.repository.save_all(failures)
            raise CollectionRetryError(
                f"Maximum retry limit ({effective_max}) already reached for "
                f"'{entry.source_name}' (failure ID: {entry.failure_id})."
            )

        mgr = manager or DataSourceManager()
        retry_ts = _to_timestamp_str(now)
        entry.attempt_count += 1
        entry.last_retried_at = retry_ts

        # Look up the matching configured DataSource, or reconstruct transiently from failure metadata.
        source: DataSource | None = None
        try:
            source = mgr.get_source(entry.source_id or entry.source_name)
        except SourceNotFoundError:
            try:
                source = mgr.get_source(entry.source_name)
            except SourceNotFoundError:
                if entry.source_location and entry.source_type != "unknown":
                    source = DataSource(
                        source_id=entry.source_id or uuid.uuid4().hex[:8],
                        name=entry.source_name,
                        source_type=SourceType.from_value(entry.source_type),
                        location=entry.source_location,
                    )

        target_path = (
            Path(target_csv_path)
            if target_csv_path is not None
            else Path(DEFAULT_PROPERTIES_CSV_PATH)
        )

        if source is None:
            raw_err = (
                f"Configured source '{entry.source_name}' could not be found in the source registry."
            )
            entry.error_category = "validation_error"
            entry.raw_error = raw_err
            entry.clear_message = format_clear_error_message(
                entry.source_name, entry.error_category, raw_err
            )
            entry.status = (
                "permanently_failed"
                if entry.attempt_count >= effective_max
                else "pending_retry"
            )
            self.repository.save_all(failures)
            return RetryOutcome(
                failure_id=entry.failure_id,
                source_id=entry.source_id,
                source_name=entry.source_name,
                attempt_number=entry.attempt_count,
                succeeded=False,
                extracted_count=0,
                new_records_collected=0,
                duplicates_skipped=0,
                records_persisted=0,
                target_csv_path=str(target_path),
                status=entry.status,
                message=entry.clear_message,
            )

        try:
            extracted = collect_records_from_source(source, fetch_fn=fetch_fn, timeout=timeout)
        except Exception as exc:
            category = classify_collection_error(exc)
            raw_err = str(exc).strip() or "Retry attempt failed."
            entry.error_category = category
            entry.raw_error = raw_err
            entry.clear_message = format_clear_error_message(
                entry.source_name, category, raw_err
            )
            entry.status = (
                "permanently_failed"
                if entry.attempt_count >= effective_max
                else "pending_retry"
            )
            self.repository.save_all(failures)
            return RetryOutcome(
                failure_id=entry.failure_id,
                source_id=entry.source_id,
                source_name=entry.source_name,
                attempt_number=entry.attempt_count,
                succeeded=False,
                extracted_count=0,
                new_records_collected=0,
                duplicates_skipped=0,
                records_persisted=0,
                target_csv_path=str(target_path),
                status=entry.status,
                message=entry.clear_message,
            )

        # Deduplicate recovered records and persist any new ones.
        if deduplicate:
            existing = load_properties_csv(target_path)
            unique_records, skipped_dups = deduplicate_property_records(
                extracted,
                existing_records=existing,
                ignored_urls={source.location.strip().lower()} if source.location else None,
            )
        else:
            unique_records = list(extracted)
            skipped_dups = 0

        persisted_count = 0
        if persist_to_properties_csv and unique_records:
            persisted_count = append_properties_csv(unique_records, csv_path=target_path)

        entry.status = "resolved"
        self.repository.save_all(failures)
        return RetryOutcome(
            failure_id=entry.failure_id,
            source_id=entry.source_id,
            source_name=entry.source_name,
            attempt_number=entry.attempt_count,
            succeeded=True,
            extracted_count=len(extracted),
            new_records_collected=len(unique_records),
            duplicates_skipped=skipped_dups,
            records_persisted=persisted_count,
            target_csv_path=str(target_path),
            status=entry.status,
            message=(
                f"Retry #{entry.attempt_count} succeeded for '{entry.source_name}': "
                f"extracted {len(extracted)} record(s), stored {persisted_count} new."
            ),
        )

    # Acceptance Criterion 4: Retry all pending failed collection tasks in sequence.
    def retry_all_pending(
        self,
        *,
        manager: DataSourceManager | None = None,
        target_csv_path: str | Path | None = None,
        persist_to_properties_csv: bool = True,
        deduplicate: bool = True,
        fetch_fn: Callable[[DataSource], Any] | None = None,
        timeout: float = 10.0,
        max_retries_override: int | None = None,
        now: datetime | str | None = None,
    ) -> BatchRetryResult:
        """Retry every failure currently marked 'pending_retry' and return a batch summary."""
        pending = self.list_failures(status="pending_retry")
        outcomes: list[RetryOutcome] = []
        resolved_count = 0
        failed_count = 0

        for entry in pending:
            outcome = self.retry_failed_task(
                entry.failure_id,
                manager=manager,
                target_csv_path=target_csv_path,
                persist_to_properties_csv=persist_to_properties_csv,
                deduplicate=deduplicate,
                fetch_fn=fetch_fn,
                timeout=timeout,
                max_retries_override=max_retries_override,
                now=now,
            )
            outcomes.append(outcome)
            if outcome.succeeded:
                resolved_count += 1
            else:
                failed_count += 1

        return BatchRetryResult(
            retried_at=_to_timestamp_str(now),
            total_pending=len(pending),
            attempted_count=len(outcomes),
            resolved_count=resolved_count,
            failed_count=failed_count,
            outcomes=outcomes,
        )


# --- High-Level Error-Aware Collection Helper ---
def run_collection_with_error_handling(
    *,
    manager: DataSourceManager | None = None,
    error_manager: CollectionErrorManager | None = None,
    min_reliability: float = 0.5,
    source_type: SourceType | str | None = None,
    persist_to_properties_csv: bool = True,
    target_csv_path: str | Path | None = None,
    deduplicate: bool = True,
    fetch_fn: Callable[[DataSource], Any] | None = None,
    timeout: float = 10.0,
    max_retries: int = DEFAULT_MAX_RETRIES,
    schedule_name: str | None = None,
) -> ManagedCollectionResult:
    """
    Run automated collection while detecting source failures, displaying clear error messages,
    and recording failure details in CollectionErrorManager for later retry.
    """
    mgr = manager or DataSourceManager()
    err_mgr = error_manager if error_manager is not None else CollectionErrorManager()
    collection_res = run_automated_collection(
        manager=mgr,
        min_reliability=min_reliability,
        source_type=source_type,
        persist_to_properties_csv=persist_to_properties_csv,
        target_csv_path=target_csv_path,
        deduplicate=deduplicate,
        fetch_fn=fetch_fn,
        timeout=timeout,
    )
    recorded = err_mgr.record_collection_result(
        collection_res,
        manager=mgr,
        max_retries=max_retries,
        schedule_name=schedule_name,
    )
    messages = [item.clear_message for item in recorded]
    return ManagedCollectionResult(
        collection_result=collection_res,
        detected_errors=recorded,
        clear_error_messages=messages,
    )


# --- Report Formatting (Acceptance Criteria 2 & 3) ---
def format_collection_errors_report(failures: list[CollectionFailureRecord]) -> str:
    """Format recorded collection failures with clear messages, categories, and retry counts."""
    lines = [
        "=" * 70,
        "                   COLLECTION ERROR & FAILURE LOG                     ",
        "=" * 70,
    ]
    if not failures:
        lines.append("No collection errors recorded.")
        lines.append("=" * 70)
        return "\n".join(lines)

    pending = sum(1 for f in failures if f.status == "pending_retry")
    resolved = sum(1 for f in failures if f.status == "resolved")
    permanent = sum(1 for f in failures if f.status == "permanently_failed")
    lines.append(
        f"Total Failures     : {len(failures)} "
        f"(pending_retry: {pending}, resolved: {resolved}, permanently_failed: {permanent})"
    )
    lines.append("-" * 70)
    for item in failures:
        lines.append(
            f"[{item.status.upper()}] ID: {item.failure_id} | Source: {item.source_name} "
            f"({item.source_type}) | Category: {item.error_category}"
        )
        lines.append(
            f"  Occurred: {item.occurred_at} | Attempts: {item.attempt_count}/{item.max_retries}"
            + (f" | Last Retry: {item.last_retried_at}" if item.last_retried_at else "")
        )
        lines.append(f"  Message : {item.clear_message}")
    lines.append("=" * 70)
    return "\n".join(lines)


def format_retry_report(result: BatchRetryResult) -> str:
    """Format a summary report after retrying pending failed collection tasks."""
    lines = [
        "=" * 70,
        "                  COLLECTION RETRY EXECUTION REPORT                   ",
        "=" * 70,
        f"Retried At         : {result.retried_at}",
        f"Pending Found      : {result.total_pending}",
        f"Tasks Attempted    : {result.attempted_count}",
        f"Resolved           : {result.resolved_count}",
        f"Still Failed       : {result.failed_count}",
        "-" * 70,
    ]
    if not result.outcomes:
        lines.append("No pending failed collection tasks to retry.")
    else:
        for outcome in result.outcomes:
            tag = "OK" if outcome.succeeded else "ERROR"
            lines.append(
                f"  [{tag}] {outcome.source_name} (ID: {outcome.failure_id}, "
                f"attempt #{outcome.attempt_number}, status={outcome.status}): {outcome.message}"
            )
    lines.append("=" * 70)
    return "\n".join(lines)


def format_managed_collection_report(result: ManagedCollectionResult) -> str:
    """Format automated collection results followed by clear error details if any occurred."""
    parts = [format_collection_report(result.collection_result)]
    if result.detected_errors:
        parts.append(format_collection_errors_report(result.detected_errors))
    return "\n".join(parts)
