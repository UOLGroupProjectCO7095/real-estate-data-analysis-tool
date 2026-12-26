# ==============================================================================
# File: src/data_sources.py
# Purpose: Implements User Story 1 (Property Data Source Management): DataSource model,
#          validation rules, and DataSourceManager CRUD + display operations.
# ==============================================================================

"""Property Data Source Management (User Story 1 - Member 1: Data Collection)."""

# --- Imports ---
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Protocol
from urllib.parse import urlparse
import uuid

from src.exceptions import (
    DuplicateSourceError,
    InvalidSourceDataError,
    SourceNotFoundError,
)


# --- Source Type Enum ---
# Supported categories of property data sources used by the collection pipeline.
class SourceType(str, Enum):
    """Supported property data source categories."""

    API = "api"
    WEB_SCRAPER = "web_scraper"
    CSV_FEED = "csv_feed"
    MLS = "mls"
    PUBLIC_RECORDS = "public_records"

    @classmethod
    def parse(cls, value: SourceType | str) -> SourceType:
        """Parse a SourceType from an enum instance or case-insensitive string."""
        if isinstance(value, cls):
            return value
        if not isinstance(value, str):
            raise InvalidSourceDataError(
                f"Invalid source_type {value!r}; expected one of: {cls.choices_str()}"
            )
        normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
        try:
            return cls(normalized)
        except ValueError as exc:
            raise InvalidSourceDataError(
                f"Invalid source_type {value!r}; expected one of: {cls.choices_str()}"
            ) from exc

    @classmethod
    def choices_str(cls) -> str:
        """Return comma-separated valid source types."""
        return ", ".join(item.value for item in cls)


# --- Field Validators & Timestamp Helpers ---
# Generate UTC ISO-8601 timestamps for created_at and updated_at metadata.
def utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 format."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


# Ensure source names are non-empty strings within length limits.
def validate_name(name: str) -> str:
    """Validate and normalize a source name."""
    if not isinstance(name, str) or not name.strip():
        raise InvalidSourceDataError("Source name must be a non-empty string.")
    cleaned = name.strip()
    if len(cleaned) > 100:
        raise InvalidSourceDataError("Source name must be 100 characters or fewer.")
    return cleaned


# Validate HTTP(S) URLs for online sources and local/URL paths for CSV feeds.
def validate_location(location: str, source_type: SourceType) -> str:
    """Validate source URL or file/feed location."""
    if not isinstance(location, str) or not location.strip():
        raise InvalidSourceDataError("Source location (URL or path) must be non-empty.")
    cleaned = location.strip()

    parsed = urlparse(cleaned)
    if source_type == SourceType.CSV_FEED:
        # CSV feeds may point to HTTP(S)/file URLs or local/relative paths like Data/properties.csv.
        # On Windows, a single-letter drive prefix (e.g. C:\...) is parsed as scheme='c'.
        if parsed.scheme and len(parsed.scheme) > 1 and parsed.scheme not in {"http", "https", "file"}:
            raise InvalidSourceDataError(
                f"Unsupported URL scheme {parsed.scheme!r} for csv_feed."
            )
        return cleaned

    if parsed.scheme == "file" and parsed.path:
        return cleaned

    lowered = cleaned.lower()
    if (
        not parsed.netloc
        and (not parsed.scheme or len(parsed.scheme) == 1)
        and lowered.endswith((".json", ".html", ".htm", ".csv"))
    ):
        return cleaned

    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise InvalidSourceDataError(
            f"Source location {cleaned!r} must be a valid http:// or https:// URL "
            f"(or local .json/.html/.csv feed) for source_type '{source_type.value}'."
        )
    return cleaned


# Enforce numeric reliability scores in the inclusive range [0.0, 1.0].
def validate_reliability_score(score: float | int) -> float:
    """Validate reliability score in [0.0, 1.0]."""
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise InvalidSourceDataError("Reliability score must be a number between 0.0 and 1.0.")
    value = float(score)
    if not (0.0 <= value <= 1.0):
        raise InvalidSourceDataError("Reliability score must be between 0.0 and 1.0.")
    return round(value, 4)


