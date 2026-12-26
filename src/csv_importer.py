# ==============================================================================
# File: src/csv_importer.py
# Purpose: Implements User Story 2 (CSV Data Importing): validates uploaded CSV files,
#          checks required property columns, reads property records, and stores them.
# ==============================================================================

"""CSV Data Importing Module (User Story 2 - Member 1: Data Collection)."""

# --- Imports ---
from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

from src.exceptions import InvalidCsvFileError
from src.file_storage import (
    DEFAULT_PROPERTIES_CSV_PATH,
    OPTIONAL_PROPERTY_CSV_FIELDS,
    PROPERTY_CSV_FIELDS,
    append_properties_csv,
)

# --- Required & Optional Schema Configuration ---
# Canonical 7 required columns plus optional floor-area columns matching Data/properties.csv and Member 2/3/4 schemas.
REQUIRED_CSV_COLUMNS: tuple[str, ...] = PROPERTY_CSV_FIELDS
OPTIONAL_CSV_COLUMNS: tuple[str, ...] = OPTIONAL_PROPERTY_CSV_FIELDS


# --- Import Result Model ---
# Summarizes an uploaded CSV import operation (source path, destination, counts, and records).
@dataclass
class CsvImportResult:
    """Result summary returned after importing a property CSV file."""

    source_path: str
    target_path: str
    records_read: int
    records_imported: int
    records: list[dict[str, Any]]


# --- Upload & Column Validation Helpers ---
# Acceptance Criterion 1 & 4: Verify uploaded file exists, is a regular file, and uses .csv extension.
def validate_csv_upload(file_path: str | Path) -> Path:
    """Validate that an uploaded CSV file path exists, is a file, and ends with .csv."""
    if not isinstance(file_path, (str, Path)) or not str(file_path).strip():
        raise InvalidCsvFileError("CSV file path must be a non-empty path.")

    path = Path(str(file_path).strip())
    if not path.exists():
        raise InvalidCsvFileError(f"CSV file not found: '{path}'.")
    if not path.is_file():
        raise InvalidCsvFileError(f"Upload path is not a file: '{path}'.")
    if path.suffix.lower() != ".csv":
        raise InvalidCsvFileError(
            f"Invalid file type '{path.suffix or '(none)'}': expected a .csv file."
        )
    return path


# Acceptance Criterion 3: Check that all required property columns exist in the CSV header.
def check_required_columns(
    fieldnames: Sequence[str] | None,
    required_columns: Sequence[str] = REQUIRED_CSV_COLUMNS,
) -> dict[str, str]:
    """
    Verify that every required column is present in the CSV header row.
    Returns a mapping from canonical column name -> actual header key in the CSV.
    """
    if not fieldnames:
        raise InvalidCsvFileError("CSV file is empty or missing a header row.")

    normalized_headers: dict[str, str] = {}
    for raw_header in fieldnames:
        if raw_header is None:
            continue
        cleaned = raw_header.strip().lstrip("\ufeff").lower()
        if cleaned and cleaned not in normalized_headers:
            normalized_headers[cleaned] = raw_header

    missing = [
        col for col in required_columns if col.lower() not in normalized_headers
    ]
    if missing:
        raise InvalidCsvFileError(
            f"Invalid CSV file: missing required column(s): {', '.join(missing)}."
        )

    return {col: normalized_headers[col.lower()] for col in required_columns}


