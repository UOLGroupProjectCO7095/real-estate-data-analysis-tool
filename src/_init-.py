# ==============================================================================
# File: src/_init-.py
# Purpose: Marks src as a Python package and exports Member 1 data source & collection APIs.
# ==============================================================================

"""Real Estate Data Collection and Analysis Tool - Source Package."""

# --- Public API Imports ---
from src.data_collection import (
    collect_from_csv_source,
    collect_from_registered_sources,
    fetch_raw_collected_data,
    generate_mock_collected_properties,
    get_reliable_sources,
)
from src.data_sources import DataSource, DataSourceManager, SourceRepository, SourceType
from src.exceptions import (
    DataSourceError,
    DuplicateSourceError,
    InvalidSourceDataError,
    SourceNotFoundError,
)
from src.file_storage import (
    JsonSourceRepository,
    append_properties_csv,
    load_properties_csv,
)

# --- Exported Symbols ---
# Defines symbols available when importing directly from `src`.
__all__ = [
    "DataSource",
    "DataSourceError",
    "DataSourceManager",
    "DuplicateSourceError",
    "InvalidSourceDataError",
    "JsonSourceRepository",
    "SourceNotFoundError",
    "SourceRepository",
    "SourceType",
    "append_properties_csv",
    "collect_from_csv_source",
    "collect_from_registered_sources",
    "fetch_raw_collected_data",
    "generate_mock_collected_properties",
    "get_reliable_sources",
    "load_properties_csv",
]
