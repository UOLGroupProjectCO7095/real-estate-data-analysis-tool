"""Black-box equivalence-partitioning tests for the Analytics module."""

import pytest

from src.analytics import analytics_menu, market_visualisation
from src.analytics.average_price import calculate_average_prices
from src.analytics.analytical_report import (
    calculate_price_per_sqm_summary,
    generate_analytical_report,
)
from src.analytics.data_validation import (
    validate_property_record,
    validate_property_records,
)
from src.analytics.investment_opportunities import (
    calculate_investment_metrics,
    get_comparable_investment_groups,
    identify_investment_opportunities,
)
from src.analytics.location_comparison import (
    calculate_location_averages,
    get_available_locations,
)
from src.analytics.price_per_sqm import calculate_price_per_sqm
from src.analytics.property_comparison import (
    compare_property_prices,
    validate_property_selection,
)
from src.analytics.rental_yield import (
    calculate_gross_rental_yield,
    get_rental_yield_records,
)



# ====================================================================
# US-01: Average Property Prices
# ====================================================================

def test_average_prices_separates_sale_and_rental():
    properties = [
        {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
        {"property_id": "P2", "listing_type": "Sale", "price": "300000"},
        {"property_id": "P3", "listing_type": "Rental", "price": "1000"},
        {"property_id": "P4", "listing_type": "Rental", "price": "1500"},
    ]

    result = calculate_average_prices(properties)

    assert result["Sale"] == 250000
    assert result["Rental"] == 1250


@pytest.mark.parametrize(
    "price",
    [None, "", "abc", "nan", "inf", "0", "-100"],
)
def test_average_prices_ignores_invalid_price_values(price):
    properties = [
        {"listing_type": "Sale", "price": price},
    ]

    result = calculate_average_prices(properties)

    assert result["Sale"] is None
    assert result["Rental"] is None


def test_average_prices_ignores_unknown_listing_type():
    properties = [
        {"listing_type": "Purchase", "price": "200000"},
    ]

    result = calculate_average_prices(properties)

    assert result == {"Sale": None, "Rental": None}


def test_average_prices_ignores_non_dictionary_records():
    properties = [
        None,
        "invalid record",
        {"listing_type": "Sale", "price": "200000"},
    ]

    result = calculate_average_prices(properties)

    assert result["Sale"] == 200000


def test_average_prices_accepts_case_and_whitespace_variations():
    properties = [
        {"listing_type": " sale ", "price": "200000"},
        {"listing_type": "RENTAL", "price": "1000"},
    ]

    result = calculate_average_prices(properties)

    assert result["Sale"] == 200000
    assert result["Rental"] == 1000


# ====================================================================
# US-02: Price per Square Metre
# ====================================================================

def test_price_per_sqm_calculates_sale_and_rental_separately():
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

    assert result["Sale"][0]["price_per_sqm"] == 2000
    assert result["Rental"][0]["price_per_sqm"] == 20


@pytest.mark.parametrize(
    "value",
    [None, "", "invalid", "nan", "inf", "0", "-10"],
)
def test_price_per_sqm_ignores_invalid_area_classes(value):
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": value,
        }
    ]

    result = calculate_price_per_sqm(properties)

    assert result["Sale"] == []


@pytest.mark.parametrize(
    "value",
    [None, "", "invalid", "nan", "inf", "0", "-100"],
)
def test_price_per_sqm_ignores_invalid_price_classes(value):
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": value,
            "area_sqm": "100",
        }
    ]

    result = calculate_price_per_sqm(properties)

    assert result["Sale"] == []


def test_price_per_sqm_ignores_unknown_listing_type():
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Purchase",
            "price": "200000",
            "area_sqm": "100",
        }
    ]

    result = calculate_price_per_sqm(properties)

    assert result == {"Sale": [], "Rental": []}


