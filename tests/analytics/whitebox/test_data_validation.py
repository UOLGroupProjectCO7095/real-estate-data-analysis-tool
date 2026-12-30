
import pytest

from src.analytics.data_validation import (
    _positive_number_status,
    validate_property_record,
)


@pytest.mark.parametrize(
    "value, expected",
    [
        (100, "valid"),
        (100.50, "valid"),
        ("250000", "valid"),
        (" 100 ", "valid"),
        (None, "missing"),
        ("", "missing"),
        ("   ", "missing"),
        ("abc", "invalid"),
        (float("nan"), "invalid"),
        (float("inf"), "invalid"),
        (True, "invalid"),
        (False, "invalid"),
        (0, "non_positive"),
        (-100, "non_positive"),
    ],
)
def test_positive_number_status(value, expected):
    assert _positive_number_status(value) == expected


def test_price_and_area_are_validated_independently():
    property_record = {
        "property_id": "TEST001",
        "price": 200000,
        "listing_type": "Sale",
        "area_sqm": "invalid",
    }

    result = validate_property_record(property_record)

    assert result["price_valid"] is True
    assert result["listing_type_valid"] is True
    assert result["area_valid"] is False
    assert result["is_valid"] is True


def test_invalid_price_does_not_affect_area_validation():
    property_record = {
        "property_id": "TEST002",
        "price": "invalid",
        "listing_type": "Sale",
        "area_sqm": 100,
    }

    result = validate_property_record(property_record)

    assert result["price_valid"] is False
    assert result["area_valid"] is True
    assert result["is_valid"] is False


def test_listing_type_validation_is_case_sensitive():
    property_record = {
        "property_id": "TEST003",
        "price": 200000,
        "listing_type": "sale",
        "area_sqm": 100,
    }

    result = validate_property_record(property_record)

    assert result["listing_type_valid"] is False
    assert "Invalid listing type" in result["reasons"]


def test_listing_type_allows_surrounding_whitespace():
    property_record = {
        "property_id": "TEST004",
        "price": 200000,
        "listing_type": " Sale ",
        "area_sqm": 100,
    }

    result = validate_property_record(property_record)

    assert result["listing_type_valid"] is True


def test_multiple_invalid_fields_are_reported():
    property_record = {
        "property_id": "TEST005",
        "price": -100,
        "listing_type": "Unknown",
        "area_sqm": 0,
    }

    result = validate_property_record(property_record)

    assert result["is_valid"] is False
    assert "Zero or negative price" in result["reasons"]
    assert "Invalid listing type" in result["reasons"]
    assert "Zero or negative floor area" in result["area_issues"]
