# ==============================================================================
# File: src/exceptions.py
# Purpose: Defines domain exceptions for Sprint 01 (US1-US3), Sprint 02 (US1-US3),
#          and Sprint 03 (US1: Scheduling, US2: Error Handling, US3: History Tracking).
# ==============================================================================

"""Domain exceptions for property data source management."""


# --- Base Exception ---
# Base exception so callers and CLI handlers can catch all source errors uniformly.
class DataSourceError(Exception):
    """Base exception for data source management errors."""


# --- Specific Validation & Lookup Exceptions ---
# Raised when source fields (name, type, location, reliability_score) fail validation.
class InvalidSourceDataError(DataSourceError):
    """Raised when source attributes fail validation."""


# Raised when adding or renaming a source collides with an existing source name.
class DuplicateSourceError(DataSourceError):
    """Raised when attempting to add or rename to a duplicate source."""


# Raised when a lookup, update, or removal targets an unknown source ID or name.
class SourceNotFoundError(DataSourceError):
    """Raised when a requested data source cannot be found."""


# --- CSV Import Exceptions (User Story 2) ---
# Raised when an uploaded CSV file is missing, unreadable, malformed, or lacks required columns.
class InvalidCsvFileError(DataSourceError):
    """Raised when an uploaded CSV file is invalid or missing required columns."""


# --- Automated Collection Exceptions (User Story 3) ---
# Raised when automated collection configuration or execution encounters a fatal error.
class CollectionError(DataSourceError):
    """Raised when automated property data collection cannot proceed."""


# --- Price Extraction Exceptions (Sprint 02 - User Story 1) ---
# Raised when a price extraction source file or input dataset cannot be processed.
class PriceExtractionError(DataSourceError):
    """Raised when property price extraction encounters an invalid source or input."""


# --- Location Extraction Exceptions (Sprint 02 - User Story 2) ---
# Raised when a location extraction source file or input dataset cannot be processed.
class LocationExtractionError(DataSourceError):
    """Raised when property location extraction encounters an invalid source or input."""


# --- Specification Extraction Exceptions (Sprint 02 - User Story 3) ---
# Raised when a specification extraction source file or input dataset cannot be processed.
class SpecificationExtractionError(DataSourceError):
    """Raised when property specification extraction encounters an invalid source or input."""


# --- Collection Scheduling Exceptions (Sprint 03 - User Story 1) ---
# Raised when collection schedule parameters, dates, times, or storage are invalid.
class ScheduleError(DataSourceError):
    """Raised when collection scheduling configuration or execution fails."""


# --- Collection Error Handling Exceptions (Sprint 03 - User Story 2) ---
# Raised when failure logs, retry configuration, or retrying failed tasks cannot proceed.
class CollectionRetryError(DataSourceError):
    """Raised when retrying or managing failed collection records fails."""


# --- Collection History Exceptions (Sprint 03 - User Story 3) ---
# Raised when collection history records, filters, or JSON storage fail validation.
class CollectionHistoryError(DataSourceError):
    """Raised when recording or querying property collection history fails."""