def test_price_per_sqm_ignores_non_dictionary_records():
    properties = [
        None,
        "invalid",
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "100",
        },
    ]

    result = calculate_price_per_sqm(properties)

    assert len(result["Sale"]) == 1


# ====================================================================
# US-03: Property Price Comparison
# ====================================================================

def test_property_comparison_accepts_valid_sale_properties():
    properties = [
        {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
        {"property_id": "P2", "listing_type": "Sale", "price": "300000"},
    ]

    result = compare_property_prices(properties, ["P1", "P2"])

    assert result is not None


def test_property_comparison_accepts_valid_rental_properties():
    properties = [
        {"property_id": "P1", "listing_type": "Rental", "price": "1000"},
        {"property_id": "P2", "listing_type": "Rental", "price": "1500"},
    ]

    result = compare_property_prices(properties, ["P1", "P2"])

    assert result is not None


def test_property_comparison_returns_none_for_unknown_ids():
    properties = [
        {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
    ]

    result = compare_property_prices(properties, ["UNKNOWN1", "UNKNOWN2"])

    assert result is None


def test_property_comparison_returns_none_for_mixed_listing_types():
    properties = [
        {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
        {"property_id": "P2", "listing_type": "Rental", "price": "1000"},
    ]

    result = compare_property_prices(properties, ["P1", "P2"])

    assert result is None


def test_property_comparison_returns_none_for_invalid_prices():
    properties = [
        {"property_id": "P1", "listing_type": "Sale", "price": "invalid"},
        {"property_id": "P2", "listing_type": "Sale", "price": "300000"},
    ]

    result = compare_property_prices(properties, ["P1", "P2"])

    assert result is None


def test_property_comparison_requires_two_valid_properties():
    properties = [
        {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
    ]

    result = compare_property_prices(properties, ["P1"])

    assert result is None


def test_property_selection_reports_unknown_ids():
    properties = [
        {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
        {"property_id": "P2", "listing_type": "Sale", "price": "300000"},
    ]

    warnings = validate_property_selection(
        properties,
        ["P1", "P2", "UNKNOWN"],
    )

    assert any("not found" in warning.lower() for warning in warnings)


# ====================================================================
# US-04: Gross Rental Yield
# ====================================================================

def test_rental_yield_calculates_valid_values():
    result = calculate_gross_rental_yield(200000, 1000)

    assert result == pytest.approx(26.0)


@pytest.mark.parametrize(
    "purchase_price,weekly_rent",
    [
        (None, 1000),
        ("invalid", 1000),
        (0, 1000),
        (-100000, 1000),
        (200000, None),
        (200000, "invalid"),
        (200000, -100),
    ],
)
def test_rental_yield_returns_none_for_invalid_input_classes(
    purchase_price,
    weekly_rent,
):
    result = calculate_gross_rental_yield(
        purchase_price,
        weekly_rent,
    )

    assert result is None


def test_rental_yield_matches_sale_and_rental_by_property_id():
    records = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P1",
            "listing_type": "Rental",
            "price": "1000",
        },
    ]

    result = get_rental_yield_records(records)

    assert len(result) == 1
    assert result[0]["property_id"] == "P1"
    assert result[0]["gross_rental_yield"] == pytest.approx(26.0)


def test_rental_yield_excludes_unmatched_property_listings():
    records = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P2",
            "listing_type": "Rental",
            "price": "1000",
        },
    ]

    result = get_rental_yield_records(records)

    assert result == []


# ====================================================================
# US-05: Location Comparison
# ====================================================================

def test_location_comparison_returns_unique_valid_locations():
    properties = [
        {"location": "London"},
        {"location": "Leicester"},
        {"location": "London"},
        {"location": ""},
        {"location": None},
        "invalid",
    ]

    result = get_available_locations(properties)

    assert result == ["Leicester", "London"]


def test_location_comparison_ignores_records_without_locations():
    properties = [
        {"location": None, "listing_type": "Sale", "price": "200000"},
        {"location": "", "listing_type": "Rental", "price": "1000"},
    ]

    result = calculate_location_averages(properties)

    assert result == {}


def test_location_comparison_separates_sale_and_rental_prices():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "200000"},
        {"location": "London", "listing_type": "Rental", "price": "1000"},
    ]

    result = calculate_location_averages(properties)

    assert result["London"]["Sale"] == 200000
    assert result["London"]["Rental"] == 1000


