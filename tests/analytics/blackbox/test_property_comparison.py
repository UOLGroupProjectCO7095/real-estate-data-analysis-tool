
"""Black-box tests for US-03 property price comparison."""

from src.analytics.property_comparison import (
    compare_property_prices,
    display_property_comparison,
    validate_property_selection,
)


def test_compares_selected_properties():
    properties = [
        {
            "property_id": "PROP1001",
            "property_type": "apartment",
            "location": "London",
            "price": "450000",
            "listing_type": "Sale",
        },
        {
            "property_id": "PROP1002",
            "property_type": "house",
            "location": "Manchester",
            "price": "320000",
            "listing_type": "Sale",
        },
        {
            "property_id": "PROP1003",
            "property_type": "studio",
            "location": "Bristol",
            "price": "160000",
            "listing_type": "Sale",
        },
    ]

    result = compare_property_prices(
        properties,
        ["PROP1001", "PROP1002", "PROP1003"],
    )

    assert result["highest"]["property_id"] == "PROP1001"
    assert result["lowest"]["property_id"] == "PROP1003"
    assert result["difference"] == 290000


def test_compares_only_selected_properties():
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
        {
            "property_id": "PROP1003",
            "price": "160000",
            "listing_type": "Sale",
        },
    ]

    result = compare_property_prices(properties, ["PROP1001", "PROP1002"])

    assert len(result["properties"]) == 2
    assert result["difference"] == 130000


def test_compares_rental_properties_separately():
    properties = [
        {
            "property_id": "RENT001",
            "price": "1500",
            "listing_type": "Rental",
        },
        {
            "property_id": "RENT002",
            "price": "1200",
            "listing_type": "Rental",
        },
    ]

    result = compare_property_prices(
        properties,
        ["RENT001", "RENT002"],
    )

    assert result["listing_type"] == "Rental"
    assert result["difference"] == 300


def test_does_not_compare_sale_and_rental_properties():
    properties = [
        {
            "property_id": "PROP1001",
            "price": "450000",
            "listing_type": "Sale",
        },
        {
            "property_id": "RENT001",
            "price": "1500",
            "listing_type": "Rental",
        },
    ]

    result = compare_property_prices(
        properties,
        ["PROP1001", "RENT001"],
    )

    assert result is None


def test_requires_at_least_two_valid_properties():
    properties = [
        {
            "property_id": "PROP1001",
            "price": "450000",
            "listing_type": "Sale",
        },
    ]

    result = compare_property_prices(properties, ["PROP1001"])

    assert result is None


def test_display_shows_comparison_results(capsys):
    result = {
        "listing_type": "Sale",
        "properties": [
            {
                "property_id": "PROP1001",
                "property_type": "apartment",
                "location": "London",
                "price": 450000,
                "listing_type": "Sale",
            },
            {
                "property_id": "PROP1002",
                "property_type": "house",
                "location": "Manchester",
                "price": 320000,
                "listing_type": "Sale",
            },
        ],
        "highest": {
            "property_id": "PROP1001",
            "price": 450000,
        },
        "lowest": {
            "property_id": "PROP1002",
            "price": 320000,
        },
        "difference": 130000,
    }

    display_property_comparison(result)

    output = capsys.readouterr().out

    assert "Property Price Comparison" in output
    assert "PROP1001" in output
    assert "PROP1002" in output
    assert "£130,000.00" in output

    def test_comparison_continues_with_unknown_id():
        properties = [
            {"property_id": "PROP1", "price": "200000", "listing_type": "Sale"},
            {"property_id": "PROP2", "price": "300000", "listing_type": "Sale"},
        ]

        selected_ids = ["PROP1", "UNKNOWN", "PROP2"]

        warnings = validate_property_selection(properties, selected_ids)
        result = compare_property_prices(properties, selected_ids)

        assert result is not None
        assert len(result["properties"]) == 2
        assert any("UNKNOWN" in warning for warning in warnings)
