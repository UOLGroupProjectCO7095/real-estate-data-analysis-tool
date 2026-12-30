
"""Analytical report generation (US-08).

Collects existing analytics results and exports them as TXT or CSV reports.
"""

import csv
from datetime import datetime
from pathlib import Path

from src.analytics.average_price import (
    PROCESSED_PROPERTIES_FILE,
    load_processed_properties,
    calculate_average_prices,
)

from src.analytics.price_per_sqm import calculate_price_per_sqm

from src.analytics.property_comparison import (
    compare_property_prices,
)


def calculate_price_per_sqm_summary(price_per_sqm):
    """Calculate summary statistics for price per square metre."""

    summary = {}

    for listing_type, records in price_per_sqm.items():
        values = [
            record["price_per_sqm"]
            for record in records
            if record.get("price_per_sqm") is not None
        ]

        if not values:
            summary[listing_type] = {
                "count": 0,
                "average": None,
                "highest": None,
                "lowest": None,
            }
            continue

        summary[listing_type] = {
            "count": len(values),
            "average": sum(values) / len(values),
            "highest": max(values),
            "lowest": min(values),
        }

    return summary


def generate_analytical_report(properties, selected_property_ids=None):
    """Collect analytics results into a structured report."""

    average_prices = calculate_average_prices(properties)
    price_per_sqm = calculate_price_per_sqm(properties)
    price_per_sqm_summary = calculate_price_per_sqm_summary(price_per_sqm)

    comparison = None

    if selected_property_ids:
        comparison = compare_property_prices(
            properties,
            selected_property_ids,
        )

    return {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "average_prices": average_prices,
        "price_per_sqm": price_per_sqm,
        "comparison": comparison,
        "price_per_sqm_summary": price_per_sqm_summary,
    }


def format_report_text(report):
    """Format analytical results as a readable text report."""

    lines = [
        "PROPERTY ANALYTICAL REPORT",
        "=" * 60,
        f"Generated: {report['generated_at']}",
        "",
        "1. AVERAGE PROPERTY PRICES",
        "-" * 60,
    ]

    averages = report["average_prices"]

    for listing_type in ("Sale", "Rental"):
        average = averages.get(listing_type)

        if average is None:
            value = "No valid data available"
        else:
            value = f"£{average:,.2f}"
            if listing_type == "Rental":
                value += " per week"

        lines.append(f"{listing_type}: {value}")

    lines.extend([
        "",
        "2. PRICE PER SQUARE METRE",
        "-" * 60,
    ])

    sqm_results = report["price_per_sqm"]

    for listing_type in ("Sale", "Rental"):
        records = sqm_results.get(listing_type, [])

        lines.append(f"\n{listing_type}:")

        if not records:
            lines.append("No valid area measurements available.")
            continue

        unit = "per sqm" if listing_type == "Sale" else "per sqm per week"

        for record in records:
            lines.append(
                f"{record['property_id']}: "
                f"£{record['price_per_sqm']:,.2f} {unit}"
            )

    lines.extend([
        "",
        "PRICE PER SQUARE METRE SUMMARY",
        "-" * 60,
    ])

    summary = report["price_per_sqm_summary"]

    for listing_type in ("Sale", "Rental"):
        stats = summary.get(listing_type, {})

        lines.append(f"\n{listing_type}:")

        if stats.get("count", 0) == 0:
            lines.append("No valid measurements available.")
            continue

        lines.append(f"Properties analysed: {stats['count']}")
        lines.append(f"Average: £{stats['average']:,.2f}")
        lines.append(f"Highest: £{stats['highest']:,.2f}")
        lines.append(f"Lowest: £{stats['lowest']:,.2f}")

        if listing_type == "Rental":
            lines.append("(All values are per sqm per week.)")
        else:
            lines.append("(All values are per sqm.)")

    lines.extend([
        "",
        "3. PROPERTY COMPARISON",
        "-" * 60,
    ])

    comparison = report["comparison"]

    if comparison is None:
        lines.append("No property comparison results available.")
    else:
        lines.append(f"Listing type: {comparison['listing_type']}")

        for record in comparison["properties"]:
            lines.append(
                f"{record['property_id']} | "
                f"{record['property_type']} | "
                f"{record['location']} | "
                f"£{record['price']:,.2f}"
            )

        lines.extend([
            "",
            f"Highest price: £{comparison['highest']['price']:,.2f}",
            f"Lowest price: £{comparison['lowest']['price']:,.2f}",
            f"Price difference: £{comparison['difference']:,.2f}",
        ])

        if comparison["listing_type"] == "Rental":
            lines.append("Note: Rental prices represent weekly rent.")

    lines.extend([
        "",
        "=" * 60,
        "END OF REPORT",
    ])

    return "\n".join(lines)


