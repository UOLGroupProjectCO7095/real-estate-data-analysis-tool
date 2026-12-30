
from unittest.mock import patch

from src.analytics import analytical_report


SAMPLE_PROPERTIES = [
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
]


EMPTY_SUMMARY = {
    "Sale": {
        "count": 0,
        "average": None,
        "highest": None,
        "lowest": None,
    },
    "Rental": {
        "count": 0,
        "average": None,
        "highest": None,
        "lowest": None,
    },
}


def create_empty_report():
    """Create a report structure containing no analytics results."""

    return {
        "generated_at": "2026-12-30 12:00:00",
        "average_prices": {
            "Sale": None,
            "Rental": None,
        },
        "price_per_sqm": {
            "Sale": [],
            "Rental": [],
        },
        "price_per_sqm_summary": EMPTY_SUMMARY.copy(),
        "comparison": None,
    }


def test_report_calls_average_price_calculation():
    with patch.object(
        analytical_report,
        "calculate_average_prices",
        return_value={"Sale": 350000, "Rental": None},
    ) as mock_average:

        analytical_report.generate_analytical_report(SAMPLE_PROPERTIES)

    mock_average.assert_called_once_with(SAMPLE_PROPERTIES)


def test_report_calls_price_per_sqm_calculation():
    with patch.object(
        analytical_report,
        "calculate_average_prices",
        return_value={"Sale": 350000, "Rental": None},
    ), patch.object(
        analytical_report,
        "calculate_price_per_sqm",
        return_value={"Sale": [], "Rental": []},
    ) as mock_sqm:

        analytical_report.generate_analytical_report(SAMPLE_PROPERTIES)

    mock_sqm.assert_called_once_with(SAMPLE_PROPERTIES)


def test_report_skips_comparison_without_selected_ids():
    with patch.object(
        analytical_report,
        "calculate_average_prices",
        return_value={"Sale": 350000, "Rental": None},
    ), patch.object(
        analytical_report,
        "compare_property_prices",
    ) as mock_comparison:

        report = analytical_report.generate_analytical_report(
            SAMPLE_PROPERTIES
        )

    mock_comparison.assert_not_called()
    assert report["comparison"] is None


def test_report_calls_comparison_with_selected_ids():
    selected_ids = ["PROP001", "PROP002"]

    with patch.object(
        analytical_report,
        "calculate_average_prices",
        return_value={"Sale": 350000, "Rental": None},
    ), patch.object(
        analytical_report,
        "compare_property_prices",
        return_value={"listing_type": "Sale"},
    ) as mock_comparison:

        report = analytical_report.generate_analytical_report(
            SAMPLE_PROPERTIES,
            selected_ids,
        )

    mock_comparison.assert_called_once_with(
        SAMPLE_PROPERTIES,
        selected_ids,
    )
    assert report["comparison"] == {"listing_type": "Sale"}


def test_report_contains_generation_timestamp():
    report = analytical_report.generate_analytical_report([])

    assert "generated_at" in report
    assert report["generated_at"]


def test_report_calculates_price_per_sqm_summary():
    sample_results = {
        "Sale": [
            {"property_id": "PROP001", "price_per_sqm": 3000.0},
            {"property_id": "PROP002", "price_per_sqm": 3200.0},
        ],
        "Rental": [
            {"property_id": "PROP003", "price_per_sqm": 20.0},
        ],
    }

    summary = analytical_report.calculate_price_per_sqm_summary(
        sample_results
    )

    assert summary["Sale"]["count"] == 2
    assert summary["Sale"]["average"] == 3100.0
    assert summary["Sale"]["highest"] == 3200.0
    assert summary["Sale"]["lowest"] == 3000.0

    assert summary["Rental"]["count"] == 1
    assert summary["Rental"]["average"] == 20.0


def test_text_formatter_returns_string():
    report = create_empty_report()

    result = analytical_report.format_report_text(report)

    assert isinstance(result, str)
    assert "PROPERTY ANALYTICAL REPORT" in result
    assert "PRICE PER SQUARE METRE SUMMARY" in result
    assert "PROPERTY COMPARISON" in result


def test_txt_export_creates_parent_directory(tmp_path):
    report = create_empty_report()

    output_path = tmp_path / "Reports" / "report.txt"

    result = analytical_report.export_report_txt(report, output_path)

    assert result.exists()
    assert result.parent.exists()
    assert "PROPERTY ANALYTICAL REPORT" in result.read_text(
        encoding="utf-8"
    )


def test_csv_export_creates_parent_directory(tmp_path):
    report = create_empty_report()

    output_path = tmp_path / "Reports" / "report.csv"

    result = analytical_report.export_report_csv(report, output_path)

    assert result.exists()
    assert result.parent.exists()

    content = result.read_text(encoding="utf-8-sig")

    assert "Average Property Prices" in content
    assert "Price per Square Metre Summary" in content
    assert "No comparison available" in content
