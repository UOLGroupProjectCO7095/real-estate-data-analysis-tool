"""
Student ID: 269041622
Technique:  White-box - Branch Coverage
Targets:    validate_property, load_properties, parse_number, filter_by_price,
            sort_properties and the decisions in property_menu.py

Each decision is taken both ways (True and False).
"""

import pytest

from src.properties import Property_manager as pm
from src.properties import property_menu as menu


def type_answers(monkeypatch, *answers):
    """Feed answers to input() one at a time."""
    queue = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _="": next(queue))


# Student ID: 269041622 | Target: load_properties | Branch Coverage
# Decision "if missing": True for a tab-separated or empty file, False for the sample file
@pytest.mark.parametrize("content", ["", "property_id\tproperty_type\tlocation\nP1\thouse\tYork\n"])
def test_load_rejects_wrong_format(csv_file, content):
    csv_file.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError, match="missing columns: property_id, property_type"):
        pm.load_properties()


# Student ID: 269041622 | Target: load_properties | Branch Coverage
# "row[field] or ''": short rows give empty text. A BOM at the start of the file is ignored
def test_load_short_row_and_bom(csv_file):
    csv_file.write_text(",".join(pm.FIELDS) + "\nP1, house \n", encoding="utf-8-sig")
    assert pm.load_properties() == [{
        "property_id": "P1", "property_type": "house", "location": "", "price": "",
        "bedrooms": "", "bathrooms": "", "listing_url": "",
    }]


# Student ID: 269041622 | Target: parse_number | Branch Coverage
@pytest.mark.parametrize("value, expected", [
    ("£1,200.50", 1200.5), (7, 7.0), ("abc", None), ("", None), ("nan", None), ("inf", None),
])
def test_parse_number(value, expected):
    assert pm.parse_number(value) == expected


# Student ID: 269041622 | Target: validate_property (US-4.1) | Branch Coverage
# "if errors: return errors": missing fields are reported first, and all of them are listed
def test_validate_reports_every_missing_field():
    assert pm.validate_property({}) == [f"{field} is required" for field in pm.FIELDS]


# Student ID: 269041622 | Target: validate_property (US-4.1) | Branch Coverage
# Every later check fails at once, so each error branch is taken in one run
def test_validate_reports_every_invalid_field():
    bad = {"property_id": "1", "property_type": "x", "location": "x", "price": "0",
           "bedrooms": "-1", "bathrooms": "-1", "listing_url": "ftp://x"}
    assert pm.validate_property(bad) == [
        "property_id must start with a letter and have 3-50 letters, digits, _ or -",
        "property_type is not recognised",
        "price must be a number greater than 0",
        "bedrooms must be a whole number, 0 or more",
        "bathrooms must be a number, 0 or more",
        "listing_url must be a full http:// or https:// address",
    ]


# Student ID: 269041622 | Target: filter_by_price, sort_properties | Branch Coverage
# An unreadable price is skipped by the filter and placed last when sorting, both directions
def test_unreadable_price(csv_file):
    with open(csv_file, "a", encoding="utf-8") as f:
        f.write("P900,house,York,unknown,2,1,https://example.com/p900\n")
    assert len(pm.filter_by_price()) == 5
    assert pm.sort_properties("price")[-1]["property_id"] == "P900"
    assert pm.sort_properties("price", True)[-1]["property_id"] == "P900"


# Student ID: 269041622 | Target: property_menu handlers (US-4.2 to US-4.4) | Branch Coverage
@pytest.mark.parametrize("handler", [menu.handle_retrieve, menu.handle_update, menu.handle_delete])
def test_menu_unknown_id(monkeypatch, capsys, handler):
    type_answers(monkeypatch, "P999")
    handler()
    assert "Property not found." in capsys.readouterr().out


# Student ID: 269041622 | Target: handle_update (US-4.3) | Branch Coverage
# Branches: no change / valid change / invalid change
@pytest.mark.parametrize("price, message, stored", [
    ("", "Nothing changed.", "450000"),
    ("460000", "Property updated.", "460000"),
    ("-1", "not updated: price must be", "450000"),
])
def test_menu_update(monkeypatch, capsys, price, message, stored):
    type_answers(monkeypatch, "P001", "", "", price, "", "", "")
    menu.handle_update()
    assert message in capsys.readouterr().out
    assert pm.get_property("P001")["price"] == stored


# Student ID: 269041622 | Target: handle_delete (US-4.4) | Branch Coverage
@pytest.mark.parametrize("answer, remaining", [("y", 4), ("n", 5), ("", 5)])
def test_menu_delete_needs_confirmation(monkeypatch, answer, remaining):
    type_answers(monkeypatch, "P001", answer)
    menu.handle_delete()
    assert len(pm.load_properties()) == remaining


# Student ID: 269041622 | Target: handle_filter_price, ask_limit (US-4.7) | Branch Coverage
# Branches: limits given / left blank / not a number / minimum above maximum
@pytest.mark.parametrize("low, high, message", [
    ("100", "£200", "2 record(s)"), ("", "", "5 record(s)"),
    ("cheap", "", "'cheap' is not a number"), ("500", "100", "Invalid price range"),
])
def test_menu_filter_price(monkeypatch, capsys, low, high, message):
    type_answers(monkeypatch, low, high)
    menu.handle_filter_price()
    assert message in capsys.readouterr().out


