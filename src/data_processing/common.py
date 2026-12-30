import csv
import math
import os
import re
import tempfile
from typing import Any, Callable, Dict, List, Optional, Set, TypeVar

T = TypeVar("T")


class DataProcessingError(Exception):
    """Base exception for Data Processing validation, parsing, and storage errors."""


class MissingDatasetError(DataProcessingError, FileNotFoundError):
    """Raised when a target CSV dataset does not exist."""


class DatasetStorageError(DataProcessingError, OSError):
    """Raised when reading or atomically persisting a dataset fails."""


class FieldParseError(DataProcessingError, ValueError):
    """Raised when a raw property field cannot be parsed into its target type."""

    def __init__(self, field_name: str, raw_value: Any, detail: str) -> None:
        self.field_name = field_name
        self.raw_value = raw_value
        self.detail = detail
        super().__init__(f"{field_name}: {detail} (got {raw_value!r})")


class InvalidStrategyError(DataProcessingError, ValueError):
    """Raised when an unknown deduplication strategy is requested."""


class InvalidRecordBatchError(DataProcessingError, TypeError):
    """Raised when a batch processing function receives a non-list collection."""


DECIMAL_TOKEN_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$")


def parse_decimal_strict(raw_val: Any, field_name: str = "value") -> float:
    if raw_val is None or isinstance(raw_val, bool):
        raise FieldParseError(field_name, raw_val, "expected a numeric value")
    if isinstance(raw_val, (int, float)):
        coerced = float(raw_val)
        if not math.isfinite(coerced):
            raise FieldParseError(field_name, raw_val, "non-finite number")
        return coerced
    if not isinstance(raw_val, str):
        raise FieldParseError(field_name, raw_val, "unsupported type")
    token = raw_val.strip()
    if not DECIMAL_TOKEN_RE.fullmatch(token):
        raise FieldParseError(field_name, raw_val, "malformed numeric token")
    coerced = float(token)
    if not math.isfinite(coerced):
        raise FieldParseError(field_name, raw_val, "non-finite number")
    return coerced


def try_parse(parser_fn: Callable[..., T], *args: Any) -> Optional[T]:
    try:
        return parser_fn(*args)
    except FieldParseError:
        return None


REQUIRED_FIELDS: List[str] = [
    "property_id",
    "property_type",
    "location",
    "price",
    "bedrooms",
    "bathrooms",
    "listing_url",
]

OPTIONAL_FIELDS: List[str] = [
    "area_sqm",
    "floor_area",
]

SCHEMA_FIELDS: List[str] = REQUIRED_FIELDS + OPTIONAL_FIELDS

ALLOWED_PROPERTY_TYPES: Set[str] = {
    "apartment", "flat", "house", "condo", "townhouse", "villa", "duplex",
    "detached", "semi-detached", "terraced", "bungalow", "cottage", "penthouse",
    "studio", "ensuite", "non-ensuite", "shared-room",
    "land", "plot",
    "office", "retail", "shop", "warehouse", "industrial",
}

MIN_PRICE: float = 1.0
MAX_PRICE: float = 100_000_000.0
# Values below 5,000 in this dataset represent weekly rent rather than sale price
RENT_SALE_THRESHOLD: float = 5_000.0
MAX_BEDROOMS: int = 50
MAX_BATHROOMS: float = 50.0

MISSING_TOKENS: Set[str] = {
    "", "na", "n/a", "none", "null", "nan", "-", "--", "?", "???", "unknown", "tbd", "poa"
}

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(PROJECT_ROOT, "Data")
COLLECTED_DATA_FILE = os.path.join(DATA_DIR, "properties.csv")
SAMPLE_DATA_FILE = os.path.join(DATA_DIR, "sample_properties.csv")
DEFAULT_DATA_FILE = COLLECTED_DATA_FILE if os.path.exists(COLLECTED_DATA_FILE) else SAMPLE_DATA_FILE
OUTPUT_FILE = os.path.join(DATA_DIR, "processed_properties.csv")


def load_properties(path: Optional[str] = None) -> List[Dict[str, Any]]:
    target_file = path or DEFAULT_DATA_FILE
    try:
        with open(target_file, newline="", encoding="utf-8-sig") as csv_stream:
            return [dict(csv_row) for csv_row in csv.DictReader(csv_stream)]
    except FileNotFoundError as missing_err:
        raise MissingDatasetError(f"Data file not found: {target_file}") from missing_err
    except (OSError, csv.Error) as read_err:
        raise DatasetStorageError(f"Unable to read CSV dataset '{target_file}': {read_err}") from read_err


def save_properties(
    records: List[Dict[str, Any]],
    path: str,
    fields: Optional[List[str]] = None,
) -> str:
    abs_target = os.path.abspath(path)
    parent_folder = os.path.dirname(abs_target)
    column_order = list(fields) if fields is not None else list(REQUIRED_FIELDS)
    if fields is None:
        for property_item in records:
            if isinstance(property_item, dict):
                column_order.extend(
                    col_name for col_name in property_item if col_name not in column_order
                )

    temp_fd = None
    temp_file_path = None
    try:
        os.makedirs(parent_folder, exist_ok=True)
        # Write to a sibling temp file first so failed writes never corrupt the destination CSV
        temp_fd, temp_file_path = tempfile.mkstemp(dir=parent_folder, prefix=".dp_", suffix=".tmp")
        with os.fdopen(temp_fd, "w", newline="", encoding="utf-8") as csv_stream:
            temp_fd = None
            csv_writer = csv.DictWriter(csv_stream, fieldnames=column_order, extrasaction="ignore")
            csv_writer.writeheader()
            for property_item in records:
                row_map = property_item if isinstance(property_item, dict) else {}
                csv_writer.writerow(
                    {
                        col_name: ("" if row_map.get(col_name) is None else row_map.get(col_name))
                        for col_name in column_order
                    }
                )
        os.replace(temp_file_path, abs_target)
        return path
    except (OSError, csv.Error) as write_err:
        if temp_fd is not None:
            os.close(temp_fd)
        if temp_file_path and os.path.exists(temp_file_path):
            os.unlink(temp_file_path)
        raise DatasetStorageError(f"Unable to write CSV dataset '{path}': {write_err}") from write_err
