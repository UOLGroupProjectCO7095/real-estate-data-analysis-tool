
"""Property market data visualisation (US-07).

Generates separate average sale price and weekly rental price
charts across all available locations in the processed dataset.
"""

from src.analytics.average_price import (
    PROCESSED_PROPERTIES_FILE,
    load_processed_properties,
)
from src.analytics.location_comparison import (
    calculate_location_averages,
    display_location_comparison,
    display_location_charts,
)


def run_market_visualisation(csv_path=PROCESSED_PROPERTIES_FILE):
    """Load processed properties and visualise market prices by location."""

    print("\nPROPERTY MARKET DATA VISUALISATION (US-07)")
    print("=" * 60)

    properties = load_processed_properties(csv_path)

    if not properties:
        import csv

        with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:
            total_records = sum(1 for _ in csv.DictReader(file))

        if total_records == 0:
            print("No property data available for visualisation.")
        else:
            print("No valid market price data available for visualisation.")

        return {}

    results = calculate_location_averages(properties)

    if not results:
        print("No valid market price data available for visualisation.")
        return {}

    display_location_comparison(
        results,
        title="PROPERTY MARKET DATA SUMMARY (US-07)"
    )
    display_location_charts(results)

    return results