def test_location_comparison_ignores_invalid_prices():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "invalid"},
        {"location": "London", "listing_type": "Sale", "price": "200000"},
    ]

    result = calculate_location_averages(properties)

    assert result["London"]["Sale"] == 200000


def test_location_comparison_ignores_unsupported_listing_types():
    properties = [
        {"location": "London", "listing_type": "Purchase", "price": "200000"},
    ]

    result = calculate_location_averages(properties)

    assert result == {}


def test_location_comparison_filters_selected_locations():
    properties = [
        {"location": "London", "listing_type": "Sale", "price": "200000"},
        {"location": "Leicester", "listing_type": "Sale", "price": "150000"},
    ]

    result = calculate_location_averages(
        properties,
        selected_locations=["London"],
    )

    assert list(result.keys()) == ["London"]


def test_location_comparison_handles_non_dictionary_records():
    properties = [
        None,
        "invalid",
        {"location": "London", "listing_type": "Sale", "price": "200000"},
    ]

    result = calculate_location_averages(properties)

    assert result["London"]["Sale"] == 200000


# ====================================================================
# US-06: Investment Opportunity Identification
# ====================================================================

def test_investment_groups_require_matching_sale_and_rental_records():
    records = [
        {
            "location": "London",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "location": "London",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Rental",
            "price": "1000",
        },
    ]

    result = get_comparable_investment_groups(records)

    assert len(result) == 1


def test_investment_groups_exclude_missing_categories():
    records = [
        {
            "location": "London",
            "property_type": "Flat",
            "category": "",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "location": "London",
            "property_type": "Flat",
            "category": "",
            "listing_type": "Rental",
            "price": "1000",
        },
    ]

    result = get_comparable_investment_groups(records)

    assert result == {}


def test_investment_groups_keep_different_locations_separate():
    records = [
        {
            "location": "London",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "location": "Leicester",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Rental",
            "price": "1000",
        },
    ]

    result = get_comparable_investment_groups(records)

    assert result == {}


def test_investment_groups_exclude_unsupported_listing_types():
    records = [
        {
            "location": "London",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Purchase",
            "price": "200000",
        },
    ]

    result = get_comparable_investment_groups(records)

    assert result == {}


def test_investment_metrics_exclude_groups_without_valid_prices():
    groups = {
        ("London", "flat", "residential"): {
            "Sale": [{"price": "invalid"}],
            "Rental": [{"price": "1000"}],
        }
    }

    result = calculate_investment_metrics(groups)

    assert result == {}


def test_investment_metrics_calculate_valid_comparable_group():
    groups = {
        ("London", "flat", "residential"): {
            "Sale": [{"price": "200000"}],
            "Rental": [{"price": "1000"}],
        }
    }

    result = calculate_investment_metrics(groups)

    key = ("London", "flat", "residential")

    assert result[key]["average_sale_price"] == 200000
    assert result[key]["average_weekly_rent"] == 1000
    assert result[key]["estimated_gross_rental_yield"] == pytest.approx(26.0)


def test_investment_identification_returns_qualifying_opportunity():
    metrics = {
        "group1": {
            "average_sale_price": 200000,
            "estimated_gross_rental_yield": 26.0,
        }
    }

    result = identify_investment_opportunities(
        metrics,
        maximum_purchase_price=250000,
        minimum_yield=5,
    )

    assert len(result) == 1


def test_investment_identification_excludes_non_qualifying_opportunity():
    metrics = {
        "group1": {
            "average_sale_price": 300000,
            "estimated_gross_rental_yield": 3.0,
        }
    }

    result = identify_investment_opportunities(
        metrics,
        maximum_purchase_price=250000,
        minimum_yield=5,
    )

    assert result == []


