"""Shared property schema and CSV helpers used by every user story module."""

import csv
import os
from typing import Any, Dict, List, Optional, Set

# --------------------------------------------------------------------------- schema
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
    # Residential
    "apartment", "flat", "house", "condo", "townhouse", "villa", "duplex",
    "detached", "semi-detached", "terraced", "bungalow", "cottage", "penthouse",
    # Student accommodation
    "studio", "ensuite", "non-ensuite", "shared-room",
    # Land
    "land", "plot",
    # Commercial
    "office", "retail", "shop", "warehouse", "industrial",
}

MIN_PRICE: float = 1.0
MAX_PRICE: float = 100_000_000.0
RENT_SALE_THRESHOLD: float = 5_000.0  # prices below this are weekly rent
MAX_BEDROOMS: int = 50
MAX_BATHROOMS: float = 50.0

MISSING_TOKENS: Set[str] = {
    "", "na", "n/a", "none", "null", "nan", "-", "--", "?", "???", "unknown", "tbd", "poa"
}

# --------------------------------------------------------------------------- paths
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(PROJECT_ROOT, "Data")
COLLECTED_DATA_FILE = os.path.join(DATA_DIR, "properties.csv")
SAMPLE_DATA_FILE = os.path.join(DATA_DIR, "sample_properties.csv")
DEFAULT_DATA_FILE = COLLECTED_DATA_FILE if os.path.exists(COLLECTED_DATA_FILE) else SAMPLE_DATA_FILE
OUTPUT_FILE = os.path.join(DATA_DIR, "processed_properties.csv")


def load_properties(path: Optional[str] = None) -> List[Dict[str, Any]]:
    """Load property records from a CSV file as a list of dicts (raw strings)."""
    path = path or DEFAULT_DATA_FILE
    if not os.path.exists(path):
        raise FileNotFoundError(f"Data file not found: {path}")
    with open(path, newline="", encoding="utf-8-sig") as handle:
        return [dict(row) for row in csv.DictReader(handle)]


def save_properties(records: List[Dict[str, Any]], path: str,
                    fields: Optional[List[str]] = None) -> str:
    """Write records to CSV. Extra keys are appended after the standard fields."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    if fields is None:
        fields = list(REQUIRED_FIELDS)
        for record in records:
            fields.extend(k for k in record if k not in fields)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for record in records:
            writer.writerow({k: ("" if record.get(k) is None else record.get(k)) for k in fields})
    return path
