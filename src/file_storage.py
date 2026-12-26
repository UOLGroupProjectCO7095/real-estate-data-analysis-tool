# ==============================================================================
# File: src/file_storage.py
# Purpose: Implements persistent JSON storage for data sources (Data/data_sources.json)
#          and CSV read/write helpers for collected property records (Data/properties.csv).
# ==============================================================================

"""File storage module (Member 1 - Data Collection & Storage)."""

# --- Imports ---
from __future__ import annotations

import csv
import json
import os
from pathlib import Path
import tempfile
from typing import Any

from src.data_sources import DataSource
from src.exceptions import InvalidSourceDataError

# --- Storage Paths & Canonical Property Schema ---
# Canonical paths anchored at the project root's Data/ folder (matching Member 2 & Member 4).
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "Data"
DEFAULT_STORAGE_PATH = DATA_DIR / "data_sources.json"
DEFAULT_PROPERTIES_CSV_PATH = DATA_DIR / "properties.csv"
DEFAULT_SCHEDULES_PATH = DATA_DIR / "collection_schedules.json"
DEFAULT_COLLECTION_ERRORS_PATH = DATA_DIR / "collection_errors.json"
DEFAULT_COLLECTION_HISTORY_PATH = DATA_DIR / "collection_history.json"

# Canonical 7-column required property schema shared across Member 1, Member 2, and Member 4.
PROPERTY_CSV_FIELDS = (
    "property_id",
    "property_type",
    "location",
    "price",
    "bedrooms",
    "bathrooms",
    "listing_url",
)

# Optional floor-area columns shared with Member 2 (Data Processing) & Member 3 (Analytics US-02).
OPTIONAL_PROPERTY_CSV_FIELDS = (
    "area_sqm",
    "floor_area",
)
EXTENDED_PROPERTY_CSV_FIELDS = PROPERTY_CSV_FIELDS + OPTIONAL_PROPERTY_CSV_FIELDS


# --- JSON Repository for Data Sources ---
# File-based repository that stores registered property data sources in JSON.
class JsonSourceRepository:
    """JSON file-backed repository for property data sources."""

    # Initialize repository with target JSON file path.
    def __init__(self, file_path: str | Path | None = None) -> None:
        self.file_path = Path(file_path if file_path is not None else DEFAULT_STORAGE_PATH)

    # Read and deserialize all saved DataSource records from disk.
    def load_all(self) -> list[DataSource]:
        """Load all sources from the JSON file, returning [] if not created yet."""
        if not self.file_path.exists():
            return []
        try:
            raw_text = self.file_path.read_text(encoding="utf-8")
        except OSError as exc:
            raise InvalidSourceDataError(
                f"Failed to read sources file '{self.file_path}': {exc}"
            ) from exc

        if not raw_text.strip():
            return []

        try:
            payload = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            raise InvalidSourceDataError(
                f"Corrupted JSON in sources file '{self.file_path}': {exc}"
            ) from exc

        if not isinstance(payload, dict) or not isinstance(payload.get("sources"), list):
            raise InvalidSourceDataError(
                f"Invalid format in sources file '{self.file_path}': expected {{\"sources\": [...]}}."
            )

        return [DataSource.from_dict(item) for item in payload["sources"]]

    # Serialize and atomically write the full DataSource list to disk.
    def save_all(self, sources: list[DataSource]) -> None:
        """Atomically persist all sources to the JSON file."""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"sources": [source.to_dict() for source in sources]}
        serialized = json.dumps(payload, indent=2, sort_keys=False) + "\n"

        # Write to a temporary file first and replace atomically to prevent file corruption.
        fd, tmp_path = tempfile.mkstemp(
            dir=str(self.file_path.parent),
            prefix=".data_sources_",
            suffix=".tmp",
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                handle.write(serialized)
            os.replace(tmp_path, self.file_path)
        except Exception:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
            raise


# --- CSV Property Storage Helpers (Data/properties.csv) ---
# Read property rows from a CSV file using the shared 7-field dictionary layout.
def load_properties_csv(csv_path: str | Path | None = None) -> list[dict[str, Any]]:
    """Load property records from a CSV file as a list of dictionaries."""
    path = Path(csv_path if csv_path is not None else DEFAULT_PROPERTIES_CSV_PATH)
    if not path.exists():
        return []
    with path.open(mode="r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return [dict(row) for row in reader]


# Append normalized property rows to Data/properties.csv for downstream Member 2/3/4 processing.
def append_properties_csv(
    records: list[dict[str, Any]],
    csv_path: str | Path | None = None,
) -> int:
    """Append property records to the CSV file, preserving existing headers and optional area columns."""
    path = Path(csv_path if csv_path is not None else DEFAULT_PROPERTIES_CSV_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    needs_header = not path.exists() or path.stat().st_size == 0

    if not needs_header:
        # Preserve the existing CSV column order (including area_sqm / floor_area on 9-column files).
        with path.open(mode="r", encoding="utf-8-sig", newline="") as existing_handle:
            existing_header = next(csv.reader(existing_handle), [])
        fieldnames = [col for col in existing_header if col] or list(PROPERTY_CSV_FIELDS)
    else:
        fieldnames = list(PROPERTY_CSV_FIELDS)
        for opt_field in OPTIONAL_PROPERTY_CSV_FIELDS:
            if any(isinstance(r, dict) and opt_field in r for r in records) and opt_field not in fieldnames:
                fieldnames.append(opt_field)

    with path.open(mode="a", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        if needs_header:
            writer.writeheader()
        for record in records:
            row = record if isinstance(record, dict) else {}
            writer.writerow(
                {field: ("" if row.get(field) is None else row.get(field)) for field in fieldnames}
            )
    return len(records)


# Atomically rewrite Data/properties.csv when updating stored property records (e.g. extracted prices).
def write_properties_csv(
    records: list[dict[str, Any]],
    csv_path: str | Path | None = None,
) -> int:
    """Atomically write the full list of property records to a CSV file."""
    path = Path(csv_path if csv_path is not None else DEFAULT_PROPERTIES_CSV_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)

    # Preserve standard 7 columns first, followed by any additional keys present in records.
    fieldnames = list(PROPERTY_CSV_FIELDS)
    for record in records:
        if isinstance(record, dict):
            for key in record:
                if key not in fieldnames:
                    fieldnames.append(key)

    fd, tmp_path = tempfile.mkstemp(
        dir=str(path.parent),
        prefix=".properties_",
        suffix=".tmp",
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            for record in records:
                row = record if isinstance(record, dict) else {}
                writer.writerow(
                    {field: ("" if row.get(field) is None else row.get(field)) for field in fieldnames}
                )
        os.replace(tmp_path, path)
    except Exception:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    return len(records)