# --- CSV Reading & Parsing ---
# Acceptance Criterion 2 & 4: Read property rows from a validated CSV file and reject malformed data.
def read_properties_from_csv(
    file_path: str | Path,
    required_columns: Sequence[str] = REQUIRED_CSV_COLUMNS,
    optional_columns: Sequence[str] = OPTIONAL_CSV_COLUMNS,
) -> list[dict[str, Any]]:
    """
    Read and validate property records from an uploaded CSV file.
    Preserves optional columns (such as area_sqm and floor_area) when present.
    Raises InvalidCsvFileError if the file is invalid, unreadable, or missing required columns.
    """
    path = validate_csv_upload(file_path)

    try:
        with path.open(mode="r", encoding="utf-8-sig", newline="") as handle:
            content = handle.read()
    except UnicodeDecodeError as exc:
        raise InvalidCsvFileError(
            f"Invalid CSV file '{path}': file is not valid UTF-8 text."
        ) from exc
    except OSError as exc:
        raise InvalidCsvFileError(
            f"Unable to read CSV file '{path}': {exc}"
        ) from exc

    if not content.strip():
        raise InvalidCsvFileError(f"Invalid CSV file '{path}': file is empty.")

    lines = content.splitlines()
    try:
        reader = csv.DictReader(lines)
        column_map = check_required_columns(reader.fieldnames, required_columns)
        cleaned_headers = {
            raw_header.strip().lstrip("\ufeff").lower(): raw_header
            for raw_header in (reader.fieldnames or ())
            if raw_header is not None and raw_header.strip().lstrip("\ufeff")
        }
        optional_map = {
            col: cleaned_headers[col.lower()]
            for col in optional_columns
            if col.lower() in cleaned_headers and col not in column_map
        }
        full_map = {**column_map, **optional_map}

        records: list[dict[str, Any]] = []
        for row_num, row in enumerate(reader, start=2):
            # Detect extra unmapped columns (None key) or truncated rows (None value).
            if None in row:
                raise InvalidCsvFileError(
                    f"Malformed CSV row {row_num} in '{path}': too many columns."
                )
            if any(value is None for value in row.values()):
                raise InvalidCsvFileError(
                    f"Malformed CSV row {row_num} in '{path}': missing column values."
                )

            normalized_row = {
                col: (row[actual_key].strip() if row[actual_key] is not None else "")
                for col, actual_key in full_map.items()
            }
            records.append(normalized_row)
    except csv.Error as exc:
        raise InvalidCsvFileError(
            f"Malformed CSV syntax in '{path}': {exc}"
        ) from exc

    return records


# --- CSV Import & Persistence Pipeline ---
# Acceptance Criteria 1-4: Upload, validate columns, read records, and store into Data/properties.csv.
def import_csv_file(
    file_path: str | Path,
    target_csv_path: str | Path = DEFAULT_PROPERTIES_CSV_PATH,
    *,
    persist: bool = True,
    required_columns: Sequence[str] = REQUIRED_CSV_COLUMNS,
    optional_columns: Sequence[str] = OPTIONAL_CSV_COLUMNS,
) -> CsvImportResult:
    """
    Import property records from an uploaded CSV file into system storage.
    """
    source_path = validate_csv_upload(file_path)
    records = read_properties_from_csv(
        source_path,
        required_columns=required_columns,
        optional_columns=optional_columns,
    )

    imported_count = 0
    if persist and records:
        imported_count = append_properties_csv(records, csv_path=target_csv_path)

    return CsvImportResult(
        source_path=str(source_path),
        target_path=str(Path(target_csv_path)),
        records_read=len(records),
        records_imported=imported_count,
        records=records,
    )


# --- Display Formatting ---
# Format imported property rows as an aligned table for CLI / console display.
def format_imported_records_table(records: list[dict[str, Any]]) -> str:
    """Format imported property records as a readable terminal table."""
    if not records:
        return "No property records found in CSV file."

    has_area = any(str(r.get("area_sqm") or r.get("floor_area") or "").strip() for r in records)
    headers = (
        ("ID", "Type", "Location", "Price", "Beds", "Baths", "Area(sqm)")
        if has_area
        else ("ID", "Type", "Location", "Price", "Beds", "Baths")
    )
    rows = [
        (
            str(r.get("property_id", "")),
            str(r.get("property_type", "")),
            str(r.get("location", "")),
            str(r.get("price", "")),
            str(r.get("bedrooms", "")),
            str(r.get("bathrooms", "")),
            *(
                (str(r.get("area_sqm") or r.get("floor_area") or ""),)
                if has_area
                else ()
            ),
        )
        for r in records
    ]

    widths = [
        max(len(headers[col]), *(len(row[col]) for row in rows))
        for col in range(len(headers))
    ]
    sep = " | "
    header_line = sep.join(headers[col].ljust(widths[col]) for col in range(len(headers)))
    divider = "-+-".join("-" * widths[col] for col in range(len(headers)))
    body_lines = [
        sep.join(row[col].ljust(widths[col]) for col in range(len(headers)))
        for row in rows
    ]
    return "\n".join([header_line, divider, *body_lines])