@pytest.mark.parametrize(
    "maximum_price,minimum_yield",
    [
        ("invalid", 5),
        (0, 5),
        (-100, 5),
        (250000, "invalid"),
        (250000, -1),
        (250000, "nan"),
        ("inf", 5),
    ],
)
def test_investment_identification_rejects_invalid_criteria(
    maximum_price,
    minimum_yield,
):
    with pytest.raises(ValueError):
        identify_investment_opportunities(
            {},
            maximum_price,
            minimum_yield,
        )


# ====================================================================
# US-07: Market Visualisation
# ====================================================================

def test_market_visualisation_handles_empty_dataset(monkeypatch, tmp_path, capsys):
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("property_id,listing_type,price,location\n")

    monkeypatch.setattr(
        market_visualisation,
        "load_processed_properties",
        lambda _path: [],
    )

    result = market_visualisation.run_market_visualisation(csv_file)

    assert result == {}
    assert "No property data available" in capsys.readouterr().out


def test_market_visualisation_handles_records_without_valid_prices(
    monkeypatch, tmp_path, capsys
):
    csv_file = tmp_path / "invalid.csv"
    csv_file.write_text(
        "property_id,listing_type,price,location\n"
        "P1,Sale,invalid,London\n"
    )

    monkeypatch.setattr(
        market_visualisation,
        "load_processed_properties",
        lambda _path: [{"property_id": "P1"}],
    )

    result = market_visualisation.run_market_visualisation(csv_file)

    assert result == {}
    assert "No valid market price data" in capsys.readouterr().out


def test_market_visualisation_processes_valid_location_data(monkeypatch):
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
            "location": "London",
        }
    ]

    expected = {"London": {"Sale": 200000, "Rental": None}}

    monkeypatch.setattr(
        market_visualisation,
        "load_processed_properties",
        lambda _path: properties,
    )
    monkeypatch.setattr(
        market_visualisation,
        "calculate_location_averages",
        lambda _properties: expected,
    )
    monkeypatch.setattr(
        market_visualisation,
        "display_location_comparison",
        lambda *_args, **_kwargs: None,
    )
    monkeypatch.setattr(
        market_visualisation,
        "display_location_charts",
        lambda *_args: None,
    )

    result = market_visualisation.run_market_visualisation("unused.csv")

    assert result == expected


# ====================================================================
# US-08: Analytical Report Generation
# ====================================================================

def test_analytical_report_generates_report_with_valid_properties():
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

    result = generate_analytical_report(properties)

    assert result["average_prices"]["Sale"] == 200000
    assert result["average_prices"]["Rental"] == 1000
    assert result["comparison"] is None


def test_analytical_report_handles_empty_property_data():
    result = generate_analytical_report([])

    assert result["average_prices"] == {
        "Sale": None,
        "Rental": None,
    }
    assert result["comparison"] is None


def test_price_per_sqm_summary_handles_empty_listing_types():
    result = calculate_price_per_sqm_summary({
        "Sale": [],
        "Rental": [],
    })

    assert result["Sale"]["count"] == 0
    assert result["Sale"]["average"] is None
    assert result["Rental"]["count"] == 0


def test_price_per_sqm_summary_calculates_valid_values():
    result = calculate_price_per_sqm_summary({
        "Sale": [
            {"price_per_sqm": 1000},
            {"price_per_sqm": 2000},
        ],
    })

    assert result["Sale"]["count"] == 2
    assert result["Sale"]["average"] == 1500
    assert result["Sale"]["highest"] == 2000
    assert result["Sale"]["lowest"] == 1000


# ====================================================================
# US-09: Analytics Data Validation
# ====================================================================

