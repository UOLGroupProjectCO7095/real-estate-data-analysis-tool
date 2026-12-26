"""Investment opportunity identification (US-06)."""

import math
from collections import defaultdict

from src.analytics.average_price import _parse_valid_price
from src.analytics.rental_yield import calculate_gross_rental_yield


def get_comparable_investment_groups(records):
    """
    Group Sale and Rental listings by exact location, property type,
    and accommodation category.

    Only groups containing both Sale and Rental listings are returned.
    """

    groups = defaultdict(
        lambda: {
            "Sale": [],
            "Rental": [],
        }
    )

    for record in records:
        if not isinstance(record, dict):
            continue

        location = str(record.get("location") or "").strip()
        property_type = str(record.get("property_type") or "").strip().casefold()
        category = str(record.get("category") or "").strip().casefold()

        listing_type = str(
            record.get("listing_type") or ""
        ).strip().casefold()

        if not location or not property_type or not category:
            continue

        if listing_type not in {"sale", "rental"}:
            continue

        matching_key = (location, property_type, category)

        if listing_type == "sale":
            groups[matching_key]["Sale"].append(record)
        else:
            groups[matching_key]["Rental"].append(record)

    results = {}

    for key, listings in groups.items():
        if listings["Sale"] and listings["Rental"]:
            results[key] = listings

    return results


def calculate_investment_metrics(groups):
    """
    Calculate average sale price, average weekly rent and estimated
    gross rental yield for each comparable investment group.
    """

    results = {}

    for key, listings in groups.items():
        sale_prices = []
        rental_prices = []

        for record in listings["Sale"]:
            price = _parse_valid_price(record.get("price"))
            if price is not None:
                sale_prices.append(price)

        for record in listings["Rental"]:
            price = _parse_valid_price(record.get("price"))
            if price is not None:
                rental_prices.append(price)

        if not sale_prices or not rental_prices:
            continue

        average_sale_price = sum(sale_prices) / len(sale_prices)
        average_weekly_rent = sum(rental_prices) / len(rental_prices)

        estimated_yield = calculate_gross_rental_yield(
            average_sale_price,
            average_weekly_rent,
        )

        if estimated_yield is None:
            continue

        results[key] = {
            "location": key[0],
            "property_type": key[1],
            "category": key[2],
            "average_sale_price": average_sale_price,
            "average_weekly_rent": average_weekly_rent,
            "estimated_gross_rental_yield": estimated_yield,
            "sale_listing_count": len(sale_prices),
            "rental_listing_count": len(rental_prices),
        }

    return results


def identify_investment_opportunities(
    metrics,
    maximum_purchase_price,
    minimum_yield,
):
    """
    Identify investment opportunities that meet the investor's criteria.

    The maximum purchase price is applied to the average sale price
    of each comparable group.
    """

    try:
        maximum_purchase_price = float(maximum_purchase_price)
        minimum_yield = float(minimum_yield)
    except (TypeError, ValueError):
        raise ValueError("Investment criteria must be valid numbers.")

    if not math.isfinite(maximum_purchase_price) or maximum_purchase_price <= 0:
        raise ValueError(
            "Maximum purchase price must be a finite number greater than zero."
        )

    if not math.isfinite(minimum_yield) or minimum_yield < 0:
        raise ValueError("Minimum rental yield must be a finite non-negative number.")

    opportunities = []

    for metric in metrics.values():
        average_sale_price = metric["average_sale_price"]
        estimated_yield = metric["estimated_gross_rental_yield"]

        if (
            average_sale_price <= maximum_purchase_price
            and estimated_yield >= minimum_yield
        ):
            opportunity = metric.copy()

            opportunity["reasons"] = [
                (
                    f"Average sale price (£{average_sale_price:,.2f}) "
                    f"is within your maximum budget."
                ),
                (
                    f"Estimated gross rental yield "
                    f"({estimated_yield:.2f}%) meets your minimum "
                    f"requirement of {minimum_yield:.2f}%."
                ),
            ]

            opportunities.append(opportunity)

    return sorted(
        opportunities,
        key=lambda item: item["estimated_gross_rental_yield"],
        reverse=True,
    )


def display_investment_opportunities(
    opportunities,
    comparable_data_available=True,
):
    """Display qualifying investment opportunities."""

    print("\n" + "=" * 75)
    print("             INVESTMENT OPPORTUNITIES (US-06)")
    print("=" * 75)

    if not opportunities:
        if not comparable_data_available:
            print(
                "Insufficient comparable data to identify investment "
                "opportunities."
            )
            print(
                "Matching Sale and Rental listings are required "
                "to estimate rental yields."
            )
        else:
            print(
                "No investment opportunities match your selected criteria."
            )

        print("=" * 75)
        return

    for index, opportunity in enumerate(opportunities, start=1):
        print(f"\nOpportunity #{index}")
        print("-" * 75)

        print(f"Location: {opportunity['location']}")
        print(f"Property Type: {opportunity['property_type']}")
        print(f"Category: {opportunity['category']}")

        print(
            f"Average Sale Price: "
            f"£{opportunity['average_sale_price']:,.2f}"
        )

        print(
            f"Average Weekly Rent: "
            f"£{opportunity['average_weekly_rent']:,.2f}"
        )

        print(
            f"Estimated Gross Rental Yield: "
            f"{opportunity['estimated_gross_rental_yield']:.2f}%"
        )

        print(
            f"Comparable Sale Listings: "
            f"{opportunity['sale_listing_count']}"
        )

        print(
            f"Comparable Rental Listings: "
            f"{opportunity['rental_listing_count']}"
        )

        print("\nWhy this opportunity qualifies:")

        for reason in opportunity["reasons"]:
            print(f"- {reason}")

    print("\n" + "=" * 75)
    print(f"Total investment opportunities found: {len(opportunities)}")
    print("=" * 75)
    print(
        "Note: Yields are estimates based on comparable listings, "
        "not guaranteed investment returns."
    )


def load_investment_data():
    """Load processed property records from the CSV dataset."""

    import csv
    from pathlib import Path

    data_file = Path("Data/processed_properties.csv")

    if not data_file.exists():
        raise FileNotFoundError(f"Dataset not found: {data_file}")

    with data_file.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def run_investment_opportunities():
    """Run the investment opportunity identification workflow."""

    print("\n" + "=" * 65)
    print("       INVESTMENT OPPORTUNITY IDENTIFICATION (US-06)")
    print("=" * 65)

    try:
        maximum_purchase_price = float(
            input("Enter maximum purchase price (£): ").replace(",", "")
        )

        minimum_yield = float(
            input("Enter minimum gross rental yield (%): ")
        )

        records = load_investment_data()

        groups = get_comparable_investment_groups(records)
        metrics = calculate_investment_metrics(groups)

        opportunities = identify_investment_opportunities(
            metrics,
            maximum_purchase_price,
            minimum_yield,
        )

        display_investment_opportunities(
            opportunities,
            comparable_data_available=bool(metrics),
        )

        return opportunities

    except ValueError as error:
        print(f"\nInvalid investment criteria: {error}")

    except FileNotFoundError as error:
        print(f"\n{error}")

    return []