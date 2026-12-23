
"""Price per square metre calculations for property records.

Sale prices and rental prices are kept separate because rental prices
represent weekly rent rather than property purchase prices.
"""

import math

from src.analytics.average_price import (
    PROCESSED_PROPERTIES_FILE,
    LISTING_TYPES,
    load_processed_properties,
)


def _parse_positive_number(value):
    """Return a positive finite number, or None if the value is invalid."""
    if value is None or isinstance(value, bool):
        return None

    try:
        number = float(str(value).strip().replace(",", ""))
    except (TypeError, ValueError):
        return None

    if not math.isfinite(number) or number <= 0:
        return None

    return number


def calculate_price_per_sqm(properties):
    """Calculate price per square metre for valid property records.

    Records must contain a valid price, area_sqm and listing_type.
    Invalid or missing values are ignored.
    """
    results = {listing_type: [] for listing_type in LISTING_TYPES}

    for property_record in properties:
        if not isinstance(property_record, dict):
            continue

        listing_type = str(
            property_record.get("listing_type") or ""
        ).strip().casefold()

        matching_type = next(
            (
                item for item in LISTING_TYPES
                if item.casefold() == listing_type
            ),
            None,
        )

        if matching_type is None:
            continue

        price = _parse_positive_number(property_record.get("price"))
        area = _parse_positive_number(property_record.get("area_sqm"))

        if price is None or area is None:
            continue

        results[matching_type].append(
            {
                "property_id": property_record.get(
                    "property_id", "Unknown"
                ),
                "price_per_sqm": price / area,
            }
        )

    return results


def display_price_per_sqm(results):
    """Display price per square metre for valid property records."""

    print("Property Price per Square Metre")
    print("--------------------------------")

    for listing_type in LISTING_TYPES:
        records = results.get(listing_type, [])

        print(f"\n{listing_type}:")

        if not records:
            print("No valid area measurements available.")
            continue

        # Rental prices represent weekly rent.
        unit = (
            "per sqm per week"
            if listing_type == "Rental"
            else "per sqm"
        )

        for record in records:
            property_id = record["property_id"]
            price_per_sqm = record["price_per_sqm"]

            print(
                f"{property_id}: £{price_per_sqm:,.2f} {unit}"
            )


def run_price_per_sqm_analysis(csv_path=PROCESSED_PROPERTIES_FILE):
    """Load property data, calculate and display price per square metre."""
    properties = load_processed_properties(csv_path)

    results = calculate_price_per_sqm(properties)

    display_price_per_sqm(results)

    return results
