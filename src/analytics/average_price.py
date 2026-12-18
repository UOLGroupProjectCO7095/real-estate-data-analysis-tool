"""Average property price calculations for processed property records.

Sale prices and rental prices are reported separately because the project's
processed dataset stores sale prices and weekly rents in the same ``price``
column. Combining those values would produce a misleading average.
"""

import csv
import math
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
PROCESSED_PROPERTIES_FILE = PROJECT_ROOT / "Data" / "processed_properties.csv"
REQUIRED_FIELDS = {"price", "listing_type"}
LISTING_TYPES = ("Sale", "Rental")


def load_processed_properties(csv_path=PROCESSED_PROPERTIES_FILE):
    """Load processed property records from the existing project CSV file.

    Args:
        csv_path: Optional path override, primarily useful for testing.

    Returns:
        A list of property dictionaries.

    Raises:
        FileNotFoundError: If the processed properties CSV does not exist.
        ValueError: If the CSV does not contain the required columns.
    """
    with open(csv_path, "r", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)
        fields = set(reader.fieldnames or [])
        missing_fields = REQUIRED_FIELDS - fields
        if missing_fields:
            missing = ", ".join(sorted(missing_fields))
            raise ValueError(f"Processed properties CSV is missing columns: {missing}")
        return list(reader)


def _parse_valid_price(value):
    """Return a positive finite price as a float, or None if it is invalid."""
    if value is None or isinstance(value, bool):
        return None

    try:
        price = float(str(value).strip().replace("£", "").replace(",", ""))
    except (TypeError, ValueError):
        return None

    if not math.isfinite(price) or price <= 0:
        return None
    return price


def calculate_average_prices(properties):
    """Calculate separate average prices for Sale and Rental listings.

    Invalid prices and records with an unknown listing type are ignored.
    The result contains both listing types; a value is None when no valid
    prices are available for that type.

    Args:
        properties: Iterable of property dictionaries with ``price`` and
            ``listing_type`` fields.

    Returns:
        Dictionary containing the average Sale price and average Rental price.
    """
    prices_by_type = {listing_type: [] for listing_type in LISTING_TYPES}

    for property_record in properties:
        if not isinstance(property_record, dict):
            continue

        listing_type = str(property_record.get("listing_type") or "").strip().casefold()
        matching_type = next(
            (item for item in LISTING_TYPES if item.casefold() == listing_type),
            None,
        )
        if matching_type is None:
            continue

        price = _parse_valid_price(property_record.get("price"))
        if price is not None:
            prices_by_type[matching_type].append(price)

    averages = {}
    for listing_type, prices in prices_by_type.items():
        averages[listing_type] = sum(prices) / len(prices) if prices else None
    return averages


def display_average_prices(averages):
    """Print the calculated average Sale price and average weekly rent."""
    print("Average Property Prices")
    print("-----------------------")

    for listing_type in LISTING_TYPES:
        average = averages.get(listing_type)
        if average is None:
            message = "No valid prices available"
        else:
            message = f"£{average:,.2f}"
            if listing_type == "Rental":
                message += " per week (average rent)"
        print(f"{listing_type}: {message}")


def run_average_price_analysis(csv_path=PROCESSED_PROPERTIES_FILE):
    """Load the existing processed dataset, calculate and display averages."""
    properties = load_processed_properties(csv_path)
    averages = calculate_average_prices(properties)
    display_average_prices(averages)
    return averages
