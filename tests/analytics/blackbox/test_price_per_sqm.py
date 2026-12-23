"""Black-box tests for price per square metre calculations."""

from src.analytics.price_per_sqm import (
    calculate_price_per_sqm,
    display_price_per_sqm,
)


def test_calculates_price_per_sqm_for_sale_property():
    properties = [{
        "property_id": "PROP1",
        "price": "200000",
        "area_sqm": "100",
        "listing_type": "Sale",
    }]

    result = calculate_price_per_sqm(properties)

    assert result["Sale"][0]["price_per_sqm"] == 2000.0


def test_calculates_price_per_sqm_for_rental_property():
    properties = [{
        "property_id": "PROP2",
        "price": "1000",
        "area_sqm": "50",
        "listing_type": "Rental",
    }]

    result = calculate_price_per_sqm(properties)

    assert result["Rental"][0]["price_per_sqm"] == 20.0


def test_keeps_sale_and_rental_results_separate():
    properties = [
        {"price": "200000", "area_sqm": "100", "listing_type": "Sale"},
        {"price": "1000", "area_sqm": "50", "listing_type": "Rental"},
    ]

    result = calculate_price_per_sqm(properties)

    assert len(result["Sale"]) == 1
    assert len(result["Rental"]) == 1


def test_ignores_missing_area():
    properties = [{"price": "200000", "listing_type": "Sale"}]

    result = calculate_price_per_sqm(properties)

    assert result["Sale"] == []


def test_ignores_invalid_area():
    properties = [{
        "price": "200000",
        "area_sqm": "invalid",
        "listing_type": "Sale",
    }]

    result = calculate_price_per_sqm(properties)

    assert result["Sale"] == []


def test_ignores_zero_or_negative_area():
    properties = [
        {"price": "200000", "area_sqm": "0", "listing_type": "Sale"},
        {"price": "200000", "area_sqm": "-50", "listing_type": "Sale"},
    ]

    result = calculate_price_per_sqm(properties)

    assert result["Sale"] == []

def test_displays_sale_price_per_sqm(capsys):
    results = {
        "Sale": [{"property_id": "PROP1", "price_per_sqm": 2000.0}],
        "Rental": [],
    }

    display_price_per_sqm(results)

    output = capsys.readouterr().out

    assert "£2,000.00 per sqm" in output


def test_displays_rental_price_per_sqm_per_week(capsys):
    results = {
        "Sale": [],
        "Rental": [{"property_id": "PROP2", "price_per_sqm": 20.0}],
    }

    display_price_per_sqm(results)

    output = capsys.readouterr().out

    assert "£20.00 per sqm per week" in output
