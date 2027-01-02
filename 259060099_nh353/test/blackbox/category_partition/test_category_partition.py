
import pytest

import src.analytics.analytical_report as analytical_report
import src.analytics.investment_opportunities as investment_opportunities
import src.analytics.location_comparison as location_comparison
import src.analytics.market_visualisation as market_visualisation

from src.analytics.average_price import calculate_average_prices
from src.analytics.data_validation import validate_property_record
from src.analytics.price_per_sqm import calculate_price_per_sqm
from src.analytics.property_comparison import compare_property_prices
from src.analytics.rental_yield import (
    calculate_gross_rental_yield,
    get_rental_yield_records,
)


# ============================================================
# US-01: Average Property Prices
# ============================================================

@pytest.mark.parametrize(
    "listing_type, price, expected",
    [
        ("Sale", "250000", 250000.0),
        ("Rental", "1200", 1200.0),
        ("Sale", "invalid", None),
        ("Sale", "", None),
        ("Sale", None, None),
        ("Unknown", "250000", None),
    ],
)
def test_average_price_categories(listing_type, price, expected):
    properties = [
        {
            "property_id": "P1",
            "listing_type": listing_type,
            "price": price,
        }
    ]

    result = calculate_average_prices(properties)

    assert result[listing_type] == expected if listing_type in result else expected is None


def test_average_price_handles_mixed_valid_and_invalid_records():
    properties = [
        {"listing_type": "Sale", "price": "200000"},
        {"listing_type": "Sale", "price": "invalid"},
        {"listing_type": "Sale", "price": "300000"},
        {"listing_type": "Rental", "price": "1000"},
    ]

    result = calculate_average_prices(properties)

    assert result["Sale"] == 250000.0
    assert result["Rental"] == 1000.0


# ============================================================
# US-02: Price per Square Metre
# ============================================================

@pytest.mark.parametrize(
    "price, area, expected_count",
    [
        ("200000", "100", 1),
        ("invalid", "100", 0),
        ("200000", "invalid", 0),
        ("", "100", 0),
        ("200000", None, 0),
        ("0", "100", 0),
        ("200000", "0", 0),
    ],
)
def test_price_per_sqm_input_categories(price, area, expected_count):
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": price,
            "area_sqm": area,
        }
    ]

    result = calculate_price_per_sqm(properties)

    assert len(result["Sale"]) == expected_count


def test_price_per_sqm_separates_sale_and_rental():
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "100",
        },
        {
            "property_id": "P2",
            "listing_type": "Rental",
            "price": "1000",
            "area_sqm": "50",
        },
    ]

    result = calculate_price_per_sqm(properties)

    assert result["Sale"][0]["price_per_sqm"] == 2000.0
    assert result["Rental"][0]["price_per_sqm"] == 20.0


# ============================================================
# US-03: Property Comparison
# ============================================================

