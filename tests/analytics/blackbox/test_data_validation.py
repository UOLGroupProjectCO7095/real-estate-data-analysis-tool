
import pytest

from src.analytics.data_validation import (
    validate_property_record,
    validate_property_records,
)


def valid_property():
    return {
        "property_id": "TEST001",
        "price": 250000,
        "listing_type": "Sale",
        "area_sqm": 100,
    }


def test_valid_property_is_accepted():
    result = validate_property_record(valid_property())

    assert result["is_valid"] is True
    assert result["reasons"] == []
    assert result["area_issues"] == []


@pytest.mark.parametrize(
    "price, expected_reason",
    [
        (None, "Missing price"),
        ("", "Missing price"),
        ("abc", "Invalid price"),
        (float("nan"), "Invalid price"),
        (float("inf"), "Invalid price"),
        (0, "Zero or negative price"),
        (-100, "Zero or negative price"),
    ],
)
def test_invalid_price_is_rejected(price, expected_reason):
    property_record = valid_property()
    property_record["price"] = price

    result = validate_property_record(property_record)

    assert result["is_valid"] is False
    assert expected_reason in result["reasons"]


@pytest.mark.parametrize(
    "listing_type",
    ["", None, "Rent", "Purchase", 123],
)
def test_invalid_listing_type_is_rejected(listing_type):
    property_record = valid_property()
    property_record["listing_type"] = listing_type

    result = validate_property_record(property_record)

    assert result["is_valid"] is False
    assert "Invalid listing type" in result["reasons"]


@pytest.mark.parametrize(
    "area, expected_issue",
    [
        (None, "Missing floor area"),
        ("", "Missing floor area"),
        ("abc", "Invalid floor area"),
        (float("nan"), "Invalid floor area"),
        (float("inf"), "Invalid floor area"),
        (0, "Zero or negative floor area"),
        (-50, "Zero or negative floor area"),
    ],
)
def test_invalid_floor_area_is_reported_without_rejecting_property(
    area, expected_issue
):
    property_record = valid_property()
    property_record["area_sqm"] = area

    result = validate_property_record(property_record)

    assert result["is_valid"] is True
    assert result["area_valid"] is False
    assert expected_issue in result["area_issues"]


def test_non_dictionary_record_is_rejected():
    result = validate_property_record("invalid record")

    assert result["is_valid"] is False
    assert "Invalid property record" in result["reasons"]


def test_validate_property_records_separates_valid_and_rejected():
    properties = [
        valid_property(),
        {
            "property_id": "TEST002",
            "price": -100,
            "listing_type": "Sale",
            "area_sqm": 80,
        },
        {
            "property_id": "TEST003",
            "price": 150000,
            "listing_type": "Rental",
            "area_sqm": None,
        },
    ]

    result = validate_property_records(properties)

    assert len(result["valid_records"]) == 2
    assert len(result["rejected_records"]) == 1
    assert result["summary"]["total_records"] == 3
    assert result["summary"]["valid_records"] == 2
    assert result["summary"]["rejected_records"] == 1


def test_validation_summary_counts_area_issues_separately():
    properties = [
        valid_property(),
        {
            "property_id": "TEST002",
            "price": 150000,
            "listing_type": "Sale",
            "area_sqm": None,
        },
    ]

    result = validate_property_records(properties)
    summary = result["summary"]

    assert summary["rejected_records"] == 0
    assert summary["area_issues"]["Missing floor area"] == 1
    assert summary["rejection_reasons"]["Missing price"] == 0


def test_empty_property_list():
    result = validate_property_records([])

    assert result["valid_records"] == []
    assert result["rejected_records"] == []
    assert result["summary"]["total_records"] == 0


def test_non_list_input_is_handled():
    result = validate_property_records(None)

    assert result["valid_records"] == []
    assert result["rejected_records"] == []
    assert result["summary"]["total_records"] == 0
