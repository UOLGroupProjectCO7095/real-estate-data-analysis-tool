
import pytest

from src.analytics.average_price import calculate_average_prices
from src.analytics.data_validation import validate_property_record
from src.analytics.investment_opportunities import (
    identify_investment_opportunities,
)
from src.analytics.price_per_sqm import calculate_price_per_sqm
from src.analytics.property_comparison import compare_property_prices
from src.analytics.rental_yield import calculate_gross_rental_yield

import src.analytics.analytical_report as analytical_report
import src.analytics.location_comparison as location_comparison


# ============================================================
# US-01: Average Property Prices
# ============================================================

@pytest.mark.parametrize(
    "price, expected",
    [
        ("-0.01", None),
        ("0", None),
        ("0.01", 0.01),
    ],
)
def test_average_price_boundary_values(price, expected):
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": price,
        }
    ]

    result = calculate_average_prices(properties)

    assert result["Sale"] == expected


# ============================================================
# US-02: Price per Square Metre
# ============================================================

@pytest.mark.parametrize(
    "price, expected_count",
    [
        ("-0.01", 0),
        ("0", 0),
        ("0.01", 1),
    ],
)
def test_price_per_sqm_price_boundary_values(price, expected_count):
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": price,
            "area_sqm": "100",
        }
    ]

    result = calculate_price_per_sqm(properties)

    assert len(result["Sale"]) == expected_count


@pytest.mark.parametrize(
    "area, expected_count",
    [
        ("-0.01", 0),
        ("0", 0),
        ("0.01", 1),
    ],
)
def test_price_per_sqm_area_boundary_values(area, expected_count):
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": area,
        }
    ]

    result = calculate_price_per_sqm(properties)

    assert len(result["Sale"]) == expected_count


# ============================================================
# US-03: Property Comparison
# ============================================================

@pytest.mark.parametrize(
    "properties, property_ids, expected_valid",
    [
        (
            [
                {
                    "property_id": "P1",
                    "listing_type": "Sale",
                    "price": "200000",
                }
            ],
            ["P1"],
            False,
        ),
        (
            [
                {
                    "property_id": "P1",
                    "listing_type": "Sale",
                    "price": "200000",
                },
                {
                    "property_id": "P2",
                    "listing_type": "Sale",
                    "price": "250000",
                },
            ],
            ["P1", "P2"],
            True,
        ),
    ],
)
def test_property_comparison_minimum_property_boundary(
    properties, property_ids, expected_valid
):
    result = compare_property_prices(properties, property_ids)

    assert (result is not None) is expected_valid


# ============================================================
# US-04: Gross Rental Yield
# ============================================================

@pytest.mark.parametrize(
    "purchase_price, expected",
    [
        (-0.01, None),
        (0, None),
        (0.01, pytest.approx(520_000_000.0)),
    ],
)
def test_rental_yield_purchase_price_boundary(purchase_price, expected):
    result = calculate_gross_rental_yield(purchase_price, 1000)

    assert result == expected


@pytest.mark.parametrize(
    "weekly_rent, expected",
    [
        (-0.01, None),
        (0, 0.0),
        (0.01, pytest.approx(0.00026)),
    ],
)
def test_rental_yield_weekly_rent_boundary(weekly_rent, expected):
    result = calculate_gross_rental_yield(200000, weekly_rent)

    assert result == expected


# ============================================================
# US-05: Location Comparison
# ============================================================

@pytest.mark.parametrize(
    "selection, expected_result_count",
    [
        ("Leicester", 0),
        ("Leicester | London", 2),
    ],
)
def test_location_comparison_minimum_locations_boundary(
    monkeypatch, selection, expected_result_count
):
    properties = [
        {
            "property_id": "P1",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P2",
            "location": "London",
            "listing_type": "Sale",
            "price": "300000",
        },
    ]

    monkeypatch.setattr(
        location_comparison,
        "load_processed_properties",
        lambda csv_path: properties,
    )
    monkeypatch.setattr(
        "builtins.input",
        lambda _: selection,
    )
    monkeypatch.setattr(
        location_comparison,
        "display_location_comparison",
        lambda results: None,
    )
    monkeypatch.setattr(
        location_comparison,
        "display_location_charts",
        lambda results: None,
    )

    result = location_comparison.run_location_comparison()

    assert len(result) == expected_result_count


# ============================================================
# US-06: Investment Opportunities
# ============================================================

@pytest.mark.parametrize(
    "maximum_price, minimum_yield, expected_count",
    [
        (200000, 5.2, 1),
        (199999, 5.2, 0),
        (200000, 5.21, 0),
    ],
)
def test_investment_opportunity_threshold_boundaries(
    maximum_price, minimum_yield, expected_count
):
    metrics = {
        ("Leicester", "Flat", "Residential"): {
            "location": "Leicester",
            "property_type": "Flat",
            "category": "Residential",
            "average_sale_price": 200000,
            "average_weekly_rent": 200,
            "estimated_gross_rental_yield": 5.2,
            "sale_listing_count": 2,
            "rental_listing_count": 2,
        }
    }

    result = identify_investment_opportunities(
        metrics,
        maximum_price,
        minimum_yield,
    )

    assert len(result) == expected_count


# ============================================================
# US-08: Analytical Report
# ============================================================

@pytest.mark.parametrize(
    "properties, expected_report",
    [
        ([], False),
        (
            [
                {
                    "property_id": "P1",
                    "property_type": "Flat",
                    "location": "Leicester",
                    "listing_type": "Sale",
                    "price": "200000",
                    "area_sqm": "80",
                }
            ],
            True,
        ),
    ],
)
def test_analytical_report_property_count_boundary(
    monkeypatch, properties, expected_report
):
    monkeypatch.setattr(
        analytical_report,
        "load_processed_properties",
        lambda csv_path: properties,
    )

    if expected_report:
        inputs = iter(["", "1"])

        monkeypatch.setattr(
            "builtins.input",
            lambda _: next(inputs),
        )
        monkeypatch.setattr(
            analytical_report,
            "export_report_txt",
            lambda report, output_path: output_path,
        )

    result = analytical_report.run_analytical_report()

    if expected_report:
        assert result is not None
        assert "average_prices" in result
    else:
        assert result is None


# ============================================================
# US-09: Analytics Data Validation
# ============================================================

@pytest.mark.parametrize(
    "price, expected_valid",
    [
        ("-0.01", False),
        ("0", False),
        ("0.01", True),
    ],
)
def test_data_validation_price_boundary_values(price, expected_valid):
    record = {
        "property_id": "P1",
        "listing_type": "Sale",
        "price": price,
        "area_sqm": "80",
    }

    result = validate_property_record(record)

    assert result["price_valid"] is expected_valid
    assert result["is_valid"] is expected_valid


@pytest.mark.parametrize(
    "area, expected_area_valid",
    [
        ("-0.01", False),
        ("0", False),
        ("0.01", True),
    ],
)
def test_data_validation_area_boundary_values(area, expected_area_valid):
    record = {
        "property_id": "P1",
        "listing_type": "Sale",
        "price": "200000",
        "area_sqm": area,
    }

    result = validate_property_record(record)

    assert result["area_valid"] is expected_area_valid
    # Invalid area does not invalidate an otherwise valid property.
    assert result["is_valid"] is True
