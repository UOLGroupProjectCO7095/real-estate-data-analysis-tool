
"""Black-box tests for location price comparison (US-05)."""

from src.analytics.location_comparison import (
    get_available_locations,
    calculate_location_averages,
run_location_comparison,
)
from unittest.mock import patch


def test_get_available_locations_returns_unique_sorted_locations():
    properties = [
        {"location": "London"},
        {"location": "Manchester"},
        {"location": "London"},
        {"location": "Leicester"},
    ]

    result = get_available_locations(properties)

    assert result == ["Leicester", "London", "Manchester"]


def test_get_available_locations_ignores_missing_locations():
    properties = [
        {"location": "London"},
        {"location": ""},
        {"location": None},
        {},
    ]

    result = get_available_locations(properties)

    assert result == ["London"]


def test_calculate_location_averages_separates_sale_and_rental():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "400000"},
        {"location": "London", "listing_type": "Sale", "price": "600000"},
        {"location": "London", "listing_type": "Rental", "price": "2000"},
        {"location": "London", "listing_type": "Rental", "price": "3000"},
    ]

    result = calculate_location_averages(properties)

    assert result["London"]["Sale"] == 500000
    assert result["London"]["Rental"] == 2500


def test_calculate_location_averages_handles_multiple_locations():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "400000"},
        {"location": "Manchester", "listing_type": "Sale", "price": "200000"},
    ]

    result = calculate_location_averages(properties)

    assert result["London"]["Sale"] == 400000
    assert result["Manchester"]["Sale"] == 200000


def test_calculate_location_averages_ignores_invalid_prices():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "400000"},
        {"location": "London", "listing_type": "Sale", "price": "invalid"},
        {"location": "London", "listing_type": "Sale", "price": "-100"},
    ]

    result = calculate_location_averages(properties)

    assert result["London"]["Sale"] == 400000


def test_calculate_location_averages_returns_none_when_type_missing():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "400000"},
    ]

    result = calculate_location_averages(properties)

    assert result["London"]["Sale"] == 400000
    assert result["London"]["Rental"] is None


def test_calculate_location_averages_filters_selected_locations():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "400000"},
        {"location": "Leicester", "listing_type": "Sale", "price": "250000"},
    ]

    result = calculate_location_averages(properties, ["London"])

    assert list(result.keys()) == ["London"]
    assert result["London"]["Sale"] == 400000


def test_calculate_location_averages_ignores_missing_locations():
    properties = [
        {"location": "", "listing_type": "Sale", "price": "400000"},
        {"listing_type": "Sale", "price": "200000"},
    ]

    result = calculate_location_averages(properties)

    assert result == {}


def test_display_location_comparison(capsys):
    from src.analytics.location_comparison import display_location_comparison

    results = {
        "London": {"Sale": 500000, "Rental": 2500},
        "Leicester": {"Sale": 250000, "Rental": None},
    }

    display_location_comparison(results)

    output = capsys.readouterr().out

    assert "London" in output
    assert "Leicester" in output
    assert "£500,000.00" in output
    assert "£2,500.00" in output
    assert "N/A" in output
    assert "weekly rent" in output


def test_run_location_comparison_with_valid_selection(tmp_path):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n"
        "P1,Central London,400000,Sale\n"
        "P2,Central London,2000,Rental\n"
        "P3,Central Leicester,250000,Sale\n"
        "P4,Central Leicester,1200,Rental\n",
        encoding="utf-8",
    )

    with patch(
        "builtins.input",
        return_value="Central London | Central Leicester",
    ), patch(
        "src.analytics.location_comparison.display_location_charts",
    ):
        result = run_location_comparison(csv_file)

    assert result["Central London"]["Sale"] == 400000
    assert result["Central Leicester"]["Sale"] == 250000


def test_run_location_comparison_rejects_unknown_location(tmp_path):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n"
        "P1,London,400000,Sale\n"
        "P2,Leicester,250000,Sale\n",
        encoding="utf-8",
    )

    with patch(
        "builtins.input",
        return_value="London | Unknown",
    ):
        result = run_location_comparison(csv_file)

    assert result == {}


def test_run_location_comparison_requires_two_locations(tmp_path):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n"
        "P1,London,400000,Sale\n"
        "P2,Leicester,250000,Sale\n",
        encoding="utf-8",
    )

    with patch(
        "builtins.input",
        return_value="London",
    ):
        result = run_location_comparison(csv_file)

    assert result == {}