def test_data_validation_accepts_valid_sale_record():
    record = {
        "property_id": "P1",
        "listing_type": "Sale",
        "price": "200000",
        "area_sqm": "80",
    }

    result = validate_property_record(record)

    assert result["is_valid"] is True
    assert result["price_valid"] is True
    assert result["listing_type_valid"] is True
    assert result["area_valid"] is True


def test_data_validation_accepts_valid_rental_record():
    record = {
        "property_id": "P2",
        "listing_type": "Rental",
        "price": "1200",
        "area_sqm": "60",
    }

    result = validate_property_record(record)

    assert result["is_valid"] is True


@pytest.mark.parametrize(
    "price",
    [None, "", "invalid", "nan", "inf", "0", "-500"],
)
def test_data_validation_rejects_invalid_price_classes(price):
    record = {
        "listing_type": "Sale",
        "price": price,
        "area_sqm": "80",
    }

    result = validate_property_record(record)

    assert result["is_valid"] is False
    assert result["price_valid"] is False


@pytest.mark.parametrize(
    "listing_type",
    [None, "", "Rent", "Purchase", "sale", 123],
)
def test_data_validation_rejects_invalid_listing_type_classes(listing_type):
    record = {
        "listing_type": listing_type,
        "price": "200000",
        "area_sqm": "80",
    }

    result = validate_property_record(record)

    assert result["is_valid"] is False
    assert result["listing_type_valid"] is False


def test_data_validation_reports_invalid_area_without_rejecting_record():
    record = {
        "listing_type": "Sale",
        "price": "200000",
        "area_sqm": "invalid",
    }

    result = validate_property_record(record)

    assert result["is_valid"] is True
    assert result["area_valid"] is False
    assert "Invalid floor area" in result["area_issues"]


def test_data_validation_rejects_non_dictionary_record():
    result = validate_property_record("invalid")

    assert result["is_valid"] is False
    assert "Invalid property record" in result["reasons"]


def test_data_validation_separates_valid_and_rejected_records():
    properties = [
        {"listing_type": "Sale", "price": "200000"},
        {"listing_type": "Rental", "price": "1000"},
        {"listing_type": "Sale", "price": "invalid"},
    ]

    result = validate_property_records(properties)

    assert len(result["valid_records"]) == 2
    assert len(result["rejected_records"]) == 1
    assert result["summary"]["total_records"] == 3


# ====================================================================
# Analytics Menu - Input Equivalence Classes
# ====================================================================

from src.analytics import analytics_menu


def test_analytics_menu_exits_when_user_selects_return_option(monkeypatch):
    choices = iter(["10"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )

    # Should return without launching an analytics feature.
    result = analytics_menu.handle_analytics_menu()

    assert result is None


def test_analytics_menu_runs_selected_feature(monkeypatch):
    calls = []
    choices = iter(["1", "10"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )
    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        lambda: calls.append("average_price"),
    )

    analytics_menu.handle_analytics_menu()

    assert calls == ["average_price"]


def test_analytics_menu_accepts_selection_with_whitespace(monkeypatch):
    calls = []
    choices = iter([" 1 ", "10"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )
    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        lambda: calls.append("average_price"),
    )

    analytics_menu.handle_analytics_menu()

    assert calls == ["average_price"]


@pytest.mark.parametrize(
    "invalid_choice",
    ["0", "11", "abc", "", "99"],
)
def test_analytics_menu_rejects_invalid_selections(
    monkeypatch, capsys, invalid_choice
):
    choices = iter([invalid_choice, "10"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )

    analytics_menu.handle_analytics_menu()

    output = capsys.readouterr().out

    assert "[!] Invalid selection." in output


def test_analytics_menu_handles_feature_value_error(monkeypatch, capsys):
    choices = iter(["1", "10"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )

    def raise_error():
        raise ValueError("Invalid dataset")

    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        raise_error,
    )

    analytics_menu.handle_analytics_menu()

    output = capsys.readouterr().out

    assert "Unable to run Average Property Prices" in output
    assert "Invalid dataset" in output

