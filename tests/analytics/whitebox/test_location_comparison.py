
"""White-box tests for location price comparison (US-05)."""

import pytest
import matplotlib
matplotlib.use("Agg")

from src.analytics.location_comparison import (
    get_available_locations,
    calculate_location_averages,
    display_location_charts,
)
from unittest.mock import patch


def test_get_available_locations_handles_non_dictionary_records():
    properties = [
        {"location": "London"},
        None,
        "invalid record",
        {"location": "Leicester"},
    ]

    assert get_available_locations(properties) == ["Leicester", "London"]


def test_get_available_locations_trims_whitespace():
    properties = [
        {"location": " London "},
        {"location": "Leicester"},
    ]

    assert get_available_locations(properties) == ["Leicester", "London"]


def test_calculation_is_case_insensitive_for_listing_type():
    properties = [
        {"location": "London", "listing_type": "sale", "price": "400000"},
        {"location": "London", "listing_type": "SALE", "price": "600000"},
    ]

    result = calculate_location_averages(properties)

    assert result["London"]["Sale"] == 500000


@pytest.mark.parametrize(
    "invalid_price",
    [None, "", "invalid", "-100", "0", "NaN", "inf", "-inf"],
)
def test_invalid_prices_are_ignored(invalid_price):
    properties = [
        {"location": "London", "listing_type": "Sale", "price": invalid_price},
        {"location": "London", "listing_type": "Sale", "price": "400000"},
    ]

    result = calculate_location_averages(properties)

    assert result["London"]["Sale"] == 400000


def test_unsupported_listing_type_is_ignored():
    properties = [
        {"location": "London", "listing_type": "Other", "price": "400000"},
    ]

    result = calculate_location_averages(properties)

    assert result == {}


def test_empty_properties_returns_empty_dictionary():
    assert calculate_location_averages([]) == {}


def test_duplicate_location_records_are_averaged_together():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "100000"},
        {"location": "London", "listing_type": "Sale", "price": "300000"},
        {"location": "London", "listing_type": "Sale", "price": "500000"},
    ]

    result = calculate_location_averages(properties)

    assert result["London"]["Sale"] == 300000


def test_selected_location_filter_is_case_sensitive():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "400000"},
    ]

    result = calculate_location_averages(properties, ["london"])

    assert result == {}


def test_selected_locations_ignore_empty_values():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "400000"},
    ]

    result = calculate_location_averages(properties, ["London", "", None])

    assert result["London"]["Sale"] == 400000


def test_display_location_charts_creates_two_charts():
    results = {
        "London": {"Sale": 500000, "Rental": 2500},
        "Leicester": {"Sale": 250000, "Rental": 1200},
    }

    with patch("matplotlib.pyplot.show") as mock_show:
        display_location_charts(results)

    assert mock_show.call_count == 2


def test_display_location_charts_skips_missing_listing_type():
    results = {
        "London": {"Sale": 500000, "Rental": None},
        "Leicester": {"Sale": None, "Rental": 1200},
    }

    with patch("matplotlib.pyplot.show") as mock_show:
        display_location_charts(results)

    assert mock_show.call_count == 2


def test_display_location_charts_handles_empty_results(capsys):
    with patch("matplotlib.pyplot.show") as mock_show:
        display_location_charts({})

    assert mock_show.call_count == 0
    assert "No data available" in capsys.readouterr().out
