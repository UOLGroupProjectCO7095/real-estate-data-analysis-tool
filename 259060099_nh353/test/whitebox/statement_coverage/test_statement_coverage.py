"""Statement-coverage tests for the Analytics module."""

import csv
import pytest
from src.analytics.average_price import (
    calculate_average_prices,
    display_average_prices,
)
from src.analytics.price_per_sqm import (
    calculate_price_per_sqm,
    display_price_per_sqm,
)
from src.analytics.property_comparison import (
    validate_property_selection,
    compare_property_prices,
    display_property_comparison,
)
from src.analytics.rental_yield import (
    calculate_gross_rental_yield,
    get_rental_yield_records,
)
from src.analytics.location_comparison import (
    get_available_locations,
    calculate_location_averages,
    display_location_comparison,
)
from src.analytics.investment_opportunities import (
    get_comparable_investment_groups,
    calculate_investment_metrics,
    identify_investment_opportunities,
    display_investment_opportunities,
)
from src.analytics.market_visualisation import run_market_visualisation
from src.analytics.analytical_report import (
    calculate_price_per_sqm_summary,
    generate_analytical_report,
    format_report_text,
    export_report_txt,
    export_report_csv,
)
from src.analytics.data_validation import (
    validate_property_record,
    validate_property_records,
    display_validation_summary,
)
import src.analytics.analytics_menu as analytics_menu
import src.analytics.location_comparison as location_comparison
import src.analytics.average_price as average_price
import src.analytics.rental_yield as rental_yield
import src.analytics.property_comparison as property_comparison
import src.analytics.analytical_report as analytical_report
import src.analytics.investment_opportunities as investment_opportunities


# Average price

def test_average_prices_valid_sale_and_rental_records():
    properties = [
        {"listing_type": "Sale", "price": "200000"},
        {"listing_type": "Sale", "price": "300000"},
        {"listing_type": "Rental", "price": "1000"},
        {"listing_type": "Rental", "price": "1500"},
    ]
    result = calculate_average_prices(properties)
    assert result["Sale"] == 250000
    assert result["Rental"] == 1250

def test_average_prices_ignores_invalid_records():
    properties = [
        {"listing_type": "Sale", "price": "200000"},
        {"listing_type": "Sale", "price": "invalid"},
        {"listing_type": "Unknown", "price": "100000"},
        None,
        {"listing_type": "Rental", "price": "0"},
    ]
    result = calculate_average_prices(properties)
    assert result["Sale"] == 200000
    assert result["Rental"] is None

def test_average_prices_handles_empty_input():
    result = calculate_average_prices([])
    assert result == {"Sale": None, "Rental": None}

def test_average_prices_display(capsys):
    display_average_prices({
        "Sale": 250000,
        "Rental": None,
    })
    output = capsys.readouterr().out
    assert "Average Property Prices" in output
    assert "£250,000.00" in output
    assert "No valid prices available" in output

@pytest.mark.parametrize(
    "value, expected",
    [
        (None, None),
        (True, None),
        ("", None),
        ("not-a-price", None),
        ("0", None),
        ("-100", None),
        ("nan", None),
        ("inf", None),
        ("£250,000", 250000.0),
        ("1500.50", 1500.50),
    ],
)
def test_parse_valid_price_categories(value, expected):
    assert average_price._parse_valid_price(value) == expected

def test_run_average_price_analysis_complete_workflow(monkeypatch, capsys):
    properties = [
        {"listing_type": "Sale", "price": "300000"},
        {"listing_type": "Sale", "price": "200000"},
        {"listing_type": "Rental", "price": "1000"},
    ]
    monkeypatch.setattr(
        average_price,
        "load_processed_properties",
        lambda path: properties
    )
    result = average_price.run_average_price_analysis()
    assert result["Sale"] == 250000
    assert result["Rental"] == 1000
    output = capsys.readouterr().out
    assert "Average Property Prices" in output
    assert "Sale:" in output
    assert "Rental:" in output



# Price per square metre

def test_price_per_sqm_calculates_sale_and_rental_values():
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

def test_price_per_sqm_skips_invalid_records():
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "invalid",
            "area_sqm": "100",
        },
        {
            "property_id": "P2",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "0",
        },
        {
            "property_id": "P3",
            "listing_type": "Unknown",
            "price": "200000",
            "area_sqm": "100",
        },
        None,
    ]
    result = calculate_price_per_sqm(properties)
    assert result == {"Sale": [], "Rental": []}

def test_price_per_sqm_display(capsys):
    display_price_per_sqm({
        "Sale": [
            {"property_id": "P1", "price_per_sqm": 2000}
        ],
        "Rental": [],
    })
    output = capsys.readouterr().out
    assert "P1" in output
    assert "2,000.00" in output
    assert "No valid area measurements available." in output



# Property comparison

@pytest.fixture
def comparison_properties():
    return [
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P2",
            "property_type": "House",
            "location": "London",
            "listing_type": "Sale",
            "price": "300000",
        },
        {
            "property_id": "P3",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Rental",
            "price": "1000",
        },
        {
            "property_id": "P4",
            "listing_type": "Sale",
            "price": "invalid",
        },
    ]

def test_property_selection_validation(comparison_properties):
    warnings = validate_property_selection(
        comparison_properties,
        ["P1", "P2"],
    )
    assert warnings == []

def test_property_selection_reports_unknown_and_invalid_ids(
    comparison_properties,
):
    warnings = validate_property_selection(
        comparison_properties,
        ["P1", "UNKNOWN", "P4"],
    )
    assert any("UNKNOWN" in warning for warning in warnings)
    assert any("invalid property price" in warning for warning in warnings)

def test_property_selection_reports_insufficient_and_mixed_types(
    comparison_properties,
):
    insufficient = validate_property_selection(
        comparison_properties,
        ["P1"],
    )
    mixed = validate_property_selection(
        comparison_properties,
        ["P1", "P3"],
    )
    assert any("At least two" in warning for warning in insufficient)
    assert any("cannot be compared" in warning for warning in mixed)

