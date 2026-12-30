
"""Property price comparison across locations (US-05)."""

from collections import defaultdict

from src.analytics.average_price import (
    LISTING_TYPES,
    PROCESSED_PROPERTIES_FILE,
    _parse_valid_price,
    load_processed_properties,
)


def get_available_locations(properties):
    """Return sorted, unique, non-empty locations."""
    locations = {
        str(record.get("location") or "").strip()
        for record in properties
        if isinstance(record, dict)
        and str(record.get("location") or "").strip()
    }
    return sorted(locations, key=str.casefold)


def calculate_location_averages(properties, selected_locations=None):
    """Calculate separate average sale and rental prices by location.

    Invalid prices, missing locations and unsupported listing types
    are ignored. Rental prices remain weekly rents.
    """
    selected = None

    if selected_locations is not None:
        selected = {
            str(location).strip()
            for location in selected_locations
            if location is not None and str(location).strip()
        }

    prices_by_location = defaultdict(
        lambda: {listing_type: [] for listing_type in LISTING_TYPES}
    )

    for record in properties:
        if not isinstance(record, dict):
            continue

        location = str(record.get("location") or "").strip()
        if not location or (selected is not None and location not in selected):
            continue

        listing_type = str(record.get("listing_type") or "").strip().casefold()
        matching_type = next(
            (
                item for item in LISTING_TYPES
                if item.casefold() == listing_type
            ),
            None,
        )

        if matching_type is None:
            continue

        price = _parse_valid_price(record.get("price"))
        if price is not None:
            prices_by_location[location][matching_type].append(price)

    results = {}

    for location in sorted(prices_by_location, key=str.casefold):
        results[location] = {}

        for listing_type in LISTING_TYPES:
            prices = prices_by_location[location][listing_type]
            results[location][listing_type] = (
                sum(prices) / len(prices) if prices else None
            )

    return results


def display_location_comparison(results, title="PROPERTY PRICE COMPARISON BY LOCATION (US-05)"):
    """Display average sale and rental prices for each location."""

    if not results:
        print("\nNo valid location data available for comparison.")
        return

    print(f"\n{title}")
    print("=" * 85)
    print(
        f"{'Location':<30}"
        f"{'Average Sale Price':>25}"
        f"{'Average Weekly Rent':>25}"
    )
    print("-" * 85)

    for location, averages in results.items():
        sale_average = averages.get("Sale")
        rental_average = averages.get("Rental")

        sale_display = (
            f"£{sale_average:,.2f}"
            if sale_average is not None
            else "N/A"
        )

        rental_display = (
            f"£{rental_average:,.2f}"
            if rental_average is not None
            else "N/A"
        )

        print(
            f"{location:<30}"
            f"{sale_display:>25}"
            f"{rental_display:>25}"
        )

    print("=" * 85)
    print("Note: Rental prices represent weekly rent.")


def display_location_charts(results):
    """Display separate bar charts for sale and rental averages."""

    import matplotlib.pyplot as plt

    if not results:
        print("No data available to generate charts.")
        return

    for listing_type in LISTING_TYPES:
        locations = []
        averages = []

        for location, values in results.items():
            average = values.get(listing_type)

            if average is not None:
                locations.append(location)
                averages.append(average)

        if not averages:
            print(f"No valid {listing_type} prices available for chart.")
            continue

        figure_width = max(9, len(locations) * 1.2)

        plt.figure(figsize=(figure_width, 6))
        plt.bar(locations, averages)

        title = (
            "Average Sale Prices by Location"
            if listing_type == "Sale"
            else "Average Weekly Rental Prices by Location"
        )

        plt.title(title)
        plt.xlabel("Location")
        plt.ylabel(
            "Average Sale Price (£)"
            if listing_type == "Sale"
            else "Average Weekly Rent (£)"
        )

        plt.xticks(rotation=45, ha="right")
        plt.ticklabel_format(axis="y", style="plain")
        plt.tight_layout()
        plt.show()


def run_location_comparison(csv_path=PROCESSED_PROPERTIES_FILE):
    """Run the complete location price comparison analysis."""

    properties = load_processed_properties(csv_path)

    locations = get_available_locations(properties)

    if not locations:
        print("No locations are available for comparison.")
        return {}

    print("\nPROPERTY PRICE COMPARISON ACROSS LOCATIONS (US-05)")
    print("=" * 60)
    print("Available locations:")

    for index, location in enumerate(locations, start=1):
        print(f"{index}. {location}")

    selection = input(
        "\nEnter at least two locations separated by | : "
    )

    selected_locations = [
        location.strip()
        for location in selection.split("|")
        if location.strip()
    ]

    # Remove duplicates while preserving selection order.
    selected_locations = list(dict.fromkeys(selected_locations))

    if len(selected_locations) < 2:
        print("Please select at least two locations.")
        return {}

    available = set(locations)
    unknown = [
        location
        for location in selected_locations
        if location not in available
    ]

    if unknown:
        print("\nUnknown locations:")
        for location in unknown:
            print(f"- {location}")
        return {}

    results = calculate_location_averages(
        properties,
        selected_locations,
    )

    if not results:
        print("No valid prices found for the selected locations.")
        return {}

    display_location_comparison(results)
    display_location_charts(results)

    return results
