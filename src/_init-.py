# ==============================================================================
# File: src/__init__.py
# Purpose: Marks src as a Python package and exports User Story 1 (source management),
#          User Story 2 (CSV importing), storage, and data collection APIs.
# ==============================================================================

"""Real Estate Data Collection and Analysis Tool - Source Package."""

# --- Public API Imports ---
from src.csv_importer import (
    REQUIRED_CSV_COLUMNS,
    CsvImportResult,
    check_required_columns,
    format_imported_records_table,
    import_csv_file,
    read_properties_from_csv,
    validate_csv_upload,
)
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
    InvalidCsvFileError,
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
    "CsvImportResult",
    "DataSource",
    "DataSourceError",
    "DataSourceManager",
    "DuplicateSourceError",
    "InvalidCsvFileError",
    "InvalidSourceDataError",
    "JsonSourceRepository",
    "REQUIRED_CSV_COLUMNS",
    "SourceNotFoundError",
    "SourceRepository",
    "SourceType",
    "append_properties_csv",
    "check_required_columns",
    "collect_from_csv_source",
    "collect_from_registered_sources",
    "fetch_raw_collected_data",
    "format_imported_records_table",
    "generate_mock_collected_properties",
    "get_reliable_sources",
    "import_csv_file",
    "load_properties_csv",
    "read_properties_from_csv",
    "validate_csv_upload",
]
