"""
Properties module (Member 4) - the nine property management user stories.

    US-4.1 register_property            US-4.6 filter_by_location
    US-4.2 get_property                 US-4.7 filter_by_price
    US-4.3 update_property              US-4.8 filter_by_type
    US-4.4 delete_property              US-4.9 sort_properties / compare_properties
    US-4.5 search_properties

Records are stored in Data/properties.csv as ordinary comma-separated values.
The folder name is written exactly as "Data" because Linux paths are case-sensitive.
Columns added by other modules (for example area_sqm) are kept when the file is saved.
"""

import csv
import math
import os
import re
from pathlib import Path

from src.data_processing.common import ALLOWED_PROPERTY_TYPES, RENT_SALE_THRESHOLD

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CSV_FILE = PROJECT_ROOT / "Data" / "properties.csv"

FIELDS = [
    "property_id",
    "property_type",
    "location",
    "price",
    "bedrooms",
    "bathrooms",
    "listing_url",
]
NUMERIC_FIELDS = ("price", "bedrooms", "bathrooms")
ID_PATTERN = re.compile(r"[A-Za-z][A-Za-z0-9_-]{2,49}")
URL_PATTERN = re.compile(r"https?://[^\s.]+\.\S+", re.IGNORECASE)


# ---------------------------------------------------------------- CSV storage

def load_properties():
    """Return every stored property as a list of dictionaries."""
    with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)
        missing = [field for field in FIELDS if field not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"{CSV_FILE} is missing columns: {', '.join(missing)}")
        return [
            {key: (value or "").strip() for key, value in row.items() if key is not None}
            for row in reader
        ]