# --- DataSource Domain Model ---
# Entity representing a single registered property data source.
@dataclass
class DataSource:
    """Represents a configured property data source."""

    name: str
    source_type: SourceType
    location: str
    description: str = ""
    reliability_score: float = 1.0
    is_active: bool = True
    metadata: dict[str, Any] = field(default_factory=dict)
    source_id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])
    created_at: str = field(default_factory=utc_now_iso)
    updated_at: str = field(default_factory=utc_now_iso)

    def __post_init__(self) -> None:
        self.name = validate_name(self.name)
        self.source_type = SourceType.parse(self.source_type)
        self.location = validate_location(self.location, self.source_type)
        if not isinstance(self.description, str):
            raise InvalidSourceDataError("Description must be a string.")
        self.description = self.description.strip()
        self.reliability_score = validate_reliability_score(self.reliability_score)
        if not isinstance(self.is_active, bool):
            raise InvalidSourceDataError("is_active must be a boolean.")
        if not isinstance(self.metadata, dict):
            raise InvalidSourceDataError("metadata must be a dictionary.")
        if not isinstance(self.source_id, str) or not self.source_id.strip():
            raise InvalidSourceDataError("source_id must be a non-empty string.")
        self.source_id = self.source_id.strip()

    def to_dict(self) -> dict[str, Any]:
        """Serialize the DataSource into a JSON-compatible dictionary."""
        return {
            "source_id": self.source_id,
            "name": self.name,
            "source_type": self.source_type.value,
            "location": self.location,
            "description": self.description,
            "reliability_score": self.reliability_score,
            "is_active": self.is_active,
            "metadata": dict(self.metadata),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DataSource:
        """Deserialize a DataSource from a dictionary."""
        if not isinstance(data, dict):
            raise InvalidSourceDataError("Source record must be a mapping.")
        try:
            return cls(
                source_id=data["source_id"],
                name=data["name"],
                source_type=data["source_type"],
                location=data["location"],
                description=data.get("description", ""),
                reliability_score=data.get("reliability_score", 1.0),
                is_active=data.get("is_active", True),
                metadata=data.get("metadata", {}),
                created_at=data.get("created_at", utc_now_iso()),
                updated_at=data.get("updated_at", utc_now_iso()),
            )
        except KeyError as exc:
            raise InvalidSourceDataError(f"Missing required field in source record: {exc}") from exc


# --- Repository Interface ---
# Repository protocol so DataSourceManager stays decoupled from concrete storage.
class SourceRepository(Protocol):
    """Repository interface for loading and saving property data sources."""

    def load_all(self) -> list[DataSource]:
        """Return all persisted data sources."""

    def save_all(self, sources: list[DataSource]) -> None:
        """Persist the full collection of data sources."""


# --- DataSourceManager Service (CRUD & Display) ---
# Coordinates CRUD operations, uniqueness validation, and display formatting for sources.
class DataSourceManager:
    """Manages CRUD operations and display formatting for property data sources."""

    def __init__(self, repository: SourceRepository | None = None) -> None:
        if repository is None:
            from src.file_storage import JsonSourceRepository

            repository = JsonSourceRepository()
        self.repository: SourceRepository = repository

    # Acceptance Criterion 1: Allow property data sources to be added.
    def add_source(
        self,
        name: str,
        source_type: SourceType | str,
        location: str,
        description: str = "",
        reliability_score: float = 1.0,
        is_active: bool = True,
        metadata: dict[str, Any] | None = None,
    ) -> DataSource:
        """Register and persist a new property data source."""
        sources = self.repository.load_all()
        candidate = DataSource(
            name=name,
            source_type=SourceType.parse(source_type),
            location=location,
            description=description,
            reliability_score=reliability_score,
            is_active=is_active,
            metadata=dict(metadata) if metadata is not None else {},
        )

        self._ensure_unique_name(sources, candidate.name)
        while any(existing.source_id == candidate.source_id for existing in sources):
            candidate = DataSource(
                name=candidate.name,
                source_type=candidate.source_type,
                location=candidate.location,
                description=candidate.description,
                reliability_score=candidate.reliability_score,
                is_active=candidate.is_active,
                metadata=candidate.metadata,
            )

        sources.append(candidate)
        self.repository.save_all(sources)
        return candidate

    # Acceptance Criterion 2: Display/retrieve available property data sources.
    def list_sources(
        self,
        active_only: bool = False,
        source_type: SourceType | str | None = None,
        min_reliability: float = 0.0,
    ) -> list[DataSource]:
        """Return available data sources, optionally filtered by status, type, or reliability."""
        validate_reliability_score(min_reliability)
        sources = self.repository.load_all()
        parsed_type = SourceType.parse(source_type) if source_type is not None else None

        filtered = [
            source
            for source in sources
            if (not active_only or source.is_active)
            and (parsed_type is None or source.source_type == parsed_type)
            and source.reliability_score >= min_reliability
        ]
        return sorted(filtered, key=lambda item: item.name.lower())

    # Look up a single source by exact ID or case-insensitive name.
    def get_source(self, identifier: str) -> DataSource:
        """Retrieve a single data source by source_id or case-insensitive name."""
        sources = self.repository.load_all()
        _, source = self._find_index_and_source(sources, identifier)
        return source

    # Acceptance Criterion 3: Allow source information to be updated.
    def update_source(
        self,
        identifier: str,
        *,
        name: str | None = None,
        source_type: SourceType | str | None = None,
        location: str | None = None,
        description: str | None = None,
        reliability_score: float | None = None,
        is_active: bool | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> DataSource:
        """Update an existing data source's attributes and persist changes."""
        sources = self.repository.load_all()
        index, current = self._find_index_and_source(sources, identifier)

        new_name = validate_name(name) if name is not None else current.name
        if new_name.lower() != current.name.lower():
            self._ensure_unique_name(sources, new_name, exclude_id=current.source_id)

        new_type = (
            SourceType.parse(source_type)
            if source_type is not None
            else current.source_type
        )
        new_location = validate_location(
            location if location is not None else current.location,
            new_type,
        )

        if description is not None and not isinstance(description, str):
            raise InvalidSourceDataError("Description must be a string.")
        new_description = (
            description.strip() if description is not None else current.description
        )

        new_score = (
            validate_reliability_score(reliability_score)
            if reliability_score is not None
            else current.reliability_score
        )

        if is_active is not None and not isinstance(is_active, bool):
            raise InvalidSourceDataError("is_active must be a boolean.")
        new_active = is_active if is_active is not None else current.is_active

        if metadata is not None and not isinstance(metadata, dict):
            raise InvalidSourceDataError("metadata must be a dictionary.")
        new_metadata = dict(metadata) if metadata is not None else dict(current.metadata)

        updated = DataSource(
            source_id=current.source_id,
            name=new_name,
            source_type=new_type,
            location=new_location,
            description=new_description,
            reliability_score=new_score,
            is_active=new_active,
            metadata=new_metadata,
            created_at=current.created_at,
            updated_at=utc_now_iso(),
        )
        sources[index] = updated
        self.repository.save_all(sources)
        return updated

    # Acceptance Criterion 4: Allow unwanted sources to be removed.
    def remove_source(self, identifier: str) -> DataSource:
        """Remove an unwanted data source by source_id or case-insensitive name."""
        sources = self.repository.load_all()
        index, removed = self._find_index_and_source(sources, identifier)
        del sources[index]
        self.repository.save_all(sources)
        return removed

    # Render sources as an aligned text table for terminal display.
    @staticmethod
    def format_sources_table(sources: list[DataSource]) -> str:
        """Format a list of data sources as a readable table for display."""
        if not sources:
            return "No property data sources found."

        headers = ("ID", "Name", "Type", "Status", "Reliability", "Location")
        rows = [
            (
                s.source_id,
                s.name,
                s.source_type.value,
                "active" if s.is_active else "inactive",
                f"{s.reliability_score:.2f}",
                s.location,
            )
            for s in sources
        ]

        widths = [
            max(len(headers[col]), *(len(row[col]) for row in rows))
            for col in range(len(headers))
        ]
        sep = "  "
        header_line = sep.join(headers[col].ljust(widths[col]) for col in range(len(headers)))
        divider = sep.join("-" * widths[col] for col in range(len(headers)))
        body_lines = [
            sep.join(row[col].ljust(widths[col]) for col in range(len(headers)))
            for row in rows
        ]
        return "\n".join([header_line, divider, *body_lines])

    # Render detailed attributes for a single source.
    @staticmethod
    def format_source_details(source: DataSource) -> str:
        """Format detailed information for a single data source."""
        lines = [
            f"ID:          {source.source_id}",
            f"Name:        {source.name}",
            f"Type:        {source.source_type.value}",
            f"Status:      {'active' if source.is_active else 'inactive'}",
            f"Reliability: {source.reliability_score:.2f}",
            f"Location:    {source.location}",
            f"Description: {source.description or '-'}",
            f"Created At:  {source.created_at}",
            f"Updated At:  {source.updated_at}",
        ]
        if source.metadata:
            lines.append(f"Metadata:    {source.metadata}")
        return "\n".join(lines)

    # --- Internal Lookup & Uniqueness Helpers ---
    # Prevent duplicate source names (case-insensitive) when adding or renaming.
    @staticmethod
    def _ensure_unique_name(
        sources: list[DataSource],
        name: str,
        exclude_id: str | None = None,
    ) -> None:
        normalized = name.strip().lower()
        for source in sources:
            if exclude_id is not None and source.source_id == exclude_id:
                continue
            if source.name.lower() == normalized:
                raise DuplicateSourceError(
                    f"A property data source named '{name}' already exists."
                )

    @staticmethod
    def _find_index_and_source(
        sources: list[DataSource],
        identifier: str,
    ) -> tuple[int, DataSource]:
        if not isinstance(identifier, str) or not identifier.strip():
            raise SourceNotFoundError("Source identifier must be a non-empty string.")
        needle = identifier.strip()
        for idx, source in enumerate(sources):
            if source.source_id == needle:
                return idx, source
        needle_lower = needle.lower()
        for idx, source in enumerate(sources):
            if source.name.lower() == needle_lower:
                return idx, source
        raise SourceNotFoundError(f"Property data source '{identifier}' was not found.")
