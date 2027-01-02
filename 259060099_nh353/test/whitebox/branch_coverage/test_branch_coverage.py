"""Branch-coverage tests for the Analytics module (US-01 to US-09).

Run from the repository root with:
python -m pytest 259060099_nh353/test/whitebox/branch_coverage/test_branch_coverage.py --cov=src.analytics --cov-branch --cov-report=term-missing
"""

import builtins

import pytest

from src.analytics import average_price, data_validation, price_per_sqm
from src.analytics import property_comparison, rental_yield
from src.analytics import location_comparison, investment_opportunities
from src.analytics import market_visualisation, analytical_report, analytics_menu


# ---------------------------------------------------------------------------
# US-01: Average property prices
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("value, expected", [
    (None, None), (True, None), ("not-a-price", None), ("0", None),
    ("-5", None), ("inf", None), ("nan", None), ("£1,250", 1250.0),
])
def test_average_price_parser_branches(value, expected):
    assert average_price._parse_valid_price(value) == expected


def test_average_prices_skips_non_dict_unknown_type_and_invalid_price():
    records = [
        None,
        {"listing_type": "Other", "price": "100"},
        {"listing_type": "Sale", "price": "invalid"},
        {"listing_type": " sale ", "price": "100"},
        {"listing_type": "RENTAL", "price": "200"},
    ]
    assert average_price.calculate_average_prices(records) == {
        "Sale": 100.0, "Rental": 200.0
    }


def test_average_prices_returns_none_for_empty_categories(capsys):
    result = average_price.calculate_average_prices([])
    average_price.display_average_prices(result)
    assert result == {"Sale": None, "Rental": None}
    assert "No valid prices available" in capsys.readouterr().out


def test_load_processed_properties_rejects_missing_columns(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("property_id,price\nP1,100\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing columns"):
        average_price.load_processed_properties(path)


# ---------------------------------------------------------------------------
# US-09: Shared data validation
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("value, expected", [
    (None, "missing"), ("   ", "missing"), (True, "invalid"),
    ("bad", "invalid"), (float("nan"), "invalid"),
    (0, "non_positive"), (-1, "non_positive"), (1, "valid"),
])
def test_positive_number_status_branches(value, expected):
    assert data_validation._positive_number_status(value) == expected


def test_validate_property_record_non_dictionary():
    result = data_validation.validate_property_record(["not", "a", "dict"])
    assert result["is_valid"] is False
    assert result["reasons"] == ["Invalid property record"]


def test_validate_property_record_all_status_categories():
    result = data_validation.validate_property_record({
        "price": "bad", "listing_type": "Other", "area_sqm": 0
    })
    assert result["is_valid"] is False
    assert "Invalid price" in result["reasons"]
    assert "Invalid listing type" in result["reasons"]
    assert result["area_issues"] == ["Zero or negative floor area"]


def test_validate_records_non_list_and_mixed_records(capsys):
    empty = data_validation.validate_property_records(None)
    assert empty["summary"]["total_records"] == 0
    result = data_validation.validate_property_records([
        {"price": "100", "listing_type": "Sale", "area_sqm": "20"},
        {"price": None, "listing_type": "Rental", "area_sqm": "bad"},
        "bad record",
    ])
    data_validation.display_validation_summary(result["summary"])
    assert len(result["valid_records"]) == 1
    assert len(result["rejected_records"]) == 2
    assert "Missing price" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# US-02: Price per square metre
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("value, expected", [
    (None, None), (False, None), ("bad", None), ("0", None),
    ("-2", None), ("inf", None), ("2,500", 2500.0),
])
def test_price_per_sqm_parser_branches(value, expected):
    assert price_per_sqm._parse_positive_number(value) == expected


def test_price_per_sqm_skips_invalid_records_and_displays_both_categories(capsys):
    records = [
        "not a dict",
        {"listing_type": "Other", "price": 10, "area_sqm": 2},
        {"listing_type": "Sale", "price": 100, "area_sqm": 0},
        {"listing_type": "Sale", "price": 100, "area_sqm": 20},
        {"listing_type": "Rental", "price": 10, "area_sqm": 5},
    ]
    result = price_per_sqm.calculate_price_per_sqm(records)
    price_per_sqm.display_price_per_sqm(result)
    assert result["Sale"][0]["price_per_sqm"] == 5
    assert result["Rental"][0]["price_per_sqm"] == 2
    output = capsys.readouterr().out
    assert "per sqm per week" in output
    assert "No valid area measurements available" not in output


# ---------------------------------------------------------------------------
# US-03: Property comparison
# ---------------------------------------------------------------------------

@pytest.fixture
def comparison_records():
    return [
        {"property_id": "S1", "listing_type": "Sale", "price": "100", "property_type": "Flat", "location": "A"},
        {"property_id": "S2", "listing_type": "Sale", "price": "200", "property_type": "House", "location": "B"},
        {"property_id": "R1", "listing_type": "Rental", "price": "10"},
        {"property_id": "BAD", "listing_type": "Sale", "price": "invalid"},
        {"property_id": "X", "listing_type": "Other", "price": "50"},
    ]


def test_property_selection_reports_unknown_invalid_and_mixed_types(comparison_records):
    warnings = property_comparison.validate_property_selection(
        comparison_records, ["missing", "BAD", "X", "S1", "R1", " "]
    )
    assert any("not found" in item for item in warnings)
    assert any("invalid property price" in item for item in warnings)
    assert any("unsupported" in item for item in warnings)
    assert any("cannot be compared" in item for item in warnings)


def test_property_comparison_returns_none_for_too_few_or_mixed(comparison_records):
    assert property_comparison.compare_property_prices(comparison_records, ["S1"]) is None
    assert property_comparison.compare_property_prices(comparison_records, ["S1", "R1"]) is None


def test_property_comparison_success_and_rental_display(comparison_records, capsys):
    result = property_comparison.compare_property_prices(comparison_records, ["S1", "S2"])
    assert result["difference"] == 100
    property_comparison.display_property_comparison(result)
    rental = property_comparison.compare_property_prices(comparison_records, ["R1", "R1", "S1"])
    assert rental is None
    rental_result = property_comparison.compare_property_prices([
        {"property_id": "R1", "listing_type": "Rental", "price": 10},
        {"property_id": "R2", "listing_type": "Rental", "price": 20},
    ], ["R1", "R2"])
    property_comparison.display_property_comparison(rental_result)
    assert "weekly" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# US-04: Gross rental yield
# ---------------------------------------------------------------------------

def test_rental_yield_calculation_valid_and_invalid_inputs():
    assert rental_yield.calculate_gross_rental_yield(200000, 200) == pytest.approx(5.2)
    assert rental_yield.calculate_gross_rental_yield("bad", 200) is None
    assert rental_yield.calculate_gross_rental_yield(0, 200) is None
    assert rental_yield.calculate_gross_rental_yield(200000, -1) is None


def test_rental_yield_records_all_matching_branches():
    records = [
        {"property_id": "", "listing_type": "Sale", "price": 100},
        {"property_id": "A", "listing_type": "Sale", "price": 100000},
        {"property_id": "B", "listing_type": "Rental", "price": 100},
        {"property_id": "A", "listing_type": "Other", "price": 50},
        {"property_id": "A", "listing_type": "Rental", "price": 200},
        {"property_id": "C", "listing_type": "Sale", "price": 50000},
        {"property_id": "C", "listing_type": "Rental", "price": -1},
    ]
    result = rental_yield.get_rental_yield_records(records)
    assert len(result) == 1
    assert result[0]["property_id"] == "A"


def test_rental_yield_workflow_empty_and_populated(monkeypatch, capsys):
    monkeypatch.setattr(rental_yield, "load_property_data", lambda: [])
    assert rental_yield.run_rental_yield_analysis() is None
    monkeypatch.setattr(rental_yield, "load_property_data", lambda: [
        {"property_id": "A", "listing_type": "Sale", "price": 100000},
        {"property_id": "A", "listing_type": "Rental", "price": 200},
    ])
    rental_yield.run_rental_yield_analysis()
    assert "Properties analysed: 1" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# US-05: Location comparison
# ---------------------------------------------------------------------------

def test_location_averages_selection_and_empty_category_branches():
    records = [
        {"location": "B", "listing_type": "Sale", "price": 100},
        {"location": "A", "listing_type": "Rental", "price": 10},
        {"location": "A", "listing_type": "Other", "price": 50},
        {"location": "", "listing_type": "Sale", "price": 20},
        None,
    ]
    assert location_comparison.get_available_locations(records) == ["A", "B"]
    result = location_comparison.calculate_location_averages(records, ["A", "B", " ", None])
    assert result["A"] == {"Sale": None, "Rental": 10.0}
    assert result["B"] == {"Sale": 100.0, "Rental": None}
    assert location_comparison.calculate_location_averages(records, ["missing"]) == {}


def test_location_display_empty_and_nonempty(capsys):
    location_comparison.display_location_comparison({})
    location_comparison.display_location_comparison({"A": {"Sale": None, "Rental": 10}})
    output = capsys.readouterr().out
    assert "No valid location data" in output
    assert "N/A" in output


def test_location_chart_empty_and_missing_listing_category(monkeypatch, capsys):
    calls = []
    class FakePlot:
        def figure(self, **kwargs): calls.append("figure")
        def bar(self, *args): calls.append("bar")
        def title(self, *args): pass
        def xlabel(self, *args): pass
        def ylabel(self, *args): pass
        def xticks(self, *args, **kwargs): pass
        def ticklabel_format(self, *args, **kwargs): pass
        def tight_layout(self): pass
        def show(self): calls.append("show")
    monkeypatch.setitem(__import__("sys").modules, "matplotlib.pyplot", FakePlot())
    location_comparison.display_location_charts({})
    location_comparison.display_location_charts({"A": {"Sale": 100, "Rental": None}})
    output = capsys.readouterr().out
    assert "No data available" in output
    assert "No valid Rental prices" in output
    assert calls.count("show") == 1


def test_location_workflow_selection_error_and_success(monkeypatch, capsys):
    properties = [
        {"location": "A", "listing_type": "Sale", "price": 100},
        {"location": "B", "listing_type": "Rental", "price": 10},
    ]
    monkeypatch.setattr(location_comparison, "load_processed_properties", lambda _path: properties)
    monkeypatch.setattr(builtins, "input", lambda _prompt: "A")
    assert location_comparison.run_location_comparison("ignored") == {}
    monkeypatch.setattr(builtins, "input", lambda _prompt: "A|Unknown")
    assert location_comparison.run_location_comparison("ignored") == {}
    monkeypatch.setattr(builtins, "input", lambda _prompt: "A|B")
    monkeypatch.setattr(location_comparison, "display_location_charts", lambda _result: None)
    assert set(location_comparison.run_location_comparison("ignored")) == {"A", "B"}
    assert "Unknown locations" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# US-06: Investment opportunities
# ---------------------------------------------------------------------------

def investment_record(location, listing_type, price):
    return {"location": location, "property_type": "Flat", "category": "Residential", "listing_type": listing_type, "price": price}


def test_comparable_groups_skip_invalid_and_require_both_listing_types():
    records = [None, {}, investment_record("A", "Sale", 100),
               investment_record("A", "Rental", 10),
               investment_record("B", "Sale", 100),
               investment_record("", "Rental", 10),
               {**investment_record("C", "Other", 10)}]
    groups = investment_opportunities.get_comparable_investment_groups(records)
    assert list(groups) == [("A", "flat", "residential")]


def test_investment_metrics_skip_missing_valid_prices():
    groups = {
        ("A", "flat", "residential"): {"Sale": [{"price": "bad"}], "Rental": [{"price": 10}]},
        ("B", "flat", "residential"): {"Sale": [{"price": 100}], "Rental": [{"price": 10}]},
    }
    result = investment_opportunities.calculate_investment_metrics(groups)
    assert list(result) == [("B", "flat", "residential")]


@pytest.mark.parametrize("maximum, minimum", [
    ("bad", 1), (0, 1), (-1, 1), (float("inf"), 1), (100, "bad"), (100, -1), (100, float("nan")),
])
def test_investment_criteria_reject_invalid_values(maximum, minimum):
    with pytest.raises(ValueError):
        investment_opportunities.identify_investment_opportunities({}, maximum, minimum)


def test_investment_opportunity_filter_and_display_branches(capsys):
    metrics = {
        "pass": {"location": "A", "property_type": "Flat", "category": "Residential", "average_sale_price": 100, "average_weekly_rent": 10, "estimated_gross_rental_yield": 5, "sale_listing_count": 2, "rental_listing_count": 2},
        "over_budget": {"average_sale_price": 200, "estimated_gross_rental_yield": 8},
        "low_yield": {"average_sale_price": 100, "estimated_gross_rental_yield": 2},
    }
    result = investment_opportunities.identify_investment_opportunities(metrics, 100, 5)
    assert len(result) == 1
    investment_opportunities.display_investment_opportunities([], False)
    investment_opportunities.display_investment_opportunities([], True)
    investment_opportunities.display_investment_opportunities(result)
    output = capsys.readouterr().out
    assert "Insufficient comparable data" in output
    assert "No investment opportunities" in output
    assert "Total investment opportunities found: 1" in output


def test_investment_workflow_success_and_errors(monkeypatch, capsys):
    monkeypatch.setattr(builtins, "input", lambda _prompt: "100000")
    monkeypatch.setattr(investment_opportunities, "load_investment_data", lambda: [])
    assert investment_opportunities.run_investment_opportunities() == []
    monkeypatch.setattr(builtins, "input", lambda _prompt: "bad")
    assert investment_opportunities.run_investment_opportunities() == []
    monkeypatch.setattr(builtins, "input", lambda _prompt: "100\n")
    monkeypatch.setattr(investment_opportunities, "load_investment_data", lambda: (_ for _ in ()).throw(FileNotFoundError("missing")))
    assert investment_opportunities.run_investment_opportunities() == []
    output = capsys.readouterr().out
    assert "Invalid investment criteria" in output
    assert "missing" in output


# ---------------------------------------------------------------------------
# US-07: Market visualisation
# ---------------------------------------------------------------------------

def test_market_visualisation_empty_file_and_invalid_records(monkeypatch, tmp_path, capsys):
    empty = tmp_path / "empty.csv"
    empty.write_text("price,listing_type\n", encoding="utf-8")
    monkeypatch.setattr(market_visualisation, "load_processed_properties", lambda _path: [])
    assert market_visualisation.run_market_visualisation(empty) == {}
    nonempty = tmp_path / "nonempty.csv"
    nonempty.write_text("price,listing_type\n100,Other\n", encoding="utf-8")
    assert market_visualisation.run_market_visualisation(nonempty) == {}
    assert "No property data" in capsys.readouterr().out


def test_market_visualisation_valid_data_and_empty_calculation(monkeypatch):
    records = [{"location": "A", "listing_type": "Sale", "price": 100}]
    monkeypatch.setattr(market_visualisation, "load_processed_properties", lambda _path: records)
    monkeypatch.setattr(market_visualisation, "calculate_location_averages", lambda _records: {"A": {"Sale": 100, "Rental": None}})
    monkeypatch.setattr(market_visualisation, "display_location_comparison", lambda *args, **kwargs: None)
    monkeypatch.setattr(market_visualisation, "display_location_charts", lambda _results: None)
    assert "A" in market_visualisation.run_market_visualisation("ignored")
    monkeypatch.setattr(market_visualisation, "calculate_location_averages", lambda _records: {})
    assert market_visualisation.run_market_visualisation("ignored") == {}


# ---------------------------------------------------------------------------
# US-08: Analytical report
# ---------------------------------------------------------------------------

def make_report(comparison=None, sqm=None, summary=None):
    return {
        "generated_at": "2027-01-02 10:00:00",
        "average_prices": {"Sale": 100, "Rental": None},
        "price_per_sqm": sqm if sqm is not None else {"Sale": [], "Rental": []},
        "comparison": comparison,
        "price_per_sqm_summary": summary if summary is not None else {
            "Sale": {"count": 0, "average": None, "highest": None, "lowest": None},
            "Rental": {"count": 0, "average": None, "highest": None, "lowest": None},
        },
    }


def test_report_summary_empty_and_nonempty_categories():
    result = analytical_report.calculate_price_per_sqm_summary({
        "Sale": [], "Rental": [{"price_per_sqm": 10}, {"price_per_sqm": None}, {"price_per_sqm": 20}]
    })
    assert result["Sale"]["count"] == 0
    assert result["Rental"]["average"] == 15


def test_report_text_comparison_and_no_comparison_branches():
    text = analytical_report.format_report_text(make_report())
    assert "No property comparison" in text
    comparison = {
        "listing_type": "Rental",
        "properties": [{"property_id": "R1", "property_type": "Flat", "location": "A", "price": 10}],
        "highest": {"price": 10}, "lowest": {"price": 10}, "difference": 0,
    }
    report = make_report(comparison, {"Sale": [{"property_id": "S1", "price_per_sqm": 5}], "Rental": []}, {
        "Sale": {"count": 1, "average": 5, "highest": 5, "lowest": 5},
        "Rental": {"count": 0, "average": None, "highest": None, "lowest": None},
    })
    text = analytical_report.format_report_text(report)
    assert "weekly rent" in text
    assert "R1" in text
    assert "Properties analysed: 1" in text


def test_report_exports_txt_and_csv(tmp_path):
    report = make_report()
    txt = analytical_report.export_report_txt(report, tmp_path / "nested" / "report.txt")
    csv_path = analytical_report.export_report_csv(report, tmp_path / "nested" / "report.csv")
    assert txt.exists() and "PROPERTY ANALYTICAL REPORT" in txt.read_text(encoding="utf-8")
    assert csv_path.exists() and "No comparison available" in csv_path.read_text(encoding="utf-8-sig")


def test_report_workflow_empty_invalid_and_both_exports(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(analytical_report, "load_processed_properties", lambda _path: [])
    assert analytical_report.run_analytical_report(tmp_path / "data.csv") is None
    properties = [{"property_id": "S1", "listing_type": "Sale", "price": 100, "area_sqm": 10}]
    monkeypatch.setattr(analytical_report, "load_processed_properties", lambda _path: properties)
    answers = iter(["", "bad"])
    monkeypatch.setattr(builtins, "input", lambda _prompt: next(answers))
    assert analytical_report.run_analytical_report(tmp_path / "data.csv") is None
    answers = iter(["", "1"])
    monkeypatch.setattr(builtins, "input", lambda _prompt: next(answers))
    assert analytical_report.run_analytical_report(tmp_path / "data.csv") is not None
    answers = iter(["S1, S2", "2"])
    monkeypatch.setattr(builtins, "input", lambda _prompt: next(answers))
    analytical_report.run_analytical_report(tmp_path / "data.csv")
    output = capsys.readouterr().out
    assert "No property data" in output
    assert "Invalid export format" in output
    assert "successfully exported" in output


# ---------------------------------------------------------------------------
# Analytics menu
# ---------------------------------------------------------------------------

def test_analytics_menu_exit_invalid_feature_and_caught_errors(monkeypatch, capsys):
    answers = iter(["bad", "1", "2", "10"])
    monkeypatch.setattr(builtins, "input", lambda _prompt: next(answers))
    monkeypatch.setattr(analytics_menu, "run_average_price_analysis", lambda: (_ for _ in ()).throw(ValueError("bad data")))
    monkeypatch.setattr(analytics_menu, "run_price_per_sqm_analysis", lambda: None)
    analytics_menu.handle_analytics_menu()
    output = capsys.readouterr().out
    assert "Invalid selection" in output
    assert "Unable to run Average Property Prices" in output


def test_analytics_menu_file_and_os_errors_are_handled(monkeypatch, capsys):
    answers = iter(["1", "2", "10"])
    monkeypatch.setattr(builtins, "input", lambda _prompt: next(answers))
    monkeypatch.setattr(analytics_menu, "run_average_price_analysis", lambda: (_ for _ in ()).throw(FileNotFoundError("missing")))
    monkeypatch.setattr(analytics_menu, "run_price_per_sqm_analysis", lambda: (_ for _ in ()).throw(OSError("unreadable")))
    analytics_menu.handle_analytics_menu()
    output = capsys.readouterr().out
    assert "missing" in output
    assert "unreadable" in output

# ---------------------------------------------------------------------------
# Additional targeted branch tests: US-01, US-02 and US-03
# ---------------------------------------------------------------------------

class _StringConversionError:
    """Value whose string conversion exercises the parser exception branch."""

    def __str__(self):
        raise ValueError("cannot convert this value to text")


def test_average_price_parser_string_conversion_exception():
    assert average_price._parse_valid_price(_StringConversionError()) is None


def test_average_price_calculation_empty_and_unrecognised_listing_types():
    records = [
        {"price": "100"},
        {"listing_type": None, "price": "200"},
        {"listing_type": "Other", "price": "300"},
        {"listing_type": "Sale", "price": "400"},
    ]
    assert average_price.calculate_average_prices(records) == {
        "Sale": 400.0,
        "Rental": None,
    }


def test_average_price_display_and_workflow(monkeypatch, capsys):
    records = [
        {"listing_type": "Sale", "price": "100"},
        {"listing_type": "Rental", "price": "20"},
    ]
    monkeypatch.setattr(average_price, "load_processed_properties", lambda _path: records)
    result = average_price.run_average_price_analysis("ignored.csv")
    assert result == {"Sale": 100.0, "Rental": 20.0}
    output = capsys.readouterr().out
    assert "Average Property Prices" in output
    assert "per week" in output


def test_price_per_sqm_parser_string_conversion_exception():
    assert price_per_sqm._parse_positive_number(_StringConversionError()) is None


def test_price_per_sqm_display_empty_categories_and_workflow(monkeypatch, capsys):
    empty_results = {"Sale": [], "Rental": []}
    price_per_sqm.display_price_per_sqm(empty_results)
    assert capsys.readouterr().out.count("No valid area measurements available.") == 2

    records = [
        {"property_id": "S1", "listing_type": "Sale", "price": "120000", "area_sqm": "60"},
        {"property_id": "R1", "listing_type": "Rental", "price": "300", "area_sqm": "30"},
    ]
    monkeypatch.setattr(price_per_sqm, "load_processed_properties", lambda _path: records)
    result = price_per_sqm.run_price_per_sqm_analysis("ignored.csv")
    assert result["Sale"][0]["price_per_sqm"] == 2000
    assert result["Rental"][0]["price_per_sqm"] == 10


def test_property_selection_handles_blank_ids_and_empty_available_ids():
    warnings = property_comparison.validate_property_selection(
        [
            {"property_id": "", "listing_type": "Sale", "price": 100},
            {"property_id": "S1", "listing_type": "Sale", "price": 100},
        ],
        [None, "", "  ", "S1"],
    )
    assert any("At least two valid properties" in warning for warning in warnings)


def test_property_comparison_skips_non_dict_blank_duplicate_and_invalid_records():
    records = [
        None,
        {"property_id": "", "listing_type": "Sale", "price": 100},
        {"property_id": "S1", "listing_type": "Sale", "price": 100},
        {"property_id": "S1", "listing_type": "Sale", "price": 100},
        {"property_id": "BADTYPE", "listing_type": "Other", "price": 100},
        {"property_id": "BADPRICE", "listing_type": "Sale", "price": "bad"},
    ]
    assert property_comparison.compare_property_prices(
        records, ["S1", "BADTYPE", "BADPRICE", "", None]
    ) is None


def test_property_comparison_workflow_empty_selection_and_success(monkeypatch, capsys):
    records = [
        {"property_id": "S1", "listing_type": "Sale", "price": 100, "property_type": "Flat", "location": "A"},
        {"property_id": "S2", "listing_type": "Sale", "price": 200, "property_type": "House", "location": "B"},
    ]
    monkeypatch.setattr(property_comparison, "load_processed_properties", lambda _path: records)

    # Empty/one-ID selection exercises the insufficient-selection warning and None display.
    monkeypatch.setattr(builtins, "input", lambda _prompt: "S1")
    assert property_comparison.run_property_comparison("ignored.csv") is None

    # Valid selection exercises the successful workflow and display branches.
    monkeypatch.setattr(builtins, "input", lambda _prompt: "S1, S2")
    result = property_comparison.run_property_comparison("ignored.csv")
    assert result is not None
    assert result["difference"] == 100
    output = capsys.readouterr().out
    assert "Selection warnings" in output
    assert "Price difference" in output
