# ==============================================================================
# File: src/data_collection.py
# Purpose: Implements Member 1 data collection hooks compatible with Member 2 (data_cleaning.py)
#          and Member 4 (Property schema), integrating User Story 1 sources and User Story 2 CSV imports.
# ==============================================================================

"""Data Collection Module (Member 1 - Data Collection)."""

# --- Imports ---
from __future__ import annotations

from pathlib import Path
import random
from typing import Any
from urllib.parse import unquote, urlparse

from src.csv_importer import CsvImportResult, import_csv_file
from src.data_sources import DataSource, DataSourceManager, SourceType
from src.file_storage import (
    DEFAULT_PROPERTIES_CSV_PATH,
    PROPERTY_CSV_FIELDS,
    append_properties_csv,
    load_properties_csv,
)


# --- Source Filtering & Path Resolution ---
# Returns active sources that meet the minimum reliability threshold for collection.
def get_reliable_sources(
    manager: DataSourceManager | None = None,
    min_reliability: float = 0.5,
    source_type: SourceType | str | None = None,
) -> list[DataSource]:
    """Return active registered data sources meeting the minimum reliability score."""
    mgr = manager or DataSourceManager()
    return mgr.list_sources(
        active_only=True,
        source_type=source_type,
        min_reliability=min_reliability,
    )


# Convert local file paths or file:// URIs to Path objects; ignore remote HTTP(S) URLs.
def _resolve_local_csv_path(location: str) -> Path | None:
    """Resolve a local path or file:// URI into a Path, or return None for remote URLs."""
    parsed = urlparse(location)
    if parsed.scheme in {"http", "https"}:
        return None
    if parsed.scheme == "file":
        raw_path = unquote(parsed.path)
        if len(raw_path) >= 3 and raw_path[0] == "/" and raw_path[2] == ":":
            raw_path = raw_path[1:]
        return Path(raw_path)
    return Path(location)


# --- CSV Feed Collection ---
# Collects property rows from one registered CSV feed in the canonical 7-field Member 2/4 schema.
def collect_from_csv_source(source: DataSource) -> list[dict[str, Any]]:
    """Collect property records from a local csv_feed DataSource."""
    if source.source_type != SourceType.CSV_FEED:
        return []
    csv_path = _resolve_local_csv_path(source.location)
    if csv_path is None or not csv_path.exists():
        return []

    rows = load_properties_csv(csv_path)
    normalized: list[dict[str, Any]] = []
    for row in rows:
        record = {field: row.get(field, "") for field in PROPERTY_CSV_FIELDS}
        if not record.get("listing_url") and source.location:
            record["listing_url"] = source.location
        normalized.append(record)
    return normalized


# Collects records across all active reliable registered CSV sources and optionally persists them.
def collect_from_registered_sources(
    manager: DataSourceManager | None = None,
    min_reliability: float = 0.5,
    persist_to_properties_csv: bool = False,
    target_csv_path: str | Path = DEFAULT_PROPERTIES_CSV_PATH,
) -> list[dict[str, Any]]:
    """Collect property records from all active, reliable CSV data sources."""
    reliable_sources = get_reliable_sources(
        manager=manager,
        min_reliability=min_reliability,
        source_type=SourceType.CSV_FEED,
    )
    collected: list[dict[str, Any]] = []
    for source in reliable_sources:
        collected.extend(collect_from_csv_source(source))

    if persist_to_properties_csv and collected:
        append_properties_csv(collected, csv_path=target_csv_path)
    return collected


# --- Member 2 / Member 4 Integration Hooks ---
# User Story 2 hook: upload, validate required columns, read, and store property records from a CSV file.
def import_csv_properties(
    file_path: str | Path,
    target_csv_path: str | Path = DEFAULT_PROPERTIES_CSV_PATH,
    *,
    persist: bool = True,
) -> CsvImportResult:
    """Import property records from an uploaded CSV file into system storage."""
    return import_csv_file(
        file_path=file_path,
        target_csv_path=target_csv_path,
        persist=persist,
    )


# Production hook expected by Member 2 (src.data_cleaning.process_pipeline_records & main.py).
def fetch_raw_collected_data(
    csv_path: str | Path | None = None,
    manager: DataSourceManager | None = None,
    include_registered_csv_sources: bool = False,
    min_reliability: float = 0.5,
) -> list[dict[str, Any]]:
    """
    Return raw collected property records for downstream data processing.
    Loads from Data/properties.csv and optionally merges active reliable CSV sources.
    """
    records = load_properties_csv(csv_path or DEFAULT_PROPERTIES_CSV_PATH)
    if include_registered_csv_sources:
        records.extend(
            collect_from_registered_sources(
                manager=manager,
                min_reliability=min_reliability,
                persist_to_properties_csv=False,
            )
        )
    return records


# Simulation hook expected by Member 2 (main.py Option 2 & test_acceptance_criteria.py).
def generate_mock_collected_properties(
    count: int = 5,
    manager: DataSourceManager | None = None,
) -> list[dict[str, Any]]:
    """
    Generate simulated batches of collected properties in the canonical 7-field schema.
    Uses active registered source URLs when available so collection reflects managed sources.
    """
    types = ["apartment", "house", "condo", "studio", "townhouse", "ensuite"]
    cities = ["London", "Manchester", "Birmingham", "Leicester", "Edinburgh", "Leeds", "Bristol"]
    default_urls = {
        "London": "https://www.rightmove.co.uk/property-to-rent/London.html",
        "Manchester": "https://www.rightmove.co.uk/property-to-rent/Manchester.html",
        "Birmingham": "https://www.rightmove.co.uk/property-to-rent/Birmingham.html",
        "Leicester": "https://amberstudent.com/places/search/leicester-1811058253133",
        "Edinburgh": "https://www.rightmove.co.uk/property-to-rent/Edinburgh.html",
        "Leeds": "https://amberstudent.com/places/search/leeds-1811055811329",
        "Bristol": "https://www.rightmove.co.uk/property-to-rent/Bristol.html",
    }

    # Prefer active registered HTTP(S) sources if any exist in the registry.
    registered_urls: list[str] = []
    if manager is not None:
        registered_urls = [
            s.location
            for s in manager.list_sources(active_only=True)
            if s.location.startswith(("http://", "https://"))
        ]

    mock_records: list[dict[str, Any]] = []
    for _ in range(count):
        rand_id = f"MOCK_COLLECT_{random.randint(10000, 99999)}"
        ptype = random.choice(types)
        city = random.choice(cities)
        price = random.randint(80, 850) * 1000 if ptype != "ensuite" else random.randint(90, 250)
        beds = random.randint(1, 5) if ptype != "studio" else 0
        baths = max(1, beds - 1) if beds > 0 else 1
        url = (
            random.choice(registered_urls)
            if registered_urls
            else default_urls.get(city, f"https://www.rightmove.co.uk/property-to-rent/{city}.html")
        )

        mock_records.append(
            {
                "property_id": rand_id,
                "property_type": ptype,
                "location": f"{city} Central",
                "price": str(price),
                "bedrooms": str(beds),
                "bathrooms": str(baths),
                "listing_url": url,
            }
        )
    return mock_records
