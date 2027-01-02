"""Concolic-style tests for the Analytics module.

Each test starts from a concrete input and changes one input condition to
exercise an alternative decision outcome. These are deterministic pytest
witnesses; pytest is not an automated symbolic/concolic execution engine.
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
    validate_property_records,
)
from src.analytics.price_per_sqm import (
    _parse_positive_number,
    calculate_price_per_sqm,
)
from src.analytics.property_comparison import (
    validate_property_selection,
    compare_property_prices,
)
from src.analytics.rental_yield import (
    calculate_gross_rental_yield,
    get_rental_yield_records,
)
from src.analytics.location_comparison import (
    get_available_locations,
    calculate_location_averages,
)
from src.analytics.investment_opportunities import (
    get_comparable_investment_groups,
    calculate_investment_metrics,
    identify_investment_opportunities,
)
from src.analytics.analytical_report import (
    calculate_price_per_sqm_summary,
    generate_analytical_report,
    format_report_text,
)


# ---------------------------------------------------------------------------
# US-01: Average property prices
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "value, expected",
    [
        (None, None),
        (True, None),
        ("not-a-number", None),
        ("nan", None),
        ("inf", None),
        ("0", None),
        ("-10", None),
        ("£1,250", 1250.0),
        (" 2500 ", 2500.0),
    ],
)
def test_concolic_price_parser_alternative_paths(value, expected):
    assert _parse_valid_price(value) == expected


def test_concolic_average_prices_valid_to_invalid_record():
    valid = {"listing_type": "Sale", "price": "100000"}
    invalid_price = {"listing_type": "Sale", "price": "0"}
    assert calculate_average_prices([valid])["Sale"] == 100000.0
    assert calculate_average_prices([valid, invalid_price])["Sale"] == 100000.0


def test_concolic_average_prices_listing_type_and_record_decisions():
    records = [
        {"listing_type": " Sale ", "price": "100"},
        {"listing_type": "Rental", "price": "10"},
        {"listing_type": "Other", "price": "50"},
        None,
    ]
    assert calculate_average_prices(records) == {"Sale": 100.0, "Rental": 10.0}


def test_concolic_average_prices_empty_partition_returns_none():
    result = calculate_average_prices([{"listing_type": "Sale", "price": "50"}])
    assert result == {"Sale": 50.0, "Rental": None}


# ---------------------------------------------------------------------------
# US-02: Price per square metre
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "value, expected",
    [(None, None), (False, None), ("bad", None), ("nan", None),
     ("inf", None), ("0", None), ("-1", None), ("1,250", 1250.0)],
)
def test_concolic_positive_number_parser_paths(value, expected):
    assert _parse_positive_number(value) == expected


def test_concolic_price_per_sqm_valid_then_missing_area():
    records = [
        {"property_id": "P1", "listing_type": "Sale", "price": "200000", "area_sqm": "100"},
        {"property_id": "P2", "listing_type": "Sale", "price": "200000", "area_sqm": None},
    ]
    result = calculate_price_per_sqm(records)
    assert result["Sale"] == [{"property_id": "P1", "price_per_sqm": 2000.0}]
    assert result["Rental"] == []


def test_concolic_price_per_sqm_rejects_unknown_type_and_non_dict():
    records = [
        {"listing_type": "Other", "price": "100", "area_sqm": "10"},
        "not a record",
    ]
    assert calculate_price_per_sqm(records) == {"Sale": [], "Rental": []}


# ---------------------------------------------------------------------------
# US-09: Analytics data validation
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "value, expected",
    [(None, "missing"), ("   ", "missing"), (True, "invalid"),
     ("x", "invalid"), ("nan", "invalid"), ("inf", "invalid"),
     ("0", "non_positive"), ("-2", "non_positive"), ("2.5", "valid")],
)
def test_concolic_positive_number_status_paths(value, expected):
    assert _positive_number_status(value) == expected


def test_concolic_validation_price_changes_record_validity():
    base = {"price": "100", "listing_type": "Sale", "area_sqm": "50"}
    changed = {**base, "price": "0"}
    assert validate_property_record(base)["is_valid"] is True
    assert validate_property_record(changed)["is_valid"] is False


def test_concolic_validation_listing_type_changes_record_validity():
    base = {"price": "100", "listing_type": "Sale", "area_sqm": "50"}
    changed = {**base, "listing_type": "sale"}
    assert validate_property_record(base)["is_valid"] is True
    assert validate_property_record(changed)["is_valid"] is False


def test_concolic_validation_area_issue_does_not_reject_valid_record():
    record = {"price": "100", "listing_type": "Sale", "area_sqm": "0"}
    result = validate_property_record(record)
    assert result["is_valid"] is True
    assert result["area_valid"] is False
    assert result["area_issues"] == ["Zero or negative floor area"]


def test_concolic_validation_collection_non_list_becomes_empty():
    result = validate_property_records(({"price": "100", "listing_type": "Sale"},))
    assert result["summary"]["total_records"] == 0
    assert result["valid_records"] == []


# ---------------------------------------------------------------------------
# US-03: Property comparison
# ---------------------------------------------------------------------------

COMPARISON_RECORDS = [
    {"property_id": "S1", "listing_type": "Sale", "price": "100", "property_type": "Flat", "location": "A"},
    {"property_id": "S2", "listing_type": "Sale", "price": "150", "property_type": "Flat", "location": "B"},
    {"property_id": "R1", "listing_type": "Rental", "price": "20", "property_type": "Flat", "location": "A"},
]


def test_concolic_comparison_two_valid_same_type_properties():
    result = compare_property_prices(COMPARISON_RECORDS, ["S1", "S2"])
    assert result["difference"] == 50.0
    assert result["listing_type"] == "Sale"


def test_concolic_comparison_changes_to_mixed_listing_types():
    assert compare_property_prices(COMPARISON_RECORDS, ["S1", "R1"]) is None


def test_concolic_comparison_changes_to_one_valid_property():
    assert compare_property_prices(COMPARISON_RECORDS, ["S1", "missing"]) is None


def test_concolic_comparison_duplicate_ids_are_counted_once():
    assert compare_property_prices(COMPARISON_RECORDS, ["S1", "S1"]) is None


def test_concolic_selection_reports_unknown_and_invalid_price():
    records = COMPARISON_RECORDS + [
        {"property_id": "BAD", "listing_type": "Sale", "price": "0"}
    ]
    warnings = validate_property_selection(records, ["S1", "BAD", "NOPE"])
    assert any("NOPE" in warning for warning in warnings)
    assert any("BAD" in warning for warning in warnings)


# ---------------------------------------------------------------------------
# US-04: Gross rental yield
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "purchase, rent, expected",
    [(100000, 200, 10.4), (0, 200, None), (-1, 200, None),
     (100000, -1, None), ("bad", 200, None), (100000, "bad", None)],
)
def test_concolic_rental_yield_numeric_and_invalid_paths(purchase, rent, expected):
    assert calculate_gross_rental_yield(purchase, rent) == expected


def test_concolic_rental_yield_zero_rent_is_valid():
    assert calculate_gross_rental_yield(100000, 0) == 0.0


def test_concolic_rental_yield_records_require_both_listing_types():
    records = [
        {"property_id": "P1", "listing_type": "Sale", "price": "100000"},
        {"property_id": "P1", "listing_type": "Rental", "price": "200"},
        {"property_id": "P2", "listing_type": "Sale", "price": "90000"},
    ]
    result = get_rental_yield_records(records)
    assert len(result) == 1
    assert result[0]["property_id"] == "P1"
    assert result[0]["gross_rental_yield"] == 10.4


# ---------------------------------------------------------------------------
# US-05: Location comparison
# ---------------------------------------------------------------------------

LOCATION_RECORDS = [
    {"location": "Leicester", "listing_type": "Sale", "price": "200000"},
    {"location": "Leicester", "listing_type": "Rental", "price": "200"},
    {"location": "London", "listing_type": "Sale", "price": "400000"},
    {"location": "", "listing_type": "Sale", "price": "500"},
]


def test_concolic_available_locations_filters_and_sorts():
    records = LOCATION_RECORDS + [None, {"location": " London "}]
    assert get_available_locations(records) == ["Leicester", "London"]


def test_concolic_location_averages_selected_location_changes_scope():
    all_results = calculate_location_averages(LOCATION_RECORDS)
    selected = calculate_location_averages(LOCATION_RECORDS, ["Leicester"])
    assert set(all_results) == {"Leicester", "London"}
    assert set(selected) == {"Leicester"}
    assert selected["Leicester"]["Sale"] == 200000.0


def test_concolic_location_averages_ignores_invalid_and_unknown_values():
    records = [
        {"location": "A", "listing_type": "Other", "price": "10"},
        {"location": "A", "listing_type": "Sale", "price": "bad"},
        {"location": "A", "listing_type": "Rental", "price": "20"},
    ]
    assert calculate_location_averages(records) == {
        "A": {"Sale": None, "Rental": 20.0}
    }


# ---------------------------------------------------------------------------
# US-06: Investment opportunities
# ---------------------------------------------------------------------------

INVESTMENT_RECORDS = [
    {"location": "Leicester", "property_type": "Flat", "category": "1-bed", "listing_type": "Sale", "price": "100000"},
    {"location": "Leicester", "property_type": "Flat", "category": "1-bed", "listing_type": "Rental", "price": "250"},
]


def test_concolic_investment_group_requires_matching_sale_and_rental():
    groups = get_comparable_investment_groups(INVESTMENT_RECORDS)
    assert len(groups) == 1
    assert len(next(iter(groups.values()))["Sale"]) == 1
    assert len(next(iter(groups.values()))["Rental"]) == 1
    assert get_comparable_investment_groups(INVESTMENT_RECORDS[:1]) == {}


def test_concolic_investment_group_key_mismatch_splits_records():
    changed = [
        INVESTMENT_RECORDS[0],
        {**INVESTMENT_RECORDS[1], "location": "London"},
    ]
    assert get_comparable_investment_groups(changed) == {}


def test_concolic_investment_metrics_requires_valid_prices_on_both_sides():
    groups = {("A", "Flat", "1-bed"): {
        "Sale": [{"price": "100000"}, {"price": "bad"}],
        "Rental": [{"price": "200"}],
    }}
    metrics = calculate_investment_metrics(groups)
    assert metrics[("A", "Flat", "1-bed")]["average_sale_price"] == 100000.0
    groups[("A", "Flat", "1-bed")]["Rental"] = [{"price": "bad"}]
    assert calculate_investment_metrics(groups) == {}


def test_concolic_investment_criteria_boundary_and_rejection():
    metrics = {"A": {"average_sale_price": 100000, "estimated_gross_rental_yield": 10}}
    assert len(identify_investment_opportunities(metrics, 100000, 10)) == 1
    assert identify_investment_opportunities(metrics, 99999, 10) == []
    assert identify_investment_opportunities(metrics, 100000, 10.01) == []


@pytest.mark.parametrize("maximum, minimum", [(0, 5), (-1, 5), (100, -1), (math.inf, 5), (100, math.nan), ("bad", 5)])
def test_concolic_investment_invalid_criteria_raise(maximum, minimum):
    with pytest.raises(ValueError):
        identify_investment_opportunities({}, maximum, minimum)


# ---------------------------------------------------------------------------
# US-08: Analytical report
# ---------------------------------------------------------------------------


def test_concolic_price_per_sqm_summary_empty_to_populated():
    empty = calculate_price_per_sqm_summary({"Sale": [], "Rental": []})
    populated = calculate_price_per_sqm_summary({"Sale": [
        {"price_per_sqm": 1000}, {"price_per_sqm": 2000},
        {"price_per_sqm": None},
    ]})
    assert empty["Sale"]["count"] == 0
    assert populated["Sale"] == {
        "count": 2, "average": 1500.0, "highest": 2000, "lowest": 1000
    }


def test_concolic_report_optional_comparison_branch():
    properties = [
        {"property_id": "A", "listing_type": "Sale", "price": "100", "area_sqm": "10"},
        {"property_id": "B", "listing_type": "Sale", "price": "200", "area_sqm": "20"},
    ]
    without = generate_analytical_report(properties)
    with_comparison = generate_analytical_report(properties, ["A", "B"])
    assert without["comparison"] is None
    assert with_comparison["comparison"]["difference"] == 100.0


def test_concolic_report_text_empty_measurements_and_comparison():
    report = {
        "generated_at": "2027-01-01 12:00:00",
        "average_prices": {"Sale": None, "Rental": None},
        "price_per_sqm": {"Sale": [], "Rental": []},
        "price_per_sqm_summary": {
            "Sale": {"count": 0}, "Rental": {"count": 0}
        },
        "comparison": None,
    }
    text = format_report_text(report)
    assert "No valid data available" in text
    assert "No property comparison results available." in text


# ---------------------------------------------------------------------------
# US-07: Market visualisation
# ---------------------------------------------------------------------------


def test_concolic_market_visualisation_empty_dataset(tmp_path, monkeypatch, capsys):
    """Changing from populated to empty CSV data reaches the empty-data path."""
    from src.analytics import market_visualisation

    csv_path = tmp_path / "empty_properties.csv"
    csv_path.write_text("property_id,listing_type,price,location\n", encoding="utf-8")
    monkeypatch.setattr(market_visualisation, "load_processed_properties", lambda _path: [])

    result = market_visualisation.run_market_visualisation(csv_path)

    assert result == {}
    assert "No property data available" in capsys.readouterr().out


def test_concolic_market_visualisation_invalid_to_valid_records(tmp_path, monkeypatch):
    """Changing the loader result from empty to valid records reaches chart flow."""
    from src.analytics import market_visualisation

    csv_path = tmp_path / "properties.csv"
    csv_path.write_text("property_id,listing_type,price,location\nP1,Sale,100,A\n", encoding="utf-8")
    properties = [{"property_id": "P1", "listing_type": "Sale", "price": "100", "location": "A"}]
    expected = {"A": {"Sale": 100.0, "Rental": None}}
    calls = []

    monkeypatch.setattr(market_visualisation, "load_processed_properties", lambda _path: properties)
    monkeypatch.setattr(market_visualisation, "calculate_location_averages", lambda records: expected)
    monkeypatch.setattr(market_visualisation, "display_location_comparison", lambda results, title: calls.append(("table", results, title)))
    monkeypatch.setattr(market_visualisation, "display_location_charts", lambda results: calls.append(("charts", results)))

    result = market_visualisation.run_market_visualisation(csv_path)

    assert result == expected
    assert calls[0][0] == "table"
    assert calls[1] == ("charts", expected)


# ---------------------------------------------------------------------------
# Analytics menu: feature dispatch and alternative user-input paths
# ---------------------------------------------------------------------------


def test_concolic_analytics_menu_dispatches_market_visualisation(monkeypatch):
    from src.analytics import analytics_menu

    calls = []
    inputs = iter(["7", "10"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(inputs)
    )

    monkeypatch.setattr(
        analytics_menu,
        "run_market_visualisation",
        lambda: calls.append("market")
    )

    analytics_menu.handle_analytics_menu()

    assert calls == ["market"]


def test_concolic_analytics_menu_invalid_choice_then_exit(monkeypatch, capsys):
    from src.analytics import analytics_menu

    choices = iter(["invalid", "10"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(choices))

    analytics_menu.handle_analytics_menu()

    assert "Invalid selection" in capsys.readouterr().out


def test_concolic_analytics_menu_handles_feature_value_error(monkeypatch, capsys):
    from src.analytics import analytics_menu

    choices = iter(["1", "10"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(choices))
    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        lambda: (_ for _ in ()).throw(ValueError("bad input")),
    )

    analytics_menu.handle_analytics_menu()

    output = capsys.readouterr().out
    assert "Unable to run Average Property Prices" in output
    assert "bad input" in output