def test_property_comparison_returns_highest_lowest_and_difference(
    comparison_properties,
):
    result = compare_property_prices(
        comparison_properties,
        ["P1", "P2"],
    )
    assert result["highest"]["property_id"] == "P2"
    assert result["lowest"]["property_id"] == "P1"
    assert result["difference"] == 100000

def test_property_comparison_rejects_mixed_or_insufficient_records(
    comparison_properties,
):
    assert compare_property_prices(
        comparison_properties,
        ["P1"],
    ) is None
    assert compare_property_prices(
        comparison_properties,
        ["P1", "P3"],
    ) is None
    assert compare_property_prices(
        comparison_properties,
        ["UNKNOWN", "P1"],
    ) is None

def test_property_comparison_display(capsys, comparison_properties):
    result = compare_property_prices(
        comparison_properties,
        ["P1", "P2"],
    )
    display_property_comparison(result)
    display_property_comparison(None)
    output = capsys.readouterr().out
    assert "Property Price Comparison" in output
    assert "Price difference" in output
    assert "Unable to compare properties" in output

def test_validate_property_selection_with_unknown_and_invalid_ids():
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P2",
            "listing_type": "Unknown",
            "price": "150000",
        },
        {
            "property_id": "P3",
            "listing_type": "Rental",
            "price": "invalid",
        },
        None,
        {},
    ]
    warnings = property_comparison.validate_property_selection(
        properties,
        ["P1", "P2", "P3", "UNKNOWN", "", None],
    )
    assert any("Property IDs not found" in warning for warning in warnings)
    assert any("unsupported or missing listing type" in warning for warning in warnings)
    assert any("missing or invalid property price" in warning for warning in warnings)
    assert any("At least two valid properties" in warning for warning in warnings)

def test_validate_property_selection_rejects_mixed_listing_types():
    properties = [
        {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
        {"property_id": "P2", "listing_type": "Rental", "price": "1000"},
    ]
    warnings = property_comparison.validate_property_selection(
        properties,
        ["P1", "P2"],
    )
    assert any("cannot be compared together" in warning for warning in warnings)

def test_compare_property_prices_skips_invalid_and_duplicate_records():
    properties = [
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P2",
            "property_type": "House",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "250000",
        },
        {
            "property_id": "P3",
            "listing_type": "Sale",
            "price": "invalid",
        },
        {
            "property_id": "P4",
            "listing_type": "Unknown",
            "price": "100000",
        },
        None,
    ]
    result = property_comparison.compare_property_prices(
        properties,
        ["P1", "P2", "P3", "P4"],
    )
    assert result is not None
    assert len(result["properties"]) == 2
    assert result["highest"]["property_id"] == "P2"
    assert result["lowest"]["property_id"] == "P1"
    assert result["difference"] == 50000

def test_compare_property_prices_returns_none_for_mixed_types():
    properties = [
        {"property_id": "P1", "listing_type": "Sale", "price": "200000"},
        {"property_id": "P2", "listing_type": "Rental", "price": "1000"},
    ]
    result = property_comparison.compare_property_prices(
        properties,
        ["P1", "P2"],
    )
    assert result is None

def test_display_property_comparison_handles_none(capsys):
    property_comparison.display_property_comparison(None)
    output = capsys.readouterr().out
    assert "Unable to compare properties" in output

def test_display_property_comparison_displays_rental_note(capsys):
    result = {
        "listing_type": "Rental",
        "properties": [
            {
                "property_id": "P1",
                "property_type": "Flat",
                "location": "Leicester",
                "price": 900,
            },
            {
                "property_id": "P2",
                "property_type": "House",
                "location": "Leicester",
                "price": 1100,
            },
        ],
        "highest": {"property_id": "P2", "price": 1100},
        "lowest": {"property_id": "P1", "price": 900},
        "difference": 200,
    }
    property_comparison.display_property_comparison(result)
    output = capsys.readouterr().out
    assert "Property Price Comparison" in output
    assert "Highest-priced property: P2" in output
    assert "Lowest-priced property: P1" in output
    assert "Price difference: £200.00" in output
    assert "Rental prices represent weekly rent" in output

def test_run_property_comparison_successful_workflow(monkeypatch, capsys):
    properties = [
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P2",
            "property_type": "House",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "250000",
        },
    ]
    monkeypatch.setattr(
        property_comparison,
        "load_processed_properties",
        lambda path: properties,
    )
    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: "P1, P2",
    )
    result = property_comparison.run_property_comparison()
    assert result is not None
    assert result["difference"] == 50000
    output = capsys.readouterr().out
    assert "Available properties" in output
    assert "Property Price Comparison" in output

def test_run_property_comparison_displays_selection_warnings(
    monkeypatch, capsys
):
    properties = [
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
        },
    ]
    monkeypatch.setattr(
        property_comparison,
        "load_processed_properties",
        lambda path: properties,
    )
    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: "P1, UNKNOWN",
    )
    result = property_comparison.run_property_comparison()
    assert result is None
    output = capsys.readouterr().out
    assert "Selection warnings" in output
    assert "Property IDs not found" in output
    assert "Unable to compare properties" in output



# Gross rental yield

def test_gross_rental_yield_calculation():
    result = calculate_gross_rental_yield(200000, 500)
    assert result == pytest.approx(13.0)

def test_gross_rental_yield_invalid_inputs():
    assert calculate_gross_rental_yield("invalid", 500) is None
    assert calculate_gross_rental_yield(0, 500) is None
    assert calculate_gross_rental_yield(-100, 500) is None
    assert calculate_gross_rental_yield(200000, -1) is None

def test_rental_yield_records_match_sale_and_rental():
    records = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "P1",
            "listing_type": "Rental",
            "price": "500",
        },
        {
            "property_id": "P2",
            "listing_type": "Sale",
            "price": "300000",
        },
        {
            "property_id": "P3",
            "listing_type": "Sale",
            "price": "invalid",
        },
        {
            "property_id": "P3",
            "listing_type": "Rental",
            "price": "1000",
        },
        {
            "property_id": "",
            "listing_type": "Sale",
            "price": "100000",
        },
    ]
    result = get_rental_yield_records(records)
    assert len(result) == 1
    assert result[0]["property_id"] == "P1"
    assert result[0]["gross_rental_yield"] == pytest.approx(13.0)

def test_rental_yield_records_without_matches():
    assert get_rental_yield_records([
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
        }
    ]) == []

def test_rental_yield_workflow_with_matching_records(monkeypatch, capsys):
    records = [
        {
            "property_id": "PROP1",
            "listing_type": "Sale",
            "price": "200000"
        },
        {
            "property_id": "PROP1",
            "listing_type": "Rental",
            "price": "1000"
        },
    ]
    monkeypatch.setattr(
        rental_yield,
        "load_property_data",
        lambda: records
    )
    rental_yield.run_rental_yield_analysis()
    output = capsys.readouterr().out
    assert "GROSS RENTAL YIELD ANALYSIS" in output
    assert "PROP1" in output
    assert "Purchase Price: £200,000.00" in output
    assert "Weekly Rent: £1,000.00" in output
    assert "Properties analysed: 1" in output

def test_rental_yield_workflow_without_matching_records(monkeypatch, capsys):
    monkeypatch.setattr(
        rental_yield,
        "load_property_data",
        lambda: []
    )
    result = rental_yield.run_rental_yield_analysis()
    output = capsys.readouterr().out
    assert result is None
    assert "No properties have both Sale and Rental listings." in output
    assert "Gross rental yield cannot be calculated" in output



# Location comparison

def test_available_locations_returns_sorted_unique_values():
    properties = [
        {"location": "London"},
        {"location": "Leicester"},
        {"location": "London"},
        {"location": ""},
        {"location": None},
        None,
    ]
    result = get_available_locations(properties)
    assert result == ["Leicester", "London"]

def test_location_averages_calculate_sale_and_rental_prices():
    properties = [
        {
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "300000",
        },
        {
            "location": "Leicester",
            "listing_type": "Rental",
            "price": "1000",
        },
        {
            "location": "London",
            "listing_type": "Sale",
            "price": "500000",
        },
    ]
    result = calculate_location_averages(properties)
    assert result["Leicester"]["Sale"] == 250000
    assert result["Leicester"]["Rental"] == 1000
    assert result["London"]["Sale"] == 500000
    assert result["London"]["Rental"] is None

def test_location_averages_filters_and_ignores_invalid_records():
    properties = [
        {
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "location": "London",
            "listing_type": "Sale",
            "price": "300000",
        },
        {
            "location": "",
            "listing_type": "Sale",
            "price": "100000",
        },
        {
            "location": "Leicester",
            "listing_type": "Unknown",
            "price": "100000",
        },
        {
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "invalid",
        },
        None,
    ]
    result = calculate_location_averages(
        properties,
        ["Leicester"],
    )
    assert list(result) == ["Leicester"]
    assert result["Leicester"]["Sale"] == 200000

def test_location_comparison_display(capsys):
    display_location_comparison({})
    display_location_comparison({
        "Leicester": {
            "Sale": 200000,
            "Rental": None,
        }
    })
    output = capsys.readouterr().out
    assert "No valid location data available" in output
    assert "Leicester" in output
    assert "N/A" in output

def test_location_charts_handles_empty_results(capsys):
    location_comparison.display_location_charts({})
    assert "No data available to generate charts." in capsys.readouterr().out

def test_location_charts_handles_missing_sale_and_rental_prices(capsys):
    results = {
        "London": {
            "Sale": None,
            "Rental": None
        }
    }
    location_comparison.display_location_charts(results)
    output = capsys.readouterr().out
    assert "No valid Sale prices available for chart." in output
    assert "No valid Rental prices available for chart." in output

def test_location_charts_generates_sale_and_rental_charts(monkeypatch):
    import matplotlib.pyplot as plt
    calls = {
        "bar": 0,
        "show": 0,
        "titles": []
    }
    monkeypatch.setattr(plt, "bar", lambda *args, **kwargs: calls.update(
        bar=calls["bar"] + 1
    ))
    monkeypatch.setattr(plt, "show", lambda: calls.update(
        show=calls["show"] + 1
    ))
    monkeypatch.setattr(plt, "title", lambda value: calls["titles"].append(value))
    results = {
        "London": {"Sale": 300000, "Rental": 1500},
        "Leicester": {"Sale": 200000, "Rental": 1000}
    }
    try:
        location_comparison.display_location_charts(results)
    finally:
        plt.close("all")
    assert calls["bar"] == 2
    assert calls["show"] == 2
    assert "Average Sale Prices by Location" in calls["titles"]
    assert "Average Weekly Rental Prices by Location" in calls["titles"]

def test_run_location_comparison_handles_no_locations(monkeypatch, capsys):
    monkeypatch.setattr(
        location_comparison,
        "load_processed_properties",
        lambda path: []
    )
    result = location_comparison.run_location_comparison()
    assert result == {}
    assert "No locations are available for comparison." in capsys.readouterr().out

def test_run_location_comparison_requires_two_locations(monkeypatch, capsys):
    properties = [
        {"location": "London", "listing_type": "Sale", "price": 300000}
    ]
    monkeypatch.setattr(
        location_comparison,
        "load_processed_properties",
        lambda path: properties
    )
    monkeypatch.setattr("builtins.input", lambda _: "London")
    result = location_comparison.run_location_comparison()
    assert result == {}
    assert "Please select at least two locations." in capsys.readouterr().out

