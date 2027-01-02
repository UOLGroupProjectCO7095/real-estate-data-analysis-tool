"""Representative path-coverage tests for the Analytics module (US-01 to US-09).

The Analytics workflows contain loops and data-dependent decisions, so exhaustive
path coverage is not finite in practice. These tests exercise representative
complete paths through the principal success, rejection, empty-data and error
routes.

Run from the repository root:
python -m pytest 259060099_nh353/test/whitebox/path_coverage/test_path_coverage.py --cov=src.analytics --cov-branch --cov-report=term-missing
"""

import builtins
import sys

import pytest

from src.analytics import (
    analytical_report,
    analytics_menu,
    average_price,
    data_validation,
    investment_opportunities,
    location_comparison,
    market_visualisation,
    price_per_sqm,
    property_comparison,
    rental_yield,
)


# ---------------------------------------------------------------------------
# US-01: Average property prices — complete calculation and loading paths
# ---------------------------------------------------------------------------


def test_average_price_path_valid_sale_and_rental_records():
    records = [
        {"listing_type": "Sale", "price": "£120,000"},
        {"listing_type": "Sale", "price": "180000"},
        {"listing_type": "Rental", "price": "250"},
        {"listing_type": "Other", "price": "90"},
        {"listing_type": "Sale", "price": "invalid"},
    ]
    result = average_price.calculate_average_prices(records)
    assert result == {"Sale": 150000.0, "Rental": 250.0}


def test_average_price_path_empty_data_displays_missing_values(capsys):
    result = average_price.calculate_average_prices([])
    average_price.display_average_prices(result)
    output = capsys.readouterr().out
    assert result == {"Sale": None, "Rental": None}
    assert output.count("No valid prices available") == 2


def test_average_price_path_csv_missing_required_field(tmp_path):
    csv_path = tmp_path / "properties.csv"
    csv_path.write_text("property_id,price\nP1,100000\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing columns"):
        average_price.load_processed_properties(csv_path)


# ---------------------------------------------------------------------------
# US-02: Price per square metre — valid and rejected measurement paths
# ---------------------------------------------------------------------------


def test_price_per_sqm_path_valid_sale_and_rental_measurements():
    records = [
        {"property_id": "S1", "listing_type": "Sale", "price": "200000", "area_sqm": "100"},
        {"property_id": "R1", "listing_type": "Rental", "price": "300", "area_sqm": "60"},
        {"property_id": "S2", "listing_type": "Sale", "price": "100000", "area_sqm": "0"},
        {"property_id": "X1", "listing_type": "Other", "price": "100", "area_sqm": "10"},
    ]
    result = price_per_sqm.calculate_price_per_sqm(records)
    assert result["Sale"] == [{"property_id": "S1", "price_per_sqm": 2000.0}]
    assert result["Rental"] == [{"property_id": "R1", "price_per_sqm": 5.0}]


def test_price_per_sqm_path_no_valid_measurements(capsys):
    result = price_per_sqm.calculate_price_per_sqm([
        {"listing_type": "Sale", "price": 100, "area_sqm": None},
        {"listing_type": "Rental", "price": -1, "area_sqm": 20},
    ])
    price_per_sqm.display_price_per_sqm(result)
    assert result == {"Sale": [], "Rental": []}
    assert capsys.readouterr().out.count("No valid area measurements available") == 2


# ---------------------------------------------------------------------------
# US-03: Property comparison — selection, comparison and display paths
# ---------------------------------------------------------------------------


@pytest.fixture
def properties_for_comparison():
    return [
        {"property_id": "S1", "property_type": "Flat", "location": "A", "listing_type": "Sale", "price": "100000"},
        {"property_id": "S2", "property_type": "House", "location": "B", "listing_type": "Sale", "price": "200000"},
        {"property_id": "R1", "property_type": "Flat", "location": "A", "listing_type": "Rental", "price": "200"},
        {"property_id": "R2", "property_type": "House", "location": "B", "listing_type": "Rental", "price": "300"},
        {"property_id": "BAD", "listing_type": "Sale", "price": "unknown"},
    ]


