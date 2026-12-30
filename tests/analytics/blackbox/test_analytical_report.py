
import pytest

from src.analytics.analytical_report import (
    generate_analytical_report,
    format_report_text,
    export_report_txt,
    export_report_csv,
)


@pytest.fixture
def sample_properties():
    return [
        {
            "property_id": "PROP001",
            "property_type": "Apartment",
            "location": "London",
            "listing_type": "Sale",
            "price": "300000",
            "area_sqm": "100",
        },
        {
            "property_id": "PROP002",
            "property_type": "House",
            "location": "London",
            "listing_type": "Sale",
            "price": "400000",
            "area_sqm": "125",
        },
        {
            "property_id": "PROP003",
            "property_type": "Apartment",
            "location": "Manchester",
            "listing_type": "Rental",
            "price": "1000",
            "area_sqm": "50",
        },
        {
            "property_id": "PROP004",
            "property_type": "House",
            "location": "Manchester",
            "listing_type": "Rental",
            "price": "1200",
            "area_sqm": "60",
        },
    ]


def test_generate_report_with_valid_data(sample_properties):
    report = generate_analytical_report(sample_properties)

    assert report["average_prices"]["Sale"] == 350000
    assert report["average_prices"]["Rental"] == 1100
    assert report["comparison"] is None


def test_report_separates_sale_and_rental_prices(sample_properties):
    report = generate_analytical_report(sample_properties)

    assert report["average_prices"]["Sale"] == 350000
    assert report["average_prices"]["Rental"] == 1100
    assert report["average_prices"]["Sale"] != report["average_prices"]["Rental"]


def test_report_includes_price_per_sqm(sample_properties):
    report = generate_analytical_report(sample_properties)

    assert len(report["price_per_sqm"]["Sale"]) == 2
    assert len(report["price_per_sqm"]["Rental"]) == 2

    assert report["price_per_sqm"]["Sale"][0]["price_per_sqm"] == 3000
    assert report["price_per_sqm"]["Rental"][0]["price_per_sqm"] == 20


def test_report_includes_property_comparison(sample_properties):
    report = generate_analytical_report(
        sample_properties,
        ["PROP001", "PROP002"],
    )

    comparison = report["comparison"]

    assert comparison is not None
    assert comparison["listing_type"] == "Sale"
    assert comparison["highest"]["property_id"] == "PROP002"
    assert comparison["lowest"]["property_id"] == "PROP001"
    assert comparison["difference"] == 100000


def test_report_handles_missing_area_data():
    properties = [
        {
            "property_id": "PROP001",
            "listing_type": "Sale",
            "price": "300000",
        }
    ]

    report = generate_analytical_report(properties)

    assert report["average_prices"]["Sale"] == 300000
    assert report["price_per_sqm"]["Sale"] == []
    assert report["price_per_sqm"]["Rental"] == []


def test_report_handles_invalid_prices():
    properties = [
        {
            "property_id": "PROP001",
            "listing_type": "Sale",
            "price": "invalid",
            "area_sqm": "100",
        },
        {
            "property_id": "PROP002",
            "listing_type": "Rental",
            "price": "",
            "area_sqm": "50",
        },
    ]

    report = generate_analytical_report(properties)

    assert report["average_prices"]["Sale"] is None
    assert report["average_prices"]["Rental"] is None
    assert report["price_per_sqm"]["Sale"] == []
    assert report["price_per_sqm"]["Rental"] == []


def test_report_handles_empty_dataset():
    report = generate_analytical_report([])

    assert report["average_prices"]["Sale"] is None
    assert report["average_prices"]["Rental"] is None
    assert report["price_per_sqm"]["Sale"] == []
    assert report["price_per_sqm"]["Rental"] == []
    assert report["comparison"] is None


def test_text_report_contains_headings_and_descriptions(sample_properties):
    report = generate_analytical_report(sample_properties)
    text = format_report_text(report)

    assert "PROPERTY ANALYTICAL REPORT" in text
    assert "AVERAGE PROPERTY PRICES" in text
    assert "PRICE PER SQUARE METRE" in text
    assert "PROPERTY COMPARISON" in text
    assert "Sale:" in text
    assert "Rental:" in text


def test_text_report_handles_unavailable_comparison():
    report = generate_analytical_report([])
    text = format_report_text(report)

    assert "No property comparison results available." in text


def test_export_report_txt(sample_properties, tmp_path):
    report = generate_analytical_report(sample_properties)
    output_path = tmp_path / "analytical_report.txt"

    result = export_report_txt(report, output_path)

    assert result.exists()
    assert result == output_path
    assert "PROPERTY ANALYTICAL REPORT" in result.read_text(encoding="utf-8")


def test_export_report_csv(sample_properties, tmp_path):
    report = generate_analytical_report(sample_properties)
    output_path = tmp_path / "analytical_report.csv"

    result = export_report_csv(report, output_path)

    assert result.exists()
    content = result.read_text(encoding="utf-8-sig")

    assert "Average Property Prices" in content
    assert "Price per Square Metre" in content
    assert "Sale" in content
    assert "Rental" in content


def test_csv_export_handles_missing_comparison(tmp_path):
    report = generate_analytical_report([])
    output_path = tmp_path / "empty_report.csv"

    export_report_csv(report, output_path)

    content = output_path.read_text(encoding="utf-8-sig")

    assert "No comparison available" in content

