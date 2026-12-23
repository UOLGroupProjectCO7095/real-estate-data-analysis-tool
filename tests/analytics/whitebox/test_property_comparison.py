
"""White-box tests for US-03 property price comparison."""

from src.analytics.property_comparison import (
    compare_property_prices,
    validate_property_selection,
)


def test_ignores_invalid_property_prices():
    properties = [
        {
            "property_id": "PROP1001",
            "price": "invalid",
            "listing_type": "Sale",
        },
        {
            "property_id": "PROP1002",
            "price": "320000",
            "listing_type": "Sale",
        },
        {
            "property_id": "PROP1003",
            "price": "450000",
            "listing_type": "Sale",
        },
    ]

    result = compare_property_prices(
        properties,
        ["PROP1001", "PROP1002", "PROP1003"],
    )

    assert len(result["properties"]) == 2
    assert result["difference"] == 130000


def test_ignores_unknown_property_ids():
    properties = [
        {
            "property_id": "PROP1001",
            "price": "450000",
            "listing_type": "Sale",
        },
        {
            "property_id": "PROP1002",
            "price": "320000",
            "listing_type": "Sale",
        },
    ]

    result = compare_property_prices(
        properties,
        ["PROP1001", "UNKNOWN", "PROP1002"],
    )

    assert len(result["properties"]) == 2


def test_ignores_non_dictionary_records():
    properties = [
        None,
        "invalid record",
        {
            "property_id": "PROP1001",
            "price": "450000",
            "listing_type": "Sale",
        },
        {
            "property_id": "PROP1002",
            "price": "320000",
            "listing_type": "Sale",
        },
    ]

    result = compare_property_prices(
        properties,
        ["PROP1001", "PROP1002"],
    )

    assert result["difference"] == 130000


def test_duplicate_property_ids_are_not_counted_twice():
    properties = [
        {
            "property_id": "PROP1001",
            "price": "450000",
            "listing_type": "Sale",
        },
        {
            "property_id": "PROP1002",
            "price": "320000",
            "listing_type": "Sale",
        },
    ]

    result = compare_property_prices(
        properties,
        ["PROP1001", "PROP1001", "PROP1002"],
    )

    assert len(result["properties"]) == 2


def test_returns_none_when_selected_properties_have_invalid_prices():
    properties = [
        {
            "property_id": "PROP1001",
            "price": "invalid",
            "listing_type": "Sale",
        },
        {
            "property_id": "PROP1002",
            "price": "",
            "listing_type": "Sale",
        },
    ]

    result = compare_property_prices(
        properties,
        ["PROP1001", "PROP1002"],
    )

    assert result is None


def test_warns_about_unknown_property_ids():
    properties = [
        {"property_id": "PROP1", "price": "200000", "listing_type": "Sale"},
        {"property_id": "PROP2", "price": "300000", "listing_type": "Sale"},
    ]

    warnings = validate_property_selection(
        properties, ["PROP1", "UNKNOWN", "PROP2"]
    )

    assert any("UNKNOWN" in warning for warning in warnings)


def test_warns_about_invalid_property_prices():
    properties = [
        {"property_id": "PROP1", "price": "invalid", "listing_type": "Sale"},
        {"property_id": "PROP2", "price": "300000", "listing_type": "Sale"},
    ]

    warnings = validate_property_selection(
        properties, ["PROP1", "PROP2"]
    )

    assert any("invalid property price" in warning for warning in warnings)


def test_warns_about_mixed_listing_types():
    properties = [
        {"property_id": "PROP1", "price": "200000", "listing_type": "Sale"},
        {"property_id": "PROP2", "price": "1000", "listing_type": "Rental"},
    ]

    warnings = validate_property_selection(
        properties, ["PROP1", "PROP2"]
    )

    assert any("cannot be compared together" in warning for warning in warnings)