"""
Student ID: 269041622
Technique:  Black-box - Equivalence Partitioning
Targets:    all nine Properties user stories (US-4.1 to US-4.9)

The inputs of each function are split into classes that should behave the same way,
and one representative value is tested from each class.
"""

import pytest

from src.properties import Property_manager as pm


def ids(records):
    return [record["property_id"] for record in records]


# Student ID: 269041622 | Target: register_property (US-4.1) | Equivalence Partitioning
# Valid class: complete record with a new ID
def test_register_valid_record(new_property):
    assert pm.register_property(new_property) is True
    stored = pm.get_property("P100")
    assert stored["property_type"] == "apartment"
    assert stored["price"] == "220000"
    assert len(pm.load_properties()) == 6


# Student ID: 269041622 | Target: register_property (US-4.1) | Equivalence Partitioning
# Invalid classes: one bad field at a time
@pytest.mark.parametrize("field, value, reason", [
    ("property_id", "bad id!", "property_id must start"),
    ("property_type", "spaceship", "property_type is not recognised"),
    ("location", "   ", "location is required"),
    ("price", "cheap", "price must be"),
    ("price", "nan", "price must be"),
    ("price", "inf", "price must be"),
    ("bedrooms", "1.5", "bedrooms must be"),
    ("bedrooms", "many", "bedrooms must be"),
    ("bathrooms", "-2", "bathrooms must be"),
    ("bathrooms", "few", "bathrooms must be"),
    ("listing_url", "example.com/p100", "listing_url must be"),
])
def test_register_invalid_field(new_property, field, value, reason):
    new_property[field] = value
    assert pm.register_property(new_property) is False
    assert reason in pm.register_property_with_message(new_property)
    assert len(pm.load_properties()) == 5


# Student ID: 269041622 | Target: register_property (US-4.1) | Equivalence Partitioning
# Invalid class: the ID is already stored, in the same or a different letter case
@pytest.mark.parametrize("duplicate", ["P001", "p001", " P001 "])
def test_register_duplicate_id(new_property, duplicate):
    new_property["property_id"] = duplicate
    assert pm.register_property(new_property) is False
    assert "already exists" in pm.register_property_with_message(new_property)


# Student ID: 269041622 | Target: get_property (US-4.2) | Equivalence Partitioning
# Classes: stored ID, stored ID in another letter case, unknown ID, empty ID
@pytest.mark.parametrize("property_id, location", [
    ("P002", "Manchester South"), (" p002 ", "Manchester South"), ("P999", None), ("", None),
])
def test_get_property(property_id, location):
    record = pm.get_property(property_id)
    assert (record and record["location"]) == location


# Student ID: 269041622 | Target: update_property (US-4.3) | Equivalence Partitioning
# Valid class: existing ID with a valid change; the other fields stay the same
def test_update_valid_change():
    before = pm.load_properties()
    assert pm.update_property("P002", {"price": "330000"}) is True
    after = pm.load_properties()
    assert after[1] == {**before[1], "price": "330000"}
    assert after[:1] + after[2:] == before[:1] + before[2:]


# Student ID: 269041622 | Target: update_property (US-4.3) | Equivalence Partitioning
# Invalid classes: unknown ID, no change, changing the ID, unknown column, bad value
@pytest.mark.parametrize("property_id, change", [
    ("P999", {"price": "1"}),
    ("P002", {}),
    ("P002", {"property_id": "P500"}),
    ("P002", {"colour": "red"}),
    ("P002", {"price": "-5"}),
])
def test_update_rejected(property_id, change):
    before = pm.load_properties()
    assert pm.update_property(property_id, change) is False
    assert pm.load_properties() == before


# Student ID: 269041622 | Target: delete_property (US-4.4) | Equivalence Partitioning
def test_delete_existing_property():
    assert pm.delete_property("p003") is True
    assert ids(pm.load_properties()) == ["P001", "P002", "P004", "P005"]


# Student ID: 269041622 | Target: delete_property (US-4.4) | Equivalence Partitioning
def test_delete_unknown_property():
    assert pm.delete_property("P999") is False
    assert len(pm.load_properties()) == 5