@pytest.mark.parametrize(
    "properties, property_ids, expected_valid",
    [
        (
            [
                {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
                {"property_id": "P2", "listing_type": "Sale", "price": "250000"},
            ],
            ["P1", "P2"],
            True,
        ),
        (
            [
                {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
            ],
            ["P1"],
            False,
        ),
        (
            [
                {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
                {"property_id": "P2", "listing_type": "Rental", "price": "1000"},
            ],
            ["P1", "P2"],
            False,
        ),
        (
            [
                {"property_id": "P1", "listing_type": "Sale", "price": "invalid"},
                {"property_id": "P2", "listing_type": "Sale", "price": "250000"},
            ],
            ["P1", "P2"],
            False,
        ),
        (
            [
                {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
                {"property_id": "P2", "listing_type": "Sale", "price": "250000"},
            ],
            ["P1", "UNKNOWN"],
            False,
        ),
    ],
)
def test_property_comparison_categories(
    properties, property_ids, expected_valid
):
    result = compare_property_prices(properties, property_ids)

    assert (result is not None) is expected_valid


# ============================================================
# US-04: Gross Rental Yield
# ============================================================

@pytest.mark.parametrize(
    "purchase_price, weekly_rent, expected_valid",
    [
        (200000, 200, True),
        (200000, 0, True),
        (0, 200, False),
        (-200000, 200, False),
        (200000, -200, False),
        ("invalid", 200, False),
        (200000, "invalid", False),
        (None, 200, False),
        (200000, None, False),
    ],
)
def test_rental_yield_input_categories(
    purchase_price, weekly_rent, expected_valid
):
    result = calculate_gross_rental_yield(
        purchase_price,
        weekly_rent,
    )

    assert (result is not None) is expected_valid


def test_rental_yield_matches_sale_and_rental_records():
    records = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P1",
            "listing_type": "Rental",
            "price": "200",
        },
        {
            "property_id": "P2",
            "listing_type": "Sale",
            "price": "250000",
        },
        {
            "property_id": "P3",
            "listing_type": "Rental",
            "price": "150",
        },
    ]

    result = get_rental_yield_records(records)

    assert len(result) == 1
    assert result[0]["property_id"] == "P1"


# ============================================================
# US-05: Location Comparison
# ============================================================

@pytest.mark.parametrize(
    "properties, expected_locations",
    [
        (
            [
                {"location": "Leicester", "listing_type": "Sale", "price": "200000"},
                {"location": "London", "listing_type": "Sale", "price": "300000"},
            ],
            ["Leicester", "London"],
        ),
        (
            [
                {"location": "Leicester", "listing_type": "Sale", "price": "200000"},
                {"location": "Leicester", "listing_type": "Sale", "price": "250000"},
            ],
            ["Leicester"],
        ),
        (
            [
                {"location": "", "listing_type": "Sale", "price": "200000"},
                {"location": None, "listing_type": "Sale", "price": "250000"},
            ],
            [],
        ),
    ],
)
def test_location_comparison_location_categories(
    properties, expected_locations
):
    result = location_comparison.get_available_locations(properties)

    assert result == expected_locations


def test_location_comparison_ignores_invalid_prices_and_listing_types():
    properties = [
        {"location": "Leicester", "listing_type": "Sale", "price": "200000"},
        {"location": "Leicester", "listing_type": "Sale", "price": "invalid"},
        {"location": "London", "listing_type": "Unknown", "price": "300000"},
    ]

    result = location_comparison.calculate_location_averages(properties)

    assert result["Leicester"]["Sale"] == 200000.0
    assert "London" not in result


# ============================================================
# US-06: Investment Opportunities
# ============================================================

def test_investment_groups_require_matching_sale_and_rental_records():
    records = [
        {
            "property_id": "P1",
            "location": "Leicester",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P2",
            "location": "Leicester",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Rental",
            "price": "200",
        },
        {
            "property_id": "P3",
            "location": "London",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Sale",
            "price": "300000",
        },
    ]

    result = investment_opportunities.get_comparable_investment_groups(
        records
    )

    assert len(result) == 1
    assert ("Leicester", "flat", "residential") in result


@pytest.mark.parametrize(
    "maximum_price, minimum_yield, should_raise",
    [
        (200000, 5.0, False),
        (0, 5.0, True),
        (-1000, 5.0, True),
        ("invalid", 5.0, True),
        (200000, -1, True),
        (200000, "invalid", True),
    ],
)
def test_investment_criteria_categories(
    maximum_price, minimum_yield, should_raise
):
    metrics = {}

    if should_raise:
        with pytest.raises(ValueError):
            investment_opportunities.identify_investment_opportunities(
                metrics,
                maximum_price,
                minimum_yield,
            )
    else:
        result = investment_opportunities.identify_investment_opportunities(
            metrics,
            maximum_price,
            minimum_yield,
        )

        assert result == []


# ============================================================
# US-07: Market Visualisation
# ============================================================

def test_market_visualisation_processes_valid_market_data(monkeypatch):
    properties = [
        {
            "property_id": "P1",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
        }
    ]

    expected_results = {
        "Leicester": {
            "Sale": 200000.0,
            "Rental": None,
        }
    }

    monkeypatch.setattr(
        market_visualisation,
        "load_processed_properties",
        lambda csv_path: properties,
    )
    monkeypatch.setattr(
        market_visualisation,
        "calculate_location_averages",
        lambda records: expected_results,
    )
    monkeypatch.setattr(
        market_visualisation,
        "display_location_comparison",
        lambda results, title: None,
    )
    monkeypatch.setattr(
        market_visualisation,
        "display_location_charts",
        lambda results: None,
    )

    result = market_visualisation.run_market_visualisation()

    assert result == expected_results


# ============================================================
# US-08: Analytical Report
# ============================================================

def test_analytical_report_without_property_selection():
    properties = [
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "80",
        }
    ]

    result = analytical_report.generate_analytical_report(properties)

    assert result["average_prices"]["Sale"] == 200000.0
    assert result["comparison"] is None


def test_analytical_report_with_valid_property_selection():
    properties = [
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "80",
        },
        {
            "property_id": "P2",
            "property_type": "House",
            "location": "London",
            "listing_type": "Sale",
            "price": "300000",
            "area_sqm": "100",
        },
    ]

    result = analytical_report.generate_analytical_report(
        properties,
        ["P1", "P2"],
    )

    assert result["comparison"] is not None
    assert len(result["comparison"]["properties"]) == 2


# ============================================================
# US-09: Analytics Data Validation
# ============================================================

@pytest.mark.parametrize(
    "price, listing_type, expected_valid",
    [
        ("200000", "Sale", True),
        ("1200", "Rental", True),
        ("invalid", "Sale", False),
        ("", "Sale", False),
        (None, "Sale", False),
        ("200000", "Unknown", False),
        ("200000", "", False),
        ("200000", None, False),
    ],
)
def test_data_validation_record_categories(
    price, listing_type, expected_valid
):
    record = {
        "property_id": "P1",
        "listing_type": listing_type,
        "price": price,
        "area_sqm": "80",
    }

    result = validate_property_record(record)

    assert result["is_valid"] is expected_valid


@pytest.mark.parametrize(
    "area, expected_area_valid",
    [
        ("80", True),
        ("0", False),
        ("-10", False),
        ("invalid", False),
        ("", False),
        (None, False),
    ],
)
def test_data_validation_area_categories(area, expected_area_valid):
    record = {
        "property_id": "P1",
        "listing_type": "Sale",
        "price": "200000",
        "area_sqm": area,
    }

    result = validate_property_record(record)

    assert result["area_valid"] is expected_area_valid

    # Area problems are reported separately from record validity.
    assert result["is_valid"] is True
