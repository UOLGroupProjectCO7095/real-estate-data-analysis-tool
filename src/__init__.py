# ==============================================================================
# File: src/__init__.py
# Purpose: Marks src as a Python package and exports Sprint 01 (US1-US3),
#          Sprint 02 User Story 1 (Property Price Extraction), and Sprint 02
#          User Story 2 (Property Location Extraction) APIs.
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
    CollectionResult,
    SourceCollectionStatus,
    collect_from_csv_source,
    collect_from_registered_sources,
    deduplicate_property_records,
    extract_collected_property_locations,
    extract_collected_property_prices,
    extract_property_records,
    fetch_raw_collected_data,
    format_collection_report,
    generate_mock_collected_properties,
    get_reliable_sources,
    import_csv_properties,
    run_automated_collection,
)
from src.data_sources import DataSource, DataSourceManager, SourceRepository, SourceType
from src.exceptions import (
    CollectionError,
    DataSourceError,
    DuplicateSourceError,
    InvalidCsvFileError,
    InvalidSourceDataError,
    LocationExtractionError,
    PriceExtractionError,
    SourceNotFoundError,
)
from src.file_storage import (
    JsonSourceRepository,
    append_properties_csv,
    load_properties_csv,
    write_properties_csv,
)
from src.location_extractor import (
    LOCATION_FIELD_ALIASES,
    MISSING_LOCATION_TOKENS,
    ExtractedLocation,
    LocationExtractionResult,
    LocationIssue,
    extract_and_store_locations,
    extract_location_details,
    extract_locations_from_records,
    format_location_extraction_report,
    identify_location_info,
)
from src.price_extractor import (
    MISSING_PRICE_TOKENS,
    PRICE_FIELD_ALIASES,
    PriceExtractionResult,
    PriceIssue,
    extract_and_store_prices,
    extract_prices_from_records,
    extract_property_price,
    format_extracted_price,
    format_price_extraction_report,
    identify_price_info,
)

# --- Exported Symbols ---
# Defines symbols available when importing directly from `src`.
__all__ = [
    "CollectionError",
    "CollectionResult",
    "CsvImportResult",
    "DataSource",
    "DataSourceError",
    "DataSourceManager",
    "DuplicateSourceError",
    "ExtractedLocation",
    "InvalidCsvFileError",
    "InvalidSourceDataError",
    "JsonSourceRepository",
    "LOCATION_FIELD_ALIASES",
    "LocationExtractionError",
    "LocationExtractionResult",
    "LocationIssue",
    "MISSING_LOCATION_TOKENS",
    "MISSING_PRICE_TOKENS",
    "PRICE_FIELD_ALIASES",
    "PriceExtractionError",
    "PriceExtractionResult",
    "PriceIssue",
    "REQUIRED_CSV_COLUMNS",
    "SourceCollectionStatus",
    "SourceNotFoundError",
    "SourceRepository",
    "SourceType",
    "append_properties_csv",
    "check_required_columns",
    "collect_from_csv_source",
    "collect_from_registered_sources",
    "deduplicate_property_records",
    "extract_and_store_locations",
    "extract_and_store_prices",
    "extract_collected_property_locations",
    "extract_collected_property_prices",
    "extract_location_details",
    "extract_locations_from_records",
    "extract_prices_from_records",
    "extract_property_price",
    "extract_property_records",
    "fetch_raw_collected_data",
    "format_collection_report",
    "format_extracted_price",
    "format_imported_records_table",
    "format_location_extraction_report",
    "format_price_extraction_report",
    "generate_mock_collected_properties",
    "get_reliable_sources",
    "identify_location_info",
    "identify_price_info",
    "import_csv_file",
    "import_csv_properties",
    "load_properties_csv",
    "read_properties_from_csv",
    "run_automated_collection",
    "validate_csv_upload",
    "write_properties_csv",
]