def test_run_location_comparison_rejects_unknown_locations(monkeypatch, capsys):
    properties = [
        {"location": "London", "listing_type": "Sale", "price": 300000},
        {"location": "Leicester", "listing_type": "Sale", "price": 200000}
    ]
    monkeypatch.setattr(
        location_comparison,
        "load_processed_properties",
        lambda path: properties
    )
    monkeypatch.setattr("builtins.input", lambda _: "London|Manchester")
    result = location_comparison.run_location_comparison()
    output = capsys.readouterr().out
    assert result == {}
    assert "Unknown locations:" in output
    assert "Manchester" in output

def test_run_location_comparison_handles_no_valid_prices(monkeypatch, capsys):
    properties = [
        {"location": "London", "listing_type": "Sale", "price": None},
        {"location": "Leicester", "listing_type": "Sale", "price": None}
    ]
    monkeypatch.setattr(
        location_comparison,
        "load_processed_properties",
        lambda path: properties
    )
    monkeypatch.setattr("builtins.input", lambda _: "London|Leicester")
    result = location_comparison.run_location_comparison()
    assert result == {}
    assert "No valid prices found for the selected locations." in capsys.readouterr().out

def test_run_location_comparison_success(monkeypatch):
    properties = [
        {"location": "London", "listing_type": "Sale", "price": 300000},
        {"location": "Leicester", "listing_type": "Sale", "price": 200000},
        {"location": "London", "listing_type": "Rental", "price": 1500},
        {"location": "Leicester", "listing_type": "Rental", "price": 1000}
    ]
    displayed = {"table": False, "charts": False}
    monkeypatch.setattr(
        location_comparison,
        "load_processed_properties",
        lambda path: properties
    )
    monkeypatch.setattr("builtins.input", lambda _: "London|Leicester")
    monkeypatch.setattr(
        location_comparison,
        "display_location_comparison",
        lambda results: displayed.update(table=True)
    )
    monkeypatch.setattr(
        location_comparison,
        "display_location_charts",
        lambda results: displayed.update(charts=True)
    )
    result = location_comparison.run_location_comparison()
    assert "London" in result
    assert "Leicester" in result
    assert result["London"]["Sale"] == 300000
    assert result["London"]["Rental"] == 1500
    assert displayed["table"] is True
    assert displayed["charts"] is True



# Investment opportunities

@pytest.fixture
def investment_records():
    return [
        {
            "property_id": "S1",
            "location": "Leicester",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "property_id": "R1",
            "location": "Leicester",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Rental",
            "price": "500",
        },
        {
            "property_id": "S2",
            "location": "London",
            "property_type": "House",
            "category": "Residential",
            "listing_type": "Sale",
            "price": "400000",
        },
        {
            "property_id": "R2",
            "location": "London",
            "property_type": "House",
            "category": "Residential",
            "listing_type": "Rental",
            "price": "1000",
        },
        {
            "property_id": "S3",
            "location": "",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Sale",
            "price": "200000",
        },
        None,
    ]

def test_comparable_investment_groups(investment_records):
    groups = get_comparable_investment_groups(investment_records)
    assert len(groups) == 2
    assert ("Leicester", "flat", "residential") in groups
    assert ("London", "house", "residential") in groups

def test_investment_metrics_calculation(investment_records):
    groups = get_comparable_investment_groups(investment_records)
    metrics = calculate_investment_metrics(groups)
    leicester = metrics[("Leicester", "flat", "residential")]
    assert leicester["average_sale_price"] == 200000
    assert leicester["average_weekly_rent"] == 500
    assert leicester["estimated_gross_rental_yield"] == pytest.approx(13.0)

def test_investment_metrics_skip_groups_without_valid_prices():
    groups = {
        ("Leicester", "flat", "residential"): {
            "Sale": [{"price": "invalid"}],
            "Rental": [{"price": "500"}],
        }
    }
    assert calculate_investment_metrics(groups) == {}

def test_investment_opportunity_filtering():
    metrics = {
        ("Leicester", "flat", "residential"): {
            "location": "Leicester",
            "property_type": "flat",
            "category": "residential",
            "average_sale_price": 200000,
            "average_weekly_rent": 500,
            "estimated_gross_rental_yield": 13.0,
            "sale_listing_count": 2,
            "rental_listing_count": 2,
        },
        ("London", "house", "residential"): {
            "location": "London",
            "property_type": "house",
            "category": "residential",
            "average_sale_price": 500000,
            "average_weekly_rent": 1000,
            "estimated_gross_rental_yield": 10.0,
            "sale_listing_count": 2,
            "rental_listing_count": 2,
        },
    }
    result = identify_investment_opportunities(
        metrics,
        300000,
        5,
    )
    assert len(result) == 1
    assert result[0]["location"] == "Leicester"
    assert len(result[0]["reasons"]) == 2

@pytest.mark.parametrize(
    "maximum_price, minimum_yield",
    [
        ("invalid", 5),
        (0, 5),
        (-100, 5),
        (200000, "invalid"),
        (200000, -1),
    ],
)
def test_investment_opportunity_rejects_invalid_criteria(
    maximum_price,
    minimum_yield,
):
    with pytest.raises(ValueError):
        identify_investment_opportunities(
            {},
            maximum_price,
            minimum_yield,
        )

def test_investment_opportunity_display(capsys):
    display_investment_opportunities(
        [],
        comparable_data_available=False,
    )
    display_investment_opportunities(
        [],
        comparable_data_available=True,
    )
    output = capsys.readouterr().out
    assert "Insufficient comparable data" in output
    assert "No investment opportunities match" in output

