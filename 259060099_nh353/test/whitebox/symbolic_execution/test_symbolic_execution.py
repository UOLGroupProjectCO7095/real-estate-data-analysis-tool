"""
Symbolic execution test suite for the Analytics module.

These tests document symbolic inputs, path predicates and concrete witnesses
for selected decision paths in US-01 to US-09.

Important:
- This is a manually derived symbolic-path test suite.
- pytest executes concrete witness values; it is not an automated symbolic
  execution engine and does not prove all paths are feasible or covered.
- Path predicates below are derived from the current implementation.
"""

import math

import pytest

from src.analytics.average_price import (
    _parse_valid_price,
    calculate_average_prices,
)
from src.analytics.data_validation import (
    _positive_number_status,
    validate_property_record,
)
from src.analytics.investment_opportunities import (
    identify_investment_opportunities,
)
from src.analytics.location_comparison import (
    calculate_location_averages,
)
from src.analytics.price_per_sqm import _parse_positive_number
from src.analytics.property_comparison import compare_property_prices
from src.analytics.rental_yield import calculate_gross_rental_yield


# ---------------------------------------------------------------------------
# US-01: Average property prices — symbolic price parsing
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("symbolic_value", "expected"),
    [
        # Path P1: value is None -> immediate rejection.
        (None, None),
        # Path P2: value is a bool -> immediate rejection.
        (True, None),
        # Path P3: conversion raises TypeError/ValueError.
        ("not-a-price", None),
        # Path P4: conversion succeeds and finite(price) and price <= 0.
        ("0", None),
        ("-25", None),
        # Path P5: conversion succeeds and not finite(price).
        ("nan", None),
        ("inf", None),
        # Path P6: conversion succeeds, finite(price), price > 0.
        ("£1,250", 1250.0),
    ],
)
def test_symbolic_average_price_parser_paths(symbolic_value, expected):
    """Witnesses for each decision path in _parse_valid_price."""
    assert _parse_valid_price(symbolic_value) == expected


def test_symbolic_average_price_listing_type_paths():
    """
    Symbolic path predicates:
      T1: record is not dict -> continue.
      T2: record is dict and listing type does not match Sale/Rental -> continue.
      T3: matching type and invalid price -> no append.
      T4: matching type and valid price -> append.
    """
    records = [
        None,
        {"listing_type": "Other", "price": "100"},
        {"listing_type": "Sale", "price": "invalid"},
        {"listing_type": "Sale", "price": "100"},
        {"listing_type": "Rental", "price": "20"},
    ]

    result = calculate_average_prices(records)

    assert result == {"Sale": 100.0, "Rental": 20.0}


# ---------------------------------------------------------------------------
# US-02: Price per square metre — symbolic numeric validation
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("value", "expected"),
    [
        # P1: None or bool.
        (None, None),
        (False, None),
        # P2: conversion fails.
        ("unknown", None),
        # P3: finite conversion, but number <= 0.
        ("0", None),
        ("-1", None),
        # P4: non-finite number.
        ("nan", None),
        ("inf", None),
        # P5: positive finite number.
        ("2,500", 2500.0),
    ],
)
def test_symbolic_price_per_sqm_number_paths(value, expected):
    """Concrete witnesses for _parse_positive_number path predicates."""
    assert _parse_positive_number(value) == expected


def test_symbolic_price_per_sqm_requires_valid_type_price_and_area():
    """
    Symbolic path predicates:
      T1: non-dict record -> continue.
      T2: unsupported listing type -> continue.
      T3: supported type but invalid price -> continue.
      T4: valid price but invalid area -> continue.
      T5: supported type, positive finite price and area -> append.
    """
    records = [
        "not a record",
        {"listing_type": "Other", "price": "100", "area_sqm": "10"},
        {"listing_type": "Sale", "price": "bad", "area_sqm": "10"},
        {"listing_type": "Sale", "price": "100", "area_sqm": "0"},
        {"listing_type": "Sale", "price": "100", "area_sqm": "10"},
    ]

    from src.analytics.price_per_sqm import calculate_price_per_sqm

    result = calculate_price_per_sqm(records)

    assert result["Sale"] == [
        {"property_id": "Unknown", "price_per_sqm": 10.0}
    ]
    assert result["Rental"] == []


