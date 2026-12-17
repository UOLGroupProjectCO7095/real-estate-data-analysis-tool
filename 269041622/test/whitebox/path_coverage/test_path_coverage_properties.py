"""
Student ID: 269041622
Technique:  White-box - Path Coverage
Targets:    find_index, update_property (US-4.3), compare_properties, compare_prices (US-4.9)

Each test follows one complete path from the start of a function to a return.
V(G) is the cyclomatic complexity (number of decisions + 1).
"""

import pytest

from src.properties import Property_manager as pm


# Student ID: 269041622 | Target: find_index, V(G) = 3 | Path Coverage
# Paths: loop runs 0 times; match on 1st pass; match on a later pass; loop ends, no match
@pytest.mark.parametrize("stored, wanted, expected", [
    ([], "A1", -1), (["A1", "A2"], "A1", 0), (["A1", "A2", "A3"], "a3", 2), (["A1", "A2"], "A9", -1),
])
def test_find_index_paths(stored, wanted, expected):
    assert pm.find_index([{"property_id": i} for i in stored], wanted) == expected


# Student ID: 269041622 | Target: update_property (US-4.3) | Path Coverage
# Paths in source order: empty change / ID change / unknown column / unknown ID / invalid / stored
@pytest.mark.parametrize("property_id, change, expected", [
    ("P001", {}, False),
    ("P001", {"property_id": "P002"}, False),
    ("P001", {"garden": "yes"}, False),
    ("P999", {"price": "100"}, False),
    ("P001", {"price": "free"}, False),
    ("P001", {"price": "£460,000", "property_type": "Flat"}, True),
])
def test_update_property_paths(property_id, change, expected):
    assert pm.update_property(property_id, change) is expected
    record = pm.get_property("P001")
    assert (record["price"], record["property_type"]) == (
        ("460000", "flat") if expected else ("450000", "apartment"))


# Student ID: 269041622 | Target: compare_prices (US-4.9), V(G) = 4 | Path Coverage
@pytest.mark.parametrize("first, second, expected", [
    (100, 200000, "not comparable"), (100, 200, "first"), (200, 100, "second"), (100, 100, "equal"),
])
def test_compare_prices_paths(first, second, expected):
    assert pm.compare_prices(first, second) == expected


# Student ID: 269041622 | Target: compare_properties (US-4.9) | Path Coverage
# Paths: first ID missing / second ID missing / unreadable price on either side / compared
@pytest.mark.parametrize("first, second, expected", [
    ("P999", "P001", None), ("P001", "P999", None),
    ("P900", "P001", "not comparable"), ("P001", "P900", "not comparable"),
    ("P003", "P004", "first"),
])
def test_compare_properties_paths(csv_file, first, second, expected):
    with open(csv_file, "a", encoding="utf-8") as f:
        f.write("P900,house,York,unknown,2,1,https://example.com/p900\n")
    result = pm.compare_properties(first, second)
    assert (result and result["cheaper"]) == expected
