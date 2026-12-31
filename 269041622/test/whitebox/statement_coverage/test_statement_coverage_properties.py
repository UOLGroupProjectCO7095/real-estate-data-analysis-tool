"""
Student ID: 269041622
Technique:  White-box - Statement Coverage
Targets:    every menu handler in property_menu.py and its connection to main.py

These tests run the statements that the function-level suites do not reach: the menu
screens and the success messages.
"""

import runpy

import main
import pytest

from src.properties import Property_manager as pm
from src.properties import property_menu as menu


def type_answers(monkeypatch, *answers):
    """Feed answers to input() one at a time."""
    queue = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _="": next(queue))


# Student ID: 269041622 | Target: CSV_FILE path | Statement Coverage
# The real path must use "Data" with a capital D and exist with that exact spelling
def test_data_folder_spelling():
    path = runpy.run_path(pm.__file__)["CSV_FILE"]
    assert path == pm.PROJECT_ROOT / "Data" / "properties.csv"
    assert "Data" in [entry.name for entry in pm.PROJECT_ROOT.iterdir()]
    assert path.is_file()


# Student ID: 269041622 | Target: handle_register (US-4.1) | Statement Coverage
def test_menu_register(monkeypatch, capsys, new_property):
    type_answers(monkeypatch, *new_property.values())
    menu.handle_register()
    assert "property registered!" in capsys.readouterr().out
    assert pm.get_property("P100") is not None


# Student ID: 269041622 | Target: handle_retrieve (US-4.2) | Statement Coverage
def test_menu_retrieve(monkeypatch, capsys):
    type_answers(monkeypatch, "P005")
    menu.handle_retrieve()
    assert "Leicester, West End" in capsys.readouterr().out


# Student ID: 269041622 | Target: search, location and type screens | Statement Coverage
@pytest.mark.parametrize("handler, answer, message", [
    (menu.handle_search, "studio", "1 record(s)"),
    (menu.handle_filter_location, "Leicester", "3 record(s)"),
    (menu.handle_filter_type, "house", "2 record(s)"),
    (menu.handle_filter_type, "villa", "No matching properties found."),
])
def test_menu_queries(monkeypatch, capsys, handler, answer, message):
    type_answers(monkeypatch, answer)
    handler()
    assert message in capsys.readouterr().out


# Student ID: 269041622 | Target: main.main with options 17 to 25 | Statement Coverage
# Every Properties option is started from the real main menu, followed by 0 (Exit).
# 0 is used because the number of the Exit option changes as other modules add options.
@pytest.mark.parametrize("option, answers, message", [
    ("17", ["P100", "house", "York", "100000", "2", "1", "https://example.com/1"], "registered!"),
    ("18", ["P001"], "London Central"),
    ("19", ["P001", "", "", "", "", "", ""], "Nothing changed."),
    ("20", ["P001", "y"], "Property deleted."),
    ("21", ["leicester"], "3 record(s)"),
    ("22", ["London"], "1 record(s)"),
    ("23", ["100", "200"], "2 record(s)"),
    ("24", ["studio"], "1 record(s)"),
    ("25", ["1", "price", "n"], "5 record(s)"),
])
def test_main_menu_options(monkeypatch, capsys, option, answers, message):
    type_answers(monkeypatch, option, *answers, "0")
    main.main()
    output = capsys.readouterr().out
    assert f"  {option}. " in output
    assert message in output
    assert "Goodbye!" in output


# Student ID: 269041622 | Target: Property_manager.py error statements | Statement Coverage
# Runs the statements that reject bad input and unknown IDs (US-4.1 to US-4.4)
def test_rejection_statements(csv_file, new_property):
    assert len(pm.validate_property({})) == 7
    assert len(pm.validate_property(dict.fromkeys(pm.FIELDS, "-1"))) == 6
    assert pm.register_property({}) is False
    assert "price is required" in pm.register_property_with_message({})
    assert pm.register_property(new_property) is True
    assert "already exists" in pm.register_property_with_message(new_property)
    assert pm.register_property(new_property) is False
    assert pm.update_property("P001", {}) is False
    assert pm.update_property("P001", {"garden": "yes"}) is False
    assert pm.update_property("P999", {"price": "1"}) is False
    assert pm.update_property("P001", {"price": "free"}) is False
    assert pm.update_property("P001", {"price": "1"}) is True
    assert pm.delete_property("P999") is False
    csv_file.write_text("wrong,header\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing columns"):
        pm.load_properties()


# Student ID: 269041622 | Target: search, filter, sort and compare | Statement Coverage
# Runs the remaining return and raise statements (US-4.5 to US-4.9)
def test_query_statements(csv_file):
    with open(csv_file, "a", encoding="utf-8") as f:
        f.write("P900,house,York,unknown,2,1,https://example.com/p900\n")
    assert pm.search_properties("") == []
    assert pm.filter_by_location("") == []
    for limits in [(-1, None), (None, -1), (2, 1)]:
        with pytest.raises(ValueError):
            pm.filter_by_price(*limits)
    assert len(pm.filter_by_price(1000, 200000)) == 1
    assert pm.sort_properties("location")[0]["location"] == "Leicester LE1"
    with pytest.raises(ValueError):
        pm.sort_properties("colour")
    assert pm.compare_properties("P001", "P999") is None
    assert [pm.compare_properties(a, b)["cheaper"] for a, b in [
        ("P001", "P900"), ("P001", "P003"), ("P002", "P001"), ("P001", "P002"), ("P001", "P001"),
    ]] == ["not comparable", "not comparable", "first", "second", "equal"]


# Student ID: 269041622 | Target: property_menu.py messages | Statement Coverage
@pytest.mark.parametrize("handler, answers, message", [
    (menu.handle_retrieve, ["P999"], "Property not found."),
    (menu.handle_update, ["P999"], "Property not found."),
    (menu.handle_update, ["P001", "", "", "5", "", "", ""], "Property updated."),
    (menu.handle_update, ["P001", "", "", "-5", "", "", ""], "Property not updated"),
    (menu.handle_delete, ["P999"], "Property not found."),
    (menu.handle_delete, ["P001", "n"], "Nothing deleted."),
    (menu.handle_filter_price, ["", "cheap"], "Invalid price range"),
    (menu.handle_sort_compare, ["2", "P001", "P002"], "Cheaper property: second"),
    (menu.handle_sort_compare, ["2", "P001", "P999"], "Both property IDs must exist."),
    (menu.handle_sort_compare, ["1", "colour", "n"], "Invalid sort field"),
])
def test_menu_messages(monkeypatch, capsys, handler, answers, message):
    type_answers(monkeypatch, *answers)
    handler()
    assert message in capsys.readouterr().out