# Student ID: 269041622 | Target: handle_sort_compare (US-4.9) | Branch Coverage
# Branches: sort (default, descending, bad column) and compare (found, same, unknown)
@pytest.mark.parametrize("answers, message", [
    (["1", "", ""], "5 record(s)"),
    (["1", "colour", "n"], "Invalid sort field"),
    (["2", "P001", "P002"], "Cheaper property: second"),
    (["2", "P001", "P001"], "Different fields: none"),
    (["2", "P001", "P999"], "Both property IDs must exist."),
])
def test_menu_sort_compare(monkeypatch, capsys, answers, message):
    type_answers(monkeypatch, *answers)
    menu.handle_sort_compare()
    assert message in capsys.readouterr().out


# Student ID: 269041622 | Target: handle_sort_compare (US-4.9) | Branch Coverage
@pytest.mark.parametrize("answer, first_row", [("y", "P001"), ("n", "P003")])
def test_menu_sort_direction(monkeypatch, capsys, answer, first_row):
    type_answers(monkeypatch, "1", "price", answer)
    menu.handle_sort_compare()
    assert capsys.readouterr().out.splitlines()[3].startswith(first_row)


# Student ID: 269041622 | Target: register_property (US-4.1) | Branch Coverage
# Branches: invalid / stored / duplicate, directly and through the message function
def test_register_branches(new_property):
    assert pm.register_property({}) is False
    assert "price is required" in pm.register_property_with_message({})
    assert pm.register_property_with_message(new_property) == "property registered!"
    assert "already exists" in pm.register_property_with_message(new_property)


# Student ID: 269041622 | Target: update_property, delete_property (US-4.3, 4.4) | Branch Coverage
def test_update_and_delete_branches():
    assert pm.update_property("P001", {}) is False
    assert pm.update_property("P001", {"garden": "yes"}) is False
    assert pm.update_property("P999", {"price": "1"}) is False
    assert pm.delete_property("P999") is False


# Student ID: 269041622 | Target: search and location filter (US-4.5, 4.6) | Branch Coverage
@pytest.mark.parametrize("function", [pm.search_properties, pm.filter_by_location])
def test_blank_and_real_search_text(function):
    assert function(" ") == []
    assert len(function("leicester")) == 3


# Student ID: 269041622 | Target: check_price_range, price_in_range (US-4.7) | Branch Coverage
@pytest.mark.parametrize("minimum, maximum, usable", [
    (-1, None, False), (None, -1, False), (2, 1, False), (1, 2, True),
])
def test_check_price_range_branches(minimum, maximum, usable):
    assert pm.check_price_range(minimum, maximum) is usable


# Student ID: 269041622 | Target: price_in_range (US-4.7) | Branch Coverage
@pytest.mark.parametrize("price, inside", [(99, False), (100, True), (201, False)])
def test_price_in_range_branches(price, inside):
    assert pm.price_in_range(price, 100, 200) is inside


# Student ID: 269041622 | Target: search, location and type screens (US-4.5, 4.6, 4.8) | Branch Coverage
@pytest.mark.parametrize("handler, text, message", [
    (menu.handle_search, "studio", "1 record(s)"),
    (menu.handle_filter_location, "London", "1 record(s)"),
    (menu.handle_filter_type, "house", "2 record(s)"),
    (menu.handle_filter_type, "", "No matching properties found."),
])
def test_menu_query_screens(monkeypatch, capsys, handler, text, message):
    type_answers(monkeypatch, text)
    handler()
    assert message in capsys.readouterr().out


# Student ID: 269041622 | Target: sort_properties, compare_properties (US-4.9) | Branch Coverage
def test_sort_and_compare_branches(csv_file):
    with open(csv_file, "a", encoding="utf-8") as f:
        f.write("P900,house,York,unknown,2,1,https://example.com/p900\n")
    assert pm.sort_properties("location")[0]["property_id"] == "P003"
    assert pm.compare_properties("P001", "P900")["cheaper"] == "not comparable"
    assert pm.compare_properties("P001", "P003")["cheaper"] == "not comparable"
    assert pm.compare_properties("P002", "P001")["cheaper"] == "first"


# Student ID: 269041622 | Target: handle_register and show | Branch Coverage
# Loops and both outcomes of "if not records"
def test_menu_register_retrieve_and_empty_table(monkeypatch, capsys, new_property):
    type_answers(monkeypatch, *new_property.values())
    menu.handle_register()
    type_answers(monkeypatch, "P100")
    menu.handle_retrieve()
    menu.show([])
    output = capsys.readouterr().out
    assert "property registered!" in output
    assert "Leeds West" in output
    assert "No matching properties found." in output


# Student ID: 269041622 | Target: load_properties, save_properties | Branch Coverage
# Extra columns added by other modules (area_sqm) must survive register, update and delete,
# and stay in the header even when every record has been deleted
def test_extra_columns_are_kept(csv_file, new_property):
    csv_file.write_text(",".join(pm.FIELDS) + ",area_sqm\n"
                        "P001,house,York,100000,2,1,https://example.com/1,72.5\n"
                        "P002,house,Leeds,200000,3,1,https://example.com/2,90\n", encoding="utf-8")
    assert pm.register_property(new_property) is True
    assert pm.update_property("P001", {"price": "110000"}) is True
    assert pm.delete_property("P002") is True
    assert [(r["property_id"], r["price"], r["area_sqm"]) for r in pm.load_properties()] == [
        ("P001", "110000", "72.5"), ("P100", "220000", "")]
    pm.save_properties([])
    assert csv_file.read_text(encoding="utf-8").strip().endswith("listing_url,area_sqm")


# Student ID: 269041622 | Target: save_properties | Branch Coverage
# "if os.path.exists(CSV_FILE)" False: saving creates the file when it does not exist yet
def test_save_creates_missing_file(csv_file, new_property):
    csv_file.unlink()
    pm.save_properties([pm.clean_record(new_property)])
    assert [r["property_id"] for r in pm.load_properties()] == ["P100"]