def test_property_comparison_path_valid_sale_comparison(properties_for_comparison, capsys):
    result = property_comparison.compare_property_prices(
        properties_for_comparison, ["S1", "S2"]
    )
    property_comparison.display_property_comparison(result)
    output = capsys.readouterr().out
    assert result["difference"] == 100000
    assert result["highest"]["property_id"] == "S2"
    assert "Price difference" in output


def test_property_comparison_path_valid_rental_comparison(properties_for_comparison, capsys):
    result = property_comparison.compare_property_prices(
        properties_for_comparison, ["R1", "R2"]
    )
    property_comparison.display_property_comparison(result)
    assert result["listing_type"] == "Rental"
    assert "weekly rent" in capsys.readouterr().out


def test_property_comparison_path_invalid_selection_and_workflow(monkeypatch, properties_for_comparison, capsys):
    warnings = property_comparison.validate_property_selection(
        properties_for_comparison, ["UNKNOWN", "BAD", "S1"]
    )
    assert any("not found" in warning for warning in warnings)
    assert any("invalid property price" in warning for warning in warnings)
    assert any("At least two valid properties" in warning for warning in warnings)

    monkeypatch.setattr(
        property_comparison, "load_processed_properties", lambda _path: properties_for_comparison
    )
    monkeypatch.setattr(builtins, "input", lambda _prompt: "S1, R1")
    result = property_comparison.run_property_comparison("ignored.csv")
    assert result is None
    assert "cannot be compared together" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# US-04: Gross rental yield — matching and non-matching listing paths
# ---------------------------------------------------------------------------


def test_rental_yield_path_matching_pair_and_incomplete_pairs():
    records = [
        {"property_id": "A", "listing_type": "Sale", "price": "200000"},
        {"property_id": "A", "listing_type": "Rental", "price": "200"},
        {"property_id": "B", "listing_type": "Sale", "price": "150000"},
        {"property_id": "C", "listing_type": "Rental", "price": "150"},
        {"property_id": "D", "listing_type": "Sale", "price": "100000"},
        {"property_id": "D", "listing_type": "Rental", "price": "-1"},
    ]
    result = rental_yield.get_rental_yield_records(records)
    assert len(result) == 1
    assert result[0]["property_id"] == "A"
    assert result[0]["gross_rental_yield"] == pytest.approx(5.2)


def test_rental_yield_path_workflow_without_and_with_results(monkeypatch, capsys):
    monkeypatch.setattr(rental_yield, "load_property_data", lambda: [])
    assert rental_yield.run_rental_yield_analysis() is None
    assert "No properties have both Sale and Rental listings" in capsys.readouterr().out

    monkeypatch.setattr(rental_yield, "load_property_data", lambda: [
        {"property_id": "A", "listing_type": "Sale", "price": 200000},
        {"property_id": "A", "listing_type": "Rental", "price": 200},
    ])
    assert rental_yield.run_rental_yield_analysis() is None
    assert "Properties analysed: 1" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# US-05: Location comparison — no locations, invalid selection and success
# ---------------------------------------------------------------------------


def test_location_comparison_path_no_available_locations(monkeypatch, capsys):
    monkeypatch.setattr(location_comparison, "load_processed_properties", lambda _path: [])
    assert location_comparison.run_location_comparison("ignored.csv") == {}
    assert "No locations are available" in capsys.readouterr().out


def test_location_comparison_path_invalid_then_valid_selection(monkeypatch, capsys):
    records = [
        {"location": "Alpha", "listing_type": "Sale", "price": 100000},
        {"location": "Beta", "listing_type": "Rental", "price": 200},
    ]
    monkeypatch.setattr(location_comparison, "load_processed_properties", lambda _path: records)
    answers = iter(["Alpha", "Alpha|Unknown", "Alpha|Beta"])
    monkeypatch.setattr(builtins, "input", lambda _prompt: next(answers))
    monkeypatch.setattr(location_comparison, "display_location_charts", lambda _results: None)

    assert location_comparison.run_location_comparison("ignored.csv") == {}
    assert location_comparison.run_location_comparison("ignored.csv") == {}
    result = location_comparison.run_location_comparison("ignored.csv")
    assert set(result) == {"Alpha", "Beta"}
    output = capsys.readouterr().out
    assert "at least two locations" in output
    assert "Unknown locations" in output


def test_location_comparison_path_chart_sale_and_rental_only(monkeypatch, capsys):
    shown = []

    class FakePlot:
        def figure(self, **kwargs): shown.append("figure")
        def bar(self, *args): shown.append("bar")
        def title(self, *args): pass
        def xlabel(self, *args): pass
        def ylabel(self, *args): pass
        def xticks(self, *args, **kwargs): pass
        def ticklabel_format(self, *args, **kwargs): pass
        def tight_layout(self): pass
        def show(self): shown.append("show")

    monkeypatch.setitem(sys.modules, "matplotlib.pyplot", FakePlot())
    location_comparison.display_location_charts({
        "Alpha": {"Sale": 100000, "Rental": None},
        "Beta": {"Sale": None, "Rental": 200},
    })
    assert shown.count("show") == 2
    assert capsys.readouterr().out == ""


# ---------------------------------------------------------------------------
# US-06: Investment opportunities — matching and filtering paths
# ---------------------------------------------------------------------------


def _investment_record(location, listing_type, price):
    return {
        "location": location,
        "property_type": "Flat",
        "category": "Residential",
        "listing_type": listing_type,
        "price": price,
    }


def test_investment_path_comparable_group_to_qualifying_opportunity():
    records = [
        _investment_record("Alpha", "Sale", 100000),
        _investment_record("Alpha", "Rental", 200),
        _investment_record("Beta", "Sale", 300000),
        _investment_record("Beta", "Rental", 100),
        _investment_record("Gamma", "Sale", 90000),
    ]
    groups = investment_opportunities.get_comparable_investment_groups(records)
    metrics = investment_opportunities.calculate_investment_metrics(groups)
    result = investment_opportunities.identify_investment_opportunities(
        metrics, maximum_purchase_price=150000, minimum_yield=5
    )
    assert len(result) == 1
    assert result[0]["location"] == "Alpha"


def test_investment_path_no_qualifying_opportunities_and_invalid_criteria(capsys):
    with pytest.raises(ValueError):
        investment_opportunities.identify_investment_opportunities({}, 0, 5)
    result = investment_opportunities.identify_investment_opportunities({
        "A": {"average_sale_price": 200000, "estimated_gross_rental_yield": 2}
    }, 100000, 5)
    investment_opportunities.display_investment_opportunities(result, True)
    assert result == []
    assert "No investment opportunities" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# US-07: Market visualisation — empty, rejected and valid market paths
# ---------------------------------------------------------------------------


def test_market_visualisation_path_empty_and_invalid_dataset(monkeypatch, tmp_path, capsys):
    empty_csv = tmp_path / "empty.csv"
    empty_csv.write_text("price,listing_type,location\n", encoding="utf-8")
    invalid_csv = tmp_path / "invalid.csv"
    invalid_csv.write_text("price,listing_type,location\n100,Other,Alpha\n", encoding="utf-8")
    monkeypatch.setattr(market_visualisation, "load_processed_properties", lambda _path: [])

    assert market_visualisation.run_market_visualisation(empty_csv) == {}
    assert market_visualisation.run_market_visualisation(invalid_csv) == {}
    output = capsys.readouterr().out
    assert "No property data available" in output
    assert "No valid market price data" in output


def test_market_visualisation_path_valid_data(monkeypatch):
    records = [{"location": "Alpha", "listing_type": "Sale", "price": 100000}]
    monkeypatch.setattr(market_visualisation, "load_processed_properties", lambda _path: records)
    monkeypatch.setattr(market_visualisation, "display_location_comparison", lambda *args, **kwargs: None)
    monkeypatch.setattr(market_visualisation, "display_location_charts", lambda _results: None)
    result = market_visualisation.run_market_visualisation("ignored.csv")
    assert result["Alpha"]["Sale"] == 100000


