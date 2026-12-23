"""White-box tests for price per square metre calculations."""

from src.analytics.price_per_sqm import (
    calculate_price_per_sqm,
    display_price_per_sqm,
)


def test_ignores_invalid_property_prices():
    properties = [
        {"price": "invalid", "area_sqm": "100", "listing_type": "Sale"},
        {"price": "-200000", "area_sqm": "100", "listing_type": "Sale"},
    ]

    result = calculate_price_per_sqm(properties)

    assert result["Sale"] == []


def test_ignores_unknown_listing_type():
    properties = [{
        "price": "200000",
        "area_sqm": "100",
        "listing_type": "Commercial",
    }]

    result = calculate_price_per_sqm(properties)

    assert result["Sale"] == []
    assert result["Rental"] == []


def test_ignores_non_dictionary_records():
    properties = [
        None,
        "invalid record",
        {
            "price": "200000",
            "area_sqm": "100",
            "listing_type": "Sale",
        },
    ]

    result = calculate_price_per_sqm(properties)

    assert len(result["Sale"]) == 1


def test_handles_empty_input():
    result = calculate_price_per_sqm([])

    assert result == {"Sale": [], "Rental": []}


def test_displays_weekly_unit_for_rental_records(capsys):
    results = {
        "Sale": [],
        "Rental": [
            {"property_id": "PROP2", "price_per_sqm": 20.0}
        ],
    }

    display_price_per_sqm(results)

    output = capsys.readouterr().out

    assert "Rental:" in output
    assert "per sqm per week" in output


def test_displays_missing_measurement_message(capsys):
    results = {"Sale": [], "Rental": []}

    display_price_per_sqm(results)

    output = capsys.readouterr().out

    assert output.count("No valid area measurements available.") == 2
