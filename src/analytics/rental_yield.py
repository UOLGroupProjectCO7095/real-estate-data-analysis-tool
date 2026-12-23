
"""Gross rental yield calculation (US-04)."""

import csv
from pathlib import Path


DATA_FILE = Path("Data/processed_properties.csv")


def calculate_gross_rental_yield(purchase_price, weekly_rent):
    """
    Calculate gross rental yield using annualised weekly rental income.

    Formula:
        (Weekly Rent * 52 / Purchase Price) * 100
    """

    try:
        purchase_price = float(purchase_price)
        weekly_rent = float(weekly_rent)
    except (TypeError, ValueError):
        return None

    if purchase_price <= 0 or weekly_rent < 0:
        return None

    annual_rent = weekly_rent * 52
    return (annual_rent / purchase_price) * 100


def load_property_data():
    """Load processed property records from the CSV file."""

    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    with DATA_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def get_rental_yield_records(records):
    """
    Match sale and rental records using the same property ID.

    Only properties with both a valid purchase price and weekly rent
    are included in the results.
    """

    properties = {}

    for record in records:
        property_id = (record.get("property_id") or "").strip()
        listing_type = (record.get("listing_type") or "").strip().lower()

        if not property_id:
            continue

        properties.setdefault(property_id, {})

        if listing_type == "sale":
            properties[property_id]["sale"] = record
        elif listing_type == "rental":
            properties[property_id]["rental"] = record

    results = []

    for property_id, listings in properties.items():
        if "sale" not in listings or "rental" not in listings:
            continue

        sale = listings["sale"]
        rental = listings["rental"]

        purchase_price = sale.get("price")
        weekly_rent = rental.get("price")

        yield_percentage = calculate_gross_rental_yield(
            purchase_price,
            weekly_rent,
        )

        if yield_percentage is None:
            continue

        results.append({
            "property_id": property_id,
            "purchase_price": float(purchase_price),
            "weekly_rent": float(weekly_rent),
            "gross_rental_yield": yield_percentage,
        })

    return results


def run_rental_yield_analysis():
    """Run and display gross rental yield analysis."""

    records = load_property_data()
    results = get_rental_yield_records(records)

    print("\n" + "=" * 65)
    print("             GROSS RENTAL YIELD ANALYSIS (US-04)")
    print("=" * 65)

    if not results:
        print("No properties have both Sale and Rental listings.")
        print(
            "Gross rental yield cannot be calculated "
            "from the current dataset."
        )
        return

    for result in results:
        print(f"\nProperty ID: {result['property_id']}")
        print(f"Purchase Price: £{result['purchase_price']:,.2f}")
        print(f"Weekly Rent: £{result['weekly_rent']:,.2f}")
        print(
            f"Gross Rental Yield: "
            f"{result['gross_rental_yield']:.2f}%"
        )

    print("\n" + "=" * 65)
    print(f"Properties analysed: {len(results)}")
    print("=" * 65)