def test_get_comparable_investment_groups_skips_invalid_records():
    records = [
        None,
        {},
        {
            "location": "",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Sale",
        },
        {
            "location": "Leicester",
            "property_type": "",
            "category": "Residential",
            "listing_type": "Sale",
        },
        {
            "location": "Leicester",
            "property_type": "Flat",
            "category": "",
            "listing_type": "Sale",
        },
        {
            "location": "Leicester",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Other",
        },
        {
            "location": "Leicester",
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
        {
            "location": "London",
            "property_type": "Flat",
            "category": "Residential",
            "listing_type": "Sale",
            "price": "300000",
        },
    ]
    groups = investment_opportunities.get_comparable_investment_groups(
        records
    )
    assert len(groups) == 1
    key = ("Leicester", "flat", "residential")
    assert key in groups
    assert len(groups[key]["Sale"]) == 1
    assert len(groups[key]["Rental"]) == 1

def test_calculate_investment_metrics_skips_groups_without_valid_prices():
    groups = {
        ("Leicester", "flat", "residential"): {
            "Sale": [{"price": "invalid"}],
            "Rental": [{"price": "1000"}],
        },
        ("London", "flat", "residential"): {
            "Sale": [{"price": "200000"}],
            "Rental": [{"price": "invalid"}],
        },
        ("Bristol", "house", "residential"): {
            "Sale": [{"price": "300000"}],
            "Rental": [{"price": "1500"}],
        },
    }
    result = investment_opportunities.calculate_investment_metrics(groups)
    assert len(result) == 1
    assert ("Bristol", "house", "residential") in result

def test_identify_investment_opportunities_rejects_invalid_criteria():
    metrics = {}
    with pytest.raises(ValueError):
        investment_opportunities.identify_investment_opportunities(
            metrics, "invalid", 5
        )
    with pytest.raises(ValueError):
        investment_opportunities.identify_investment_opportunities(
            metrics, 0, 5
        )
    with pytest.raises(ValueError):
        investment_opportunities.identify_investment_opportunities(
            metrics, 200000, -1
        )
    with pytest.raises(ValueError):
        investment_opportunities.identify_investment_opportunities(
            metrics, float("inf"), 5
        )
    with pytest.raises(ValueError):
        investment_opportunities.identify_investment_opportunities(
            metrics, 200000, float("nan")
        )

def test_identify_investment_opportunities_filters_and_sorts():
    metrics = {
        ("A", "flat", "residential"): {
            "location": "A",
            "property_type": "flat",
            "category": "residential",
            "average_sale_price": 200000,
            "average_weekly_rent": 1000,
            "estimated_gross_rental_yield": 26,
            "sale_listing_count": 2,
            "rental_listing_count": 2,
        },
        ("B", "house", "residential"): {
            "location": "B",
            "property_type": "house",
            "category": "residential",
            "average_sale_price": 300000,
            "average_weekly_rent": 1000,
            "estimated_gross_rental_yield": 17,
            "sale_listing_count": 1,
            "rental_listing_count": 1,
        },
        ("C", "flat", "residential"): {
            "location": "C",
            "property_type": "flat",
            "category": "residential",
            "average_sale_price": 150000,
            "average_weekly_rent": 500,
            "estimated_gross_rental_yield": 10,
            "sale_listing_count": 1,
            "rental_listing_count": 1,
        },
    }
    result = investment_opportunities.identify_investment_opportunities(
        metrics,
        maximum_purchase_price=250000,
        minimum_yield=15,
    )
    assert len(result) == 1
    assert result[0]["location"] == "A"
    assert len(result[0]["reasons"]) == 2

def test_display_investment_opportunities_without_comparable_data(capsys):
    investment_opportunities.display_investment_opportunities(
        [],
        comparable_data_available=False,
    )
    output = capsys.readouterr().out
    assert "Insufficient comparable data" in output
    assert "Matching Sale and Rental listings are required" in output

def test_display_investment_opportunities_with_no_matches(capsys):
    investment_opportunities.display_investment_opportunities(
        [],
        comparable_data_available=True,
    )
    assert "No investment opportunities match" in capsys.readouterr().out

def test_display_investment_opportunities_with_results(capsys):
    opportunities = [
        {
            "location": "Leicester",
            "property_type": "flat",
            "category": "residential",
            "average_sale_price": 200000,
            "average_weekly_rent": 1000,
            "estimated_gross_rental_yield": 26,
            "sale_listing_count": 2,
            "rental_listing_count": 3,
            "reasons": [
                "Within budget.",
                "Yield requirement met.",
            ],
        }
    ]
    investment_opportunities.display_investment_opportunities(
        opportunities
    )
    output = capsys.readouterr().out
    assert "Opportunity #1" in output
    assert "Leicester" in output
    assert "Total investment opportunities found: 1" in output
    assert "not guaranteed investment returns" in output

def test_run_investment_opportunities_successful_workflow(
    monkeypatch, capsys
):
    records = [
        {
            "location": "Leicester",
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
    monkeypatch.setattr(
        investment_opportunities,
        "load_investment_data",
        lambda: records,
    )
    answers = iter(["250000", "20"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    result = investment_opportunities.run_investment_opportunities()
    assert len(result) == 1
    assert result[0]["location"] == "Leicester"
    assert "Total investment opportunities found: 1" in capsys.readouterr().out

def test_run_investment_opportunities_handles_invalid_input(
    monkeypatch, capsys
):
    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: "not-a-number",
    )
    result = investment_opportunities.run_investment_opportunities()
    assert result == []
    assert "Invalid investment criteria" in capsys.readouterr().out

def test_run_investment_opportunities_handles_file_not_found(
    monkeypatch, capsys
):
    def raise_file_not_found():
        raise FileNotFoundError("Property data file not found.")
    monkeypatch.setattr(
        investment_opportunities,
        "load_investment_data",
        raise_file_not_found,
    )
    answers = iter(["250000", "5"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    result = investment_opportunities.run_investment_opportunities()
    assert result == []
    assert "Property data file not found" in capsys.readouterr().out



# Market visualisation

def test_market_visualisation_with_valid_data(monkeypatch):
    import src.analytics.market_visualisation as visualisation
    properties = [
        {
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
        },
        {
            "location": "London",
            "listing_type": "Rental",
            "price": "1000",
        },
    ]
    monkeypatch.setattr(
        visualisation,
        "load_processed_properties",
        lambda csv_path: properties,
    )
    monkeypatch.setattr(
        visualisation,
        "display_location_comparison",
        lambda results, title: None,
    )
    monkeypatch.setattr(
        visualisation,
        "display_location_charts",
        lambda results: None,
    )
    result = run_market_visualisation("unused.csv")
    assert "Leicester" in result
    assert "London" in result

def test_market_visualisation_handles_empty_csv(tmp_path, monkeypatch, capsys):
    import src.analytics.market_visualisation as visualisation
    empty_csv = tmp_path / "empty.csv"
    empty_csv.write_text(
        "property_id,location,listing_type,price\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(
        visualisation,
        "load_processed_properties",
        lambda csv_path: [],
    )
    result = run_market_visualisation(empty_csv)
    assert result == {}
    assert "No property data available" in capsys.readouterr().out

def test_market_visualisation_handles_invalid_records(
    tmp_path,
    monkeypatch,
    capsys,
):
    import src.analytics.market_visualisation as visualisation
    csv_file = tmp_path / "invalid.csv"
    csv_file.write_text(
        "property_id,location,listing_type,price\n"
        "P1,Leicester,Unknown,100000\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(
        visualisation,
        "load_processed_properties",
        lambda csv_path: [],
    )
    result = run_market_visualisation(csv_file)
    assert result == {}
    assert "No valid market price data" in capsys.readouterr().out



# Analytical report

@pytest.fixture
def report_properties():
    return [
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "100",
        },
        {
            "property_id": "P2",
            "property_type": "House",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "300000",
            "area_sqm": "150",
        },
        {
            "property_id": "P3",
            "property_type": "Flat",
            "location": "London",
            "listing_type": "Rental",
            "price": "1000",
            "area_sqm": "50",
        },
    ]

def test_price_per_sqm_summary():
    summary = calculate_price_per_sqm_summary({
        "Sale": [
            {"price_per_sqm": 2000},
            {"price_per_sqm": 3000},
        ],
        "Rental": [],
    })
    assert summary["Sale"]["count"] == 2
    assert summary["Sale"]["average"] == 2500
    assert summary["Sale"]["highest"] == 3000
    assert summary["Sale"]["lowest"] == 2000
    assert summary["Rental"]["count"] == 0
    assert summary["Rental"]["average"] is None

def test_analytical_report_generation(report_properties):
    report = generate_analytical_report(report_properties)
    assert report["average_prices"]["Sale"] == 250000
    assert report["average_prices"]["Rental"] == 1000
    assert report["comparison"] is None
    assert "generated_at" in report

def test_analytical_report_includes_property_comparison(report_properties):
    report = generate_analytical_report(
        report_properties,
        ["P1", "P2"],
    )
    assert report["comparison"] is not None
    assert report["comparison"]["difference"] == 100000

def test_report_text_formatting(report_properties):
    report = generate_analytical_report(report_properties)
    formatted = format_report_text(report)
    assert "PROPERTY ANALYTICAL REPORT" in formatted
    assert "AVERAGE PROPERTY PRICES" in formatted
    assert "PRICE PER SQUARE METRE" in formatted
    assert "END OF REPORT" in formatted

def test_report_text_formatting_with_comparison(report_properties):
    report = generate_analytical_report(
        report_properties,
        ["P1", "P2"],
    )
    formatted = format_report_text(report)
    assert "PROPERTY COMPARISON" in formatted
    assert "Highest price" in formatted
    assert "Price difference" in formatted

def test_report_exports_txt_and_csv(tmp_path, report_properties):
    report = generate_analytical_report(report_properties)
    txt_path = export_report_txt(
        report,
        tmp_path / "reports" / "report.txt",
    )
    csv_path = export_report_csv(
        report,
        tmp_path / "reports" / "report.csv",
    )
    assert txt_path.exists()
    assert csv_path.exists()
    assert "PROPERTY ANALYTICAL REPORT" in txt_path.read_text(
        encoding="utf-8"
    )
    with csv_path.open(
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as file:
        rows = list(csv.reader(file))
    assert rows[0] == [
        "Section",
        "Listing Type",
        "Property ID",
        "Metric",
        "Value",
    ]
    assert len(rows) > 1

def test_report_csv_includes_comparison(report_properties, tmp_path):
    report = generate_analytical_report(
        report_properties,
        ["P1", "P2"],
    )
    csv_path = export_report_csv(
        report,
        tmp_path / "comparison.csv",
    )
    content = csv_path.read_text(encoding="utf-8-sig")
    assert "Property Comparison" in content
    assert "Price Difference" in content

def test_calculate_price_per_sqm_summary_with_empty_and_valid_records():
    result = analytical_report.calculate_price_per_sqm_summary(
        {
            "Sale": [
                {"property_id": "P1", "price_per_sqm": 2000},
                {"property_id": "P2", "price_per_sqm": 3000},
                {"property_id": "P3", "price_per_sqm": None},
            ],
            "Rental": [],
        }
    )
    assert result["Sale"]["count"] == 2
    assert result["Sale"]["average"] == 2500
    assert result["Sale"]["highest"] == 3000
    assert result["Sale"]["lowest"] == 2000
    assert result["Rental"]["count"] == 0
    assert result["Rental"]["average"] is None

def test_generate_analytical_report_without_comparison():
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "100",
        }
    ]
    report = analytical_report.generate_analytical_report(properties)
    assert report["comparison"] is None
    assert "average_prices" in report
    assert "price_per_sqm" in report
    assert "price_per_sqm_summary" in report
    assert "generated_at" in report

def test_generate_analytical_report_with_comparison():
    properties = [
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "100",
        },
        {
            "property_id": "P2",
            "property_type": "House",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "250000",
            "area_sqm": "125",
        },
    ]
    report = analytical_report.generate_analytical_report(
        properties,
        ["P1", "P2"],
    )
    assert report["comparison"] is not None
    assert report["comparison"]["difference"] == 50000

def test_format_report_text_without_comparison():
    report = {
        "generated_at": "2027-01-02 10:00:00",
        "average_prices": {"Sale": None, "Rental": None},
        "price_per_sqm": {"Sale": [], "Rental": []},
        "price_per_sqm_summary": {
            "Sale": {"count": 0},
            "Rental": {"count": 0},
        },
        "comparison": None,
    }
    formatted = analytical_report.format_report_text(report)
    assert "PROPERTY ANALYTICAL REPORT" in formatted
    assert "No valid data available" in formatted
    assert "No valid area measurements available" in formatted
    assert "No property comparison results available" in formatted
    assert "END OF REPORT" in formatted

def test_format_report_text_with_rental_comparison():
    report = {
        "generated_at": "2027-01-02 10:00:00",
        "average_prices": {"Sale": 200000, "Rental": 1000},
        "price_per_sqm": {
            "Sale": [{"property_id": "P1", "price_per_sqm": 2000}],
            "Rental": [{"property_id": "P2", "price_per_sqm": 10}],
        },
        "price_per_sqm_summary": {
            "Sale": {
                "count": 1,
                "average": 2000,
                "highest": 2000,
                "lowest": 2000,
            },
            "Rental": {
                "count": 1,
                "average": 10,
                "highest": 10,
                "lowest": 10,
            },
        },
        "comparison": {
            "listing_type": "Rental",
            "properties": [
                {
                    "property_id": "P2",
                    "property_type": "Flat",
                    "location": "Leicester",
                    "price": 1000,
                },
                {
                    "property_id": "P3",
                    "property_type": "Flat",
                    "location": "Leicester",
                    "price": 1200,
                },
            ],
            "highest": {"price": 1200},
            "lowest": {"price": 1000},
            "difference": 200,
        },
    }
    formatted = analytical_report.format_report_text(report)
    assert "per week" in formatted
    assert "per sqm per week" in formatted
    assert "PROPERTY COMPARISON" in formatted
    assert "Rental prices represent weekly rent" in formatted

def test_export_report_txt_creates_file(tmp_path):
    report = {
        "generated_at": "2027-01-02 10:00:00",
        "average_prices": {"Sale": None, "Rental": None},
        "price_per_sqm": {"Sale": [], "Rental": []},
        "price_per_sqm_summary": {
            "Sale": {"count": 0},
            "Rental": {"count": 0},
        },
        "comparison": None,
    }
    output_path = tmp_path / "Reports" / "report.txt"
    result = analytical_report.export_report_txt(report, output_path)
    assert result == output_path
    assert output_path.exists()
    assert "PROPERTY ANALYTICAL REPORT" in output_path.read_text(
        encoding="utf-8"
    )

def test_export_report_csv_creates_file(tmp_path):
    report = {
        "average_prices": {"Sale": 200000, "Rental": None},
        "price_per_sqm": {
            "Sale": [{"property_id": "P1", "price_per_sqm": 2000}],
            "Rental": [],
        },
        "price_per_sqm_summary": {
            "Sale": {
                "count": 1,
                "average": 2000,
                "highest": 2000,
                "lowest": 2000,
            },
            "Rental": {"count": 0},
        },
        "comparison": None,
    }
    output_path = tmp_path / "Reports" / "report.csv"
    result = analytical_report.export_report_csv(report, output_path)
    assert result == output_path
    assert output_path.exists()
    content = output_path.read_text(encoding="utf-8-sig")
    assert "Average Property Prices" in content
    assert "Price per Square Metre" in content
    assert "No comparison available" in content

def test_export_report_csv_with_property_comparison(tmp_path):
    report = {
        "average_prices": {"Sale": 200000, "Rental": None},
        "price_per_sqm": {"Sale": [], "Rental": []},
        "price_per_sqm_summary": {
            "Sale": {"count": 0},
            "Rental": {"count": 0},
        },
        "comparison": {
            "listing_type": "Sale",
            "properties": [
                {"property_id": "P1", "price": 200000},
                {"property_id": "P2", "price": 250000},
            ],
            "difference": 50000,
        },
    }
    output_path = tmp_path / "comparison.csv"
    analytical_report.export_report_csv(report, output_path)
    content = output_path.read_text(encoding="utf-8-sig")
    assert "Property Comparison" in content
    assert "Price Difference" in content

def test_run_analytical_report_returns_none_for_empty_data(
    monkeypatch, capsys
):
    monkeypatch.setattr(
        analytical_report,
        "load_processed_properties",
        lambda path: [],
    )
    result = analytical_report.run_analytical_report()
    assert result is None
    assert "No property data available" in capsys.readouterr().out

def test_run_analytical_report_exports_txt(
    monkeypatch, tmp_path, capsys
):
    properties = [
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "100",
        },
        {
            "property_id": "P2",
            "property_type": "House",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "250000",
            "area_sqm": "125",
        },
    ]
    csv_path = tmp_path / "Data" / "properties.csv"
    csv_path.parent.mkdir(parents=True)
    csv_path.touch()
    monkeypatch.setattr(
        analytical_report,
        "load_processed_properties",
        lambda path: properties,
    )
    answers = iter(["", "1"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    result = analytical_report.run_analytical_report(csv_path)
    assert result is not None
    assert (tmp_path / "Reports" / "analytical_report.txt").exists()
    assert "successfully exported" in capsys.readouterr().out.lower()

def test_run_analytical_report_exports_csv(
    monkeypatch, tmp_path
):
    properties = [
        {
            "property_id": "P1",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "100",
        },
        {
            "property_id": "P2",
            "property_type": "House",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": "250000",
            "area_sqm": "125",
        },
    ]
    csv_path = tmp_path / "Data" / "properties.csv"
    csv_path.parent.mkdir(parents=True)
    csv_path.touch()
    monkeypatch.setattr(
        analytical_report,
        "load_processed_properties",
        lambda path: properties,
    )
    answers = iter(["P1, P2", "2"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    result = analytical_report.run_analytical_report(csv_path)
    assert result is not None
    assert result["comparison"] is not None
    assert (tmp_path / "Reports" / "analytical_report.csv").exists()

def test_run_analytical_report_rejects_invalid_export_choice(
    monkeypatch, tmp_path, capsys
):
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
        }
    ]
    csv_path = tmp_path / "properties.csv"
    csv_path.touch()
    monkeypatch.setattr(
        analytical_report,
        "load_processed_properties",
        lambda path: properties,
    )
    answers = iter(["", "9"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    result = analytical_report.run_analytical_report(csv_path)
    assert result is None
    assert "Invalid export format" in capsys.readouterr().out



# Data validation

def test_validation_accepts_valid_property_record():
    record = {
        "property_id": "P1",
        "listing_type": "Sale",
        "price": "200000",
        "area_sqm": "100",
    }
    result = validate_property_record(record)
    assert result["is_valid"] is True
    assert result["price_valid"] is True
    assert result["listing_type_valid"] is True
    assert result["area_valid"] is True
    assert result["reasons"] == []
    assert result["area_issues"] == []

def test_validation_reports_missing_invalid_and_non_positive_values():
    missing = validate_property_record({
        "listing_type": "Sale",
        "price": None,
        "area_sqm": None,
    })
    invalid = validate_property_record({
        "listing_type": "Sale",
        "price": "invalid",
        "area_sqm": "invalid",
    })
    non_positive = validate_property_record({
        "listing_type": "Sale",
        "price": "0",
        "area_sqm": "-10",
    })
    assert "Missing price" in missing["reasons"]
    assert "Missing floor area" in missing["area_issues"]
    assert "Invalid price" in invalid["reasons"]
    assert "Invalid floor area" in invalid["area_issues"]
    assert "Zero or negative price" in non_positive["reasons"]
    assert "Zero or negative floor area" in non_positive["area_issues"]

def test_validation_rejects_non_dictionary_record():
    result = validate_property_record(None)
    assert result["is_valid"] is False
    assert result["reasons"] == ["Invalid property record"]

def test_validation_records_keep_area_issues_separate():
    properties = [
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": None,
        },
        {
            "property_id": "P2",
            "listing_type": "Unknown",
            "price": "200000",
            "area_sqm": "100",
        },
        None,
    ]
    result = validate_property_records(properties)
    assert len(result["valid_records"]) == 1
    assert len(result["rejected_records"]) == 2
    assert result["summary"]["total_records"] == 3
    assert result["summary"]["valid_records"] == 1
    assert result["summary"]["rejected_records"] == 2
    assert result["summary"]["area_issues"]["Missing floor area"] == 1
    assert result["summary"]["rejection_reasons"]["Invalid listing type"] == 1

def test_validation_records_handles_non_list_input():
    result = validate_property_records(None)
    assert result["valid_records"] == []
    assert result["rejected_records"] == []
    assert result["summary"]["total_records"] == 0

def test_validation_summary_display(capsys):
    result = validate_property_records([
        {
            "property_id": "P1",
            "listing_type": "Sale",
            "price": "200000",
            "area_sqm": "100",
        },
        {
            "property_id": "P2",
            "listing_type": "Unknown",
            "price": "200000",
            "area_sqm": None,
        },
    ])
    display_validation_summary(result["summary"])
    output = capsys.readouterr().out
    assert "ANALYTICS DATA VALIDATION SUMMARY" in output
    assert "Total records:" in output
    assert "Valid records:" in output
    assert "Rejected records:" in output



# Analytics menu

def test_analytics_menu_exits_when_exit_option_selected(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "10")
    result = analytics_menu.handle_analytics_menu()
    assert result is None
    assert "Return to Main Menu" in capsys.readouterr().out

def test_analytics_menu_handles_invalid_selection(monkeypatch, capsys):
    inputs = iter(["invalid", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    analytics_menu.handle_analytics_menu()
    output = capsys.readouterr().out
    assert "Invalid selection." in output

def test_analytics_menu_runs_selected_feature(monkeypatch):
    called = []
    def fake_feature():
        called.append(True)
    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        fake_feature
    )
    inputs = iter(["1", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    analytics_menu.handle_analytics_menu()
    assert called == [True]

def test_analytics_menu_handles_file_not_found(monkeypatch, capsys):
    def failing_feature():
        raise FileNotFoundError("Test file not found")
    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        failing_feature
    )
    inputs = iter(["1", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    analytics_menu.handle_analytics_menu()
    output = capsys.readouterr().out
    assert "Unable to run Average Property Prices" in output
    assert "Test file not found" in output

def test_analytics_menu_handles_os_error(monkeypatch, capsys):
    def failing_feature():
        raise OSError("Test operating system error")
    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        failing_feature
    )
    inputs = iter(["1", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    analytics_menu.handle_analytics_menu()
    assert "Test operating system error" in capsys.readouterr().out

def test_analytics_menu_handles_value_error(monkeypatch, capsys):
    def failing_feature():
        raise ValueError("Test invalid value")
    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        failing_feature
    )
    inputs = iter(["1", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    analytics_menu.handle_analytics_menu()
    assert "Test invalid value" in capsys.readouterr().out

def test_run_data_validation_calls_property_loader(monkeypatch):
    called = []
    def fake_loader():
        called.append(True)
        return []
    monkeypatch.setattr(
        analytics_menu,
        "load_processed_properties",
        fake_loader
    )
    analytics_menu.run_data_validation()
    assert called == [True]