# Student ID: 269041622 | Target: search_properties (US-4.5) | Equivalence Partitioning
# Classes: match on ID, on type, on location, no match, blank keyword
@pytest.mark.parametrize("keyword, expected", [
    ("p004", ["P004"]),
    ("HOUSE", ["P002", "P005"]),
    ("leicester", ["P003", "P004", "P005"]),
    ("castle", []),
    ("  ", []),
])
def test_search(keyword, expected):
    assert ids(pm.search_properties(keyword)) == expected


# Student ID: 269041622 | Target: filter_by_location (US-4.6) | Equivalence Partitioning
# Classes: city, full location, text found only in another column, unknown, blank
@pytest.mark.parametrize("location, expected", [
    ("Leicester", ["P003", "P004", "P005"]),
    ("london central", ["P001"]),
    ("house", []),
    ("Paris", []),
    ("", []),
])
def test_filter_by_location(location, expected):
    assert ids(pm.filter_by_location(location)) == expected


# Student ID: 269041622 | Target: filter_by_price (US-4.7) | Equivalence Partitioning
# Classes: both limits, minimum only, maximum only, no limits, nothing in range
@pytest.mark.parametrize("minimum, maximum, expected", [
    (100000, 350000, ["P002", "P005"]),
    (300000, None, ["P001", "P002"]),
    (None, 500, ["P003", "P004"]),
    (None, None, ["P001", "P002", "P003", "P004", "P005"]),
    (1000, 2000, []),
])
def test_filter_by_price(minimum, maximum, expected):
    assert ids(pm.filter_by_price(minimum, maximum)) == expected


# Student ID: 269041622 | Target: filter_by_type (US-4.8) | Equivalence Partitioning
# Classes: stored type, other letter case, part of a type, unknown, blank
@pytest.mark.parametrize("property_type, expected", [
    ("house", ["P002", "P005"]), ("Studio", ["P004"]), ("hou", []), ("villa", []), ("", []),
])
def test_filter_by_type(property_type, expected):
    assert ids(pm.filter_by_type(property_type)) == expected


# Student ID: 269041622 | Target: sort_properties (US-4.9) | Equivalence Partitioning
# Classes: numeric column, text column, ascending, descending
@pytest.mark.parametrize("field, descending, expected", [
    ("price", False, ["P003", "P004", "P005", "P002", "P001"]),
    ("price", True, ["P001", "P002", "P005", "P004", "P003"]),
    ("location", False, ["P003", "P004", "P005", "P001", "P002"]),
    ("property_id", True, ["P005", "P004", "P003", "P002", "P001"]),
])
def test_sort(field, descending, expected):
    assert ids(pm.sort_properties(field, descending)) == expected


# Student ID: 269041622 | Target: sort_properties (US-4.9) | Equivalence Partitioning
def test_sort_defaults_to_cheapest_first():
    assert ids(pm.sort_properties()) == ["P003", "P004", "P005", "P002", "P001"]


# Student ID: 269041622 | Target: sort_properties (US-4.9) | Equivalence Partitioning
def test_sort_unknown_column():
    with pytest.raises(ValueError, match="cannot sort by 'colour'"):
        pm.sort_properties("colour")


# Student ID: 269041622 | Target: compare_properties (US-4.9) | Equivalence Partitioning
# Classes: first cheaper, second cheaper, same property, rent against sale price
@pytest.mark.parametrize("first, second, cheaper", [
    ("P002", "P001", "first"),
    ("P002", "P005", "second"),
    ("P001", "P001", "equal"),
    ("P003", "P001", "not comparable"),
])
def test_compare_cheaper(first, second, cheaper):
    assert pm.compare_properties(first, second)["cheaper"] == cheaper


# Student ID: 269041622 | Target: compare_properties (US-4.9) | Equivalence Partitioning
def test_compare_lists_different_fields():
    result = pm.compare_properties("P002", "P005")
    assert result["first"]["property_id"] == "P002"
    assert result["second"]["property_id"] == "P005"
    assert result["differences"] == ["location", "price", "bathrooms", "listing_url"]


# Student ID: 269041622 | Target: compare_properties (US-4.9) | Equivalence Partitioning
def test_compare_reports_different_type():
    assert "property_type" in pm.compare_properties("P001", "P002")["differences"]


# Student ID: 269041622 | Target: compare_properties (US-4.9) | Equivalence Partitioning
@pytest.mark.parametrize("first, second", [("P001", "P999"), ("P999", "P001")])
def test_compare_unknown_id(first, second):
    assert pm.compare_properties(first, second) is None