def save_properties(properties):
    """Write all records to a temporary file, then swap it in for the old one."""
    columns = list(FIELDS)
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as csv_file:
            header = next(csv.reader(csv_file), [])
        columns += [name for name in header if name not in columns]
    for record in properties:
        columns += [name for name in record if name not in columns]
    temp_file = Path(f"{CSV_FILE}.tmp")
    with open(temp_file, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns, restval="",
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(properties)
    os.replace(temp_file, CSV_FILE)


# ------------------------------------------------------------ shared helpers

def normalise(value):
    """Lower-case text with the outer spaces removed, used for comparisons."""
    return str(value).strip().lower()


def parse_number(value):
    """Convert a value such as '450000' or '£1,200.50' to float, or None."""
    text = str(value).strip().replace("£", "").replace(",", "")
    try:
        number = float(text)
    except ValueError:
        return None
    return number if math.isfinite(number) else None


def validate_property(property_data):
    """Return a list of problems with a record. An empty list means valid."""
    errors = []
    for field in FIELDS:
        if str(property_data.get(field) or "").strip() == "" and property_data.get(field) != 0:
            errors.append(f"{field} is required")
    if errors:
        return errors

    if not ID_PATTERN.fullmatch(str(property_data["property_id"]).strip()):
        errors.append("property_id must start with a letter and have 3-50 letters, digits, _ or -")
    if normalise(property_data["property_type"]) not in ALLOWED_PROPERTY_TYPES:
        errors.append("property_type is not recognised")

    price = parse_number(property_data["price"])
    if price is None or price <= 0:
        errors.append("price must be a number greater than 0")
    bedrooms = parse_number(property_data["bedrooms"])
    if bedrooms is None or bedrooms < 0 or bedrooms != int(bedrooms):
        errors.append("bedrooms must be a whole number, 0 or more")
    bathrooms = parse_number(property_data["bathrooms"])
    if bathrooms is None or bathrooms < 0:
        errors.append("bathrooms must be a number, 0 or more")

    if not URL_PATTERN.fullmatch(str(property_data["listing_url"]).strip()):
        errors.append("listing_url must be a full http:// or https:// address")
    return errors


def clean_record(property_data):
    """Keep the stored columns only, trimmed, with the type in lower case."""
    record = {field: str(property_data[field]).strip() for field in FIELDS}
    record["property_type"] = record["property_type"].lower()
    for field in NUMERIC_FIELDS:
        record[field] = record[field].replace("£", "").replace(",", "")
    return record


def find_index(properties, property_id):
    """Position of a property in the list, or -1 if the ID is not there."""
    wanted = normalise(property_id)
    for index, record in enumerate(properties):
        if normalise(record["property_id"]) == wanted:
            return index
    return -1


# ------------------------------------------------- US-4.1 property registration

def register_property(property_data):
    """Add a valid property with a new ID. Returns True if it was stored."""
    if validate_property(property_data):
        return False
    properties = load_properties()
    if find_index(properties, property_data["property_id"]) != -1:
        return False
    properties.append(clean_record(property_data))
    save_properties(properties)
    return True


def register_property_with_message(property_data):
    """Register a property and explain the result to the user."""
    errors = validate_property(property_data)
    if errors:
        return "property not registered! " + "; ".join(errors)
    if register_property(property_data):
        return "property registered!"
    return "property not registered! property_id already exists"


# ------------------------------------------------------ US-4.2 property retrieval

def get_property(property_id):
    """Return the record with this ID (any letter case), or None."""
    properties = load_properties()
    index = find_index(properties, property_id)
    return None if index == -1 else properties[index]


# --------------------------------------------------------- US-4.3 property update

def update_property(property_id, updated_data):
    """Change fields of a stored property. The ID itself cannot be changed."""
    if not updated_data or "property_id" in updated_data:
        return False
    if any(field not in FIELDS for field in updated_data):
        return False
    properties = load_properties()
    index = find_index(properties, property_id)
    if index == -1:
        return False
    changed = {**properties[index], **updated_data}
    if validate_property(changed):
        return False
    properties[index] = {**properties[index], **clean_record(changed)}
    save_properties(properties)
    return True


# ------------------------------------------------------- US-4.4 property deletion

def delete_property(property_id):
    """Remove a property. Returns False when the ID does not exist."""
    properties = load_properties()
    index = find_index(properties, property_id)
    if index == -1:
        return False
    del properties[index]
    save_properties(properties)
    return True


# --------------------------------------------------------- US-4.5 property search

def search_properties(keyword):
    """Find records whose ID, type or location contains the keyword."""
    wanted = normalise(keyword)
    if not wanted:
        return []
    return [
        record for record in load_properties()
        if any(wanted in normalise(record[field])
               for field in ("property_id", "property_type", "location"))
    ]


# ------------------------------------------------- US-4.6 location based filtering

def filter_by_location(location):
    """Find records whose location contains the given text."""
    wanted = normalise(location)
    if not wanted:
        return []
    return [r for r in load_properties() if wanted in normalise(r["location"])]


# ---------------------------------------------------- US-4.7 price based filtering

def check_price_range(minimum, maximum):
    """Return True when the two limits describe a usable price range."""
    if minimum is not None and minimum < 0:
        return False
    if maximum is not None and maximum < 0:
        return False
    if minimum is not None and maximum is not None and minimum > maximum:
        return False
    return True


def price_in_range(price, minimum, maximum):
    """Return True when minimum <= price <= maximum. None means no limit."""
    if minimum is not None and price < minimum:
        return False
    if maximum is not None and price > maximum:
        return False
    return True


def filter_by_price(minimum=None, maximum=None):
    """Find records inside an inclusive price range. Unreadable prices are skipped."""
    if not check_price_range(minimum, maximum):
        raise ValueError("limits must be 0 or more, and minimum cannot exceed maximum")
    matches = []
    for record in load_properties():
        price = parse_number(record["price"])
        if price is not None and price_in_range(price, minimum, maximum):
            matches.append(record)
    return matches


# ----------------------------------------------------- US-4.8 property type filter

def filter_by_type(property_type):
    """Find records of exactly this property type (any letter case)."""
    wanted = normalise(property_type)
    return [r for r in load_properties() if wanted and normalise(r["property_type"]) == wanted]


# ---------------------------------------------- US-4.9 property sorting and comparison

def sort_properties(field="price", descending=False):
    """Return all records sorted by one column. Unreadable numbers go last."""
    if field not in FIELDS:
        raise ValueError(f"cannot sort by '{field}'")
    properties = load_properties()
    if field not in NUMERIC_FIELDS:
        return sorted(properties, key=lambda r: normalise(r[field]), reverse=descending)
    readable = [r for r in properties if parse_number(r[field]) is not None]
    unreadable = [r for r in properties if parse_number(r[field]) is None]
    readable.sort(key=lambda r: parse_number(r[field]), reverse=descending)
    return readable + unreadable


def compare_prices(first, second):
    """
    Compare two prices: 'first' or 'second' is cheaper, or 'equal'.

    The dataset holds weekly rents and sale prices in one column, so a pair made
    of one rent and one sale price is reported as 'not comparable'.
    """
    if (first < RENT_SALE_THRESHOLD) != (second < RENT_SALE_THRESHOLD):
        return "not comparable"
    if first < second:
        return "first"
    if first > second:
        return "second"
    return "equal"


def compare_properties(first_id, second_id):
    """Compare two stored properties. Returns None if either ID is missing."""
    first = get_property(first_id)
    second = get_property(second_id)
    if first is None or second is None:
        return None
    first_price = parse_number(first["price"])
    second_price = parse_number(second["price"])
    if first_price is None or second_price is None:
        cheaper = "not comparable"
    else:
        cheaper = compare_prices(first_price, second_price)
    return {
        "first": first,
        "second": second,
        "differences": [
            field for field in FIELDS[1:]
            if normalise(first[field]) != normalise(second[field])
        ],
        "cheaper": cheaper,
    }