# ---------------------------------------------------------------------------
# US-03: Property comparison — symbolic selection paths
# ---------------------------------------------------------------------------

@pytest.fixture
def symbolic_comparison_properties():
    return [
        {
            "property_id": "S1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "100000",
        },
        {
            "property_id": "S2",
            "property_type": "House",
            "location": "Nottingham",
            "listing_type": "Sale",
            "price": "150000",
        },
        {
            "property_id": "R1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Rental",
            "price": "200",
        },
        {
            "property_id": "X1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Unknown",
            "price": "100",
        },
    ]


def test_symbolic_property_comparison_fewer_than_two_valid_properties(
    symbolic_comparison_properties,
):
    """
    Path predicate: number of selected valid properties < 2.
    Witnesses include an unknown ID and a single valid ID.
    """
    assert compare_property_prices(
        symbolic_comparison_properties, ["MISSING", "S1"]
    ) is None


def test_symbolic_property_comparison_mixed_listing_types(
    symbolic_comparison_properties,
):
    """
    Path predicate: number of valid properties >= 2 and number of distinct
    listing types != 1.
    """
    assert compare_property_prices(
        symbolic_comparison_properties, ["S1", "R1"]
    ) is None


def test_symbolic_property_comparison_successful_sale_path(
    symbolic_comparison_properties,
):
    """
    Path predicate: at least two selected records, valid IDs, supported
    listing types, valid prices, and exactly one distinct listing type.
    """
    result = compare_property_prices(
        symbolic_comparison_properties, ["S1", "S2"]
    )

    assert result is not None
    assert result["listing_type"] == "Sale"
    assert result["highest"]["property_id"] == "S2"
    assert result["lowest"]["property_id"] == "S1"
    assert result["difference"] == 50000.0


# ---------------------------------------------------------------------------
# US-04: Gross rental yield — symbolic numeric paths
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("purchase_price", "weekly_rent", "expected"),
    [
        # P1: conversion fails.
        ("invalid", 100, None),
        # P2: purchase_price <= 0.
        (0, 100, None),
        (-100, 100, None),
        # P3: weekly_rent < 0.
        (100000, -1, None),
        # P4: purchase_price > 0 and weekly_rent >= 0.
        (100000, 200, 10.4),
        (100000, 0, 0.0),
    ],
)
def test_symbolic_gross_rental_yield_paths(
    purchase_price, weekly_rent, expected
):
    """Concrete witnesses for the yield calculator's current predicates."""
    assert calculate_gross_rental_yield(
        purchase_price, weekly_rent
    ) == expected


# ---------------------------------------------------------------------------
# US-05: Location comparison — symbolic filtering paths
# ---------------------------------------------------------------------------

def test_symbolic_location_comparison_selected_and_unselected_paths():
    """
    Path predicates:
      T1: selected_locations is None -> include every non-empty location.
      T2: selection supplied and location is not selected -> skip.
      T3: selected location with unsupported listing type -> skip.
      T4: selected location with invalid price -> skip.
      T5: selected location with valid type and price -> append.
    """
    records = [
        {"location": "Leicester", "listing_type": "Sale", "price": "100"},
        {"location": "Leicester", "listing_type": "Other", "price": "100"},
        {"location": "Leicester", "listing_type": "Rental", "price": "bad"},
        {"location": "Nottingham", "listing_type": "Sale", "price": "200"},
        {"location": "", "listing_type": "Sale", "price": "300"},
    ]

    selected_result = calculate_location_averages(
        records, ["Leicester"]
    )
    all_result = calculate_location_averages(records)

    assert selected_result == {
        "Leicester": {"Sale": 100.0, "Rental": None}
    }
    assert all_result["Nottingham"]["Sale"] == 200.0