# ---------------------------------------------------------------------------
# US-08: Analytical report — generation, comparison and export paths
# ---------------------------------------------------------------------------


def test_analytical_report_path_without_optional_comparison():
    records = [
        {"property_id": "S1", "listing_type": "Sale", "price": 100000, "area_sqm": 50},
        {"property_id": "S2", "listing_type": "Sale", "price": 150000, "area_sqm": 75},
    ]
    report = analytical_report.generate_analytical_report(records)
    assert report["comparison"] is None
    assert report["average_prices"]["Sale"] == 125000
    assert report["price_per_sqm_summary"]["Sale"]["average"] == 2000


def test_analytical_report_path_with_optional_comparison_and_txt_export(tmp_path):
    records = [
        {"property_id": "S1", "listing_type": "Sale", "price": 100000, "area_sqm": 50},
        {"property_id": "S2", "listing_type": "Sale", "price": 150000, "area_sqm": 75},
    ]
    report = analytical_report.generate_analytical_report(records, ["S1", "S2"])
    assert report["comparison"]["difference"] == 50000
    path = analytical_report.export_report_txt(report, tmp_path / "reports" / "report.txt")
    assert path.exists()
    assert "PROPERTY ANALYTICAL REPORT" in path.read_text(encoding="utf-8")


def test_analytical_report_path_csv_export_with_and_without_results(tmp_path):
    report = {
        "average_prices": {"Sale": None, "Rental": 200},
        "price_per_sqm": {"Sale": [], "Rental": [{"property_id": "R1", "price_per_sqm": 4}]},
        "price_per_sqm_summary": {
            "Sale": {"count": 0, "average": None, "highest": None, "lowest": None},
            "Rental": {"count": 1, "average": 4, "highest": 4, "lowest": 4},
        },
        "comparison": None,
    }
    path = analytical_report.export_report_csv(report, tmp_path / "report.csv")
    content = path.read_text(encoding="utf-8-sig")
    assert "No valid area measurements available" in content
    assert "No comparison available" in content
    assert "R1" in content


# ---------------------------------------------------------------------------
# US-09: Data validation — valid record, rejected record and area-only issue
# ---------------------------------------------------------------------------


def test_data_validation_path_valid_rejected_and_area_issue(capsys):
    records = [
        {"price": "100000", "listing_type": "Sale", "area_sqm": "50"},
        {"price": "bad", "listing_type": "Rental", "area_sqm": "20"},
        {"price": "200", "listing_type": "Rental", "area_sqm": "0"},
        "not-a-record",
    ]
    result = data_validation.validate_property_records(records)
    data_validation.display_validation_summary(result["summary"])
    assert len(result["valid_records"]) == 2
    assert len(result["rejected_records"]) == 2
    assert result["summary"]["area_issues"]["Zero or negative floor area"] == 1
    assert "Invalid property record" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# Analytics menu — exit, invalid option, successful dispatch and handled error
# ---------------------------------------------------------------------------


def test_analytics_menu_path_invalid_then_success_then_exit(monkeypatch, capsys):
    calls = []
    answers = iter(["invalid", "1", "10"])
    monkeypatch.setattr(builtins, "input", lambda _prompt: next(answers))
    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        lambda: calls.append("average-price"),
    )
    analytics_menu.handle_analytics_menu()
    output = capsys.readouterr().out
    assert calls == ["average-price"]
    assert "Invalid selection" in output


def test_analytics_menu_path_handles_feature_exception_then_exits(monkeypatch, capsys):
    answers = iter(["2", "10"])
    monkeypatch.setattr(builtins, "input", lambda _prompt: next(answers))
    monkeypatch.setattr(
        analytics_menu,
        "run_price_per_sqm_analysis",
        lambda: (_ for _ in ()).throw(ValueError("invalid dataset")),
    )
    analytics_menu.handle_analytics_menu()
    assert "Unable to run Price per Square Metre" in capsys.readouterr().out