def export_report_txt(report, output_path):
    """Export the analytical report as a text file."""

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        file.write(format_report_text(report))

    return output_path


def export_report_csv(report, output_path):
    """Export analytical results as a structured CSV file."""

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8-sig",
    ) as file:
        writer = csv.writer(file)

        writer.writerow([
            "Section",
            "Listing Type",
            "Property ID",
            "Metric",
            "Value",
        ])

        # Average property prices
        for listing_type in ("Sale", "Rental"):
            average = report["average_prices"].get(listing_type)

            writer.writerow([
                "Average Property Prices",
                listing_type,
                "",
                "Average Price",
                f"{average:.2f}" if average is not None else "N/A",
            ])

        # Individual price-per-square-metre results
        for listing_type in ("Sale", "Rental"):
            records = report["price_per_sqm"].get(listing_type, [])

            if not records:
                writer.writerow([
                    "Price per Square Metre",
                    listing_type,
                    "",
                    "Result",
                    "No valid area measurements available",
                ])
                continue

            for record in records:
                writer.writerow([
                    "Price per Square Metre",
                    listing_type,
                    record["property_id"],
                    "Price per Square Metre",
                    f"{record['price_per_sqm']:.2f}",
                ])

        # Price-per-square-metre summary
        for listing_type in ("Sale", "Rental"):
            stats = report["price_per_sqm_summary"].get(
                listing_type, {}
            )

            if stats.get("count", 0) == 0:
                writer.writerow([
                    "Price per Square Metre Summary",
                    listing_type,
                    "",
                    "Result",
                    "No valid measurements available",
                ])
                continue

            writer.writerow([
                "Price per Square Metre Summary",
                listing_type,
                "",
                "Properties Analysed",
                stats["count"],
            ])

            for metric in ("average", "highest", "lowest"):
                writer.writerow([
                    "Price per Square Metre Summary",
                    listing_type,
                    "",
                    metric.capitalize(),
                    f"{stats[metric]:.2f}",
                ])

        # Property comparison
        comparison = report["comparison"]

        if comparison is None:
            writer.writerow([
                "Property Comparison",
                "",
                "",
                "Result",
                "No comparison available",
            ])
        else:
            for record in comparison["properties"]:
                writer.writerow([
                    "Property Comparison",
                    comparison["listing_type"],
                    record["property_id"],
                    "Property Price",
                    f"{record['price']:.2f}",
                ])

            writer.writerow([
                "Property Comparison",
                comparison["listing_type"],
                "",
                "Price Difference",
                f"{comparison['difference']:.2f}",
            ])

    return output_path


def run_analytical_report(csv_path=PROCESSED_PROPERTIES_FILE):
    """Generate and export an analytical report."""

    print("\nANALYTICAL REPORT GENERATION (US-08)")
    print("=" * 60)

    properties = load_processed_properties(csv_path)

    if not properties:
        print("No property data available. Report cannot be generated.")
        return None

    print("\nOptional: compare properties in the report.")
    print("Enter at least two property IDs separated by commas.")
    print("Press Enter to skip property comparison.")

    selection = input("Property IDs: ").strip()

    selected_ids = [
        item.strip()
        for item in selection.split(",")
        if item.strip()
    ] if selection else None

    report = generate_analytical_report(
        properties,
        selected_ids,
    )

    print("\nChoose report format:")
    print("1. Text file (.txt)")
    print("2. CSV file (.csv)")

    choice = input("Enter your choice: ").strip()

    output_directory = Path(csv_path).resolve().parent.parent / "Reports"

    if choice == "1":
        output_path = output_directory / "analytical_report.txt"
        export_report_txt(report, output_path)

    elif choice == "2":
        output_path = output_directory / "analytical_report.csv"
        export_report_csv(report, output_path)

    else:
        print("Invalid export format. Report was not exported.")
        return None

    print(f"\nReport successfully exported to: {output_path}")

    return report