# ---------------------------------------------------------------------------
# US-06: Investment opportunities — symbolic criteria paths
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("maximum_price", "minimum_yield", "message"),
    [
        ("invalid", 5, "valid numbers"),
        (0, 5, "greater than zero"),
        (-1, 5, "greater than zero"),
        (100000, -1, "non-negative"),
        (math.inf, 5, "finite number"),
        (100000, math.nan, "finite non-negative"),
    ],
)
def test_symbolic_investment_criteria_rejection_paths(
    maximum_price, minimum_yield, message
):
    """Witnesses for conversion and numeric-bound validation branches."""
    with pytest.raises(ValueError, match=message):
        identify_investment_opportunities(
            {}, maximum_price, minimum_yield
        )


def test_symbolic_investment_opportunity_both_predicates_true():
    """
    Path predicate:
      average_sale_price <= maximum_purchase_price
      AND estimated_yield >= minimum_yield.
    """
    metrics = {
        ("Leicester", "flat", "one-bed"): {
            "location": "Leicester",
            "property_type": "flat",
            "category": "one-bed",
            "average_sale_price": 100000.0,
            "average_weekly_rent": 200.0,
            "estimated_gross_rental_yield": 10.4,
            "sale_listing_count": 2,
            "rental_listing_count": 2,
        }
    }

    result = identify_investment_opportunities(metrics, 100000, 10.4)

    assert len(result) == 1
    assert result[0]["location"] == "Leicester"


def test_symbolic_investment_opportunity_each_filter_rejects():
    """
    Witnesses for the two false outcomes of the combined eligibility
    condition: price over budget, and yield below threshold.
    """
    base = {
        "location": "Leicester",
        "property_type": "flat",
        "category": "one-bed",
        "average_weekly_rent": 200.0,
        "sale_listing_count": 1,
        "rental_listing_count": 1,
    }

    over_budget = {
        ("A",): {
            **base,
            "average_sale_price": 120000.0,
            "estimated_gross_rental_yield": 12.0,
        }
    }
    below_yield = {
        ("B",): {
            **base,
            "average_sale_price": 90000.0,
            "estimated_gross_rental_yield": 4.0,
        }
    }

    assert identify_investment_opportunities(
        over_budget, 100000, 5
    ) == []
    assert identify_investment_opportunities(
        below_yield, 100000, 5
    ) == []


# ---------------------------------------------------------------------------
# US-09: Data validation — symbolic status and record validity paths
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, "missing"),
        ("   ", "missing"),
        (True, "invalid"),
        ("abc", "invalid"),
        ("nan", "invalid"),
        ("0", "non_positive"),
        ("-2", "non_positive"),
        ("12.5", "valid"),
    ],
)
def test_symbolic_positive_number_status_paths(value, expected):
    assert _positive_number_status(value) == expected


def test_symbolic_validation_record_non_dictionary_path():
    result = validate_property_record(["not", "a", "dict"])

    assert result["is_valid"] is False
    assert result["reasons"] == ["Invalid property record"]


def test_symbolic_validation_record_validity_and_area_independent():
    """
    The record-validity predicate depends on valid price AND valid listing
    type. Area validity is reported separately and does not invalidate a
    record that has a valid price and listing type.
    """
    valid_without_area = validate_property_record(
        {"price": "100000", "listing_type": "Sale"}
    )
    invalid_price = validate_property_record(
        {"price": "0", "listing_type": "Sale", "area_sqm": "50"}
    )
    invalid_type = validate_property_record(
        {"price": "100000", "listing_type": "Other", "area_sqm": "50"}
    )

    assert valid_without_area["is_valid"] is True
    assert valid_without_area["area_valid"] is False
    assert invalid_price["is_valid"] is False
    assert invalid_type["is_valid"] is False
