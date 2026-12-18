"""
Student ID: 269041622
Technique:  Black-box - Boundary Value Analysis
Targets:    validate_property (US-4.1), filter_by_price (US-4.7), compare_prices (US-4.9)

Values are taken just below, on and just above each limit.
"""

import pytest

from src.properties import Property_manager as pm


def ids(records):
    return [record["property_id"] for record in records]


# Student ID: 269041622 | Target: validate_property (US-4.1) | Boundary Value Analysis
# Boundaries: price > 0, bedrooms >= 0, bathrooms >= 0
@pytest.mark.parametrize("field, value, valid", [
    ("price", "-0.01", False), ("price", "0", False), ("price", "0.01", True),
    ("bedrooms", "-1", False), ("bedrooms", "0", True), ("bedrooms", "1", True),
    ("bathrooms", "-0.5", False), ("bathrooms", "0", True), ("bathrooms", "0.5", True),
])
def test_numeric_limits(new_property, field, value, valid):
    new_property[field] = value
    assert (pm.validate_property(new_property) == []) is valid


# Student ID: 269041622 | Target: validate_property (US-4.1) | Boundary Value Analysis
# The number 0 is a real value and must not be reported as a missing field
def test_zero_as_number_is_not_missing(new_property):
    new_property["bedrooms"] = 0
    assert pm.validate_property(new_property) == []


# Student ID: 269041622 | Target: validate_property (US-4.1) | Boundary Value Analysis
# Boundaries: ID length 3 to 50
@pytest.mark.parametrize("length, valid", [(2, False), (3, True), (50, True), (51, False)])
def test_id_length(new_property, length, valid):
    new_property["property_id"] = "P" * length
    assert (pm.validate_property(new_property) == []) is valid


# Student ID: 269041622 | Target: filter_by_price (US-4.7) | Boundary Value Analysis
# P004 costs exactly 145; both limits are inclusive
@pytest.mark.parametrize("minimum, maximum, found", [
    (144.99, 145, True), (145, 145, True), (145.01, 146, False),
    (144, 144.99, False), (144, 145.01, True),
])
def test_price_limits_are_inclusive(minimum, maximum, found):
    assert ("P004" in ids(pm.filter_by_price(minimum, maximum))) is found


# Student ID: 269041622 | Target: filter_by_price (US-4.7) | Boundary Value Analysis
# Boundaries: limits cannot go below 0, minimum cannot pass maximum
@pytest.mark.parametrize("minimum, maximum", [(-0.01, None), (None, -0.01), (100.01, 100)])
def test_invalid_price_ranges(minimum, maximum):
    with pytest.raises(ValueError, match="limits must be 0 or more"):
        pm.filter_by_price(minimum, maximum)


# Student ID: 269041622 | Target: filter_by_price (US-4.7) | Boundary Value Analysis
def test_zero_limits_are_allowed():
    assert pm.filter_by_price(0, 0) == []
    assert len(pm.filter_by_price(0)) == 5


# Student ID: 269041622 | Target: compare_prices (US-4.9) | Boundary Value Analysis
# Boundary: prices below 5000 are weekly rents, 5000 and above are sale prices
@pytest.mark.parametrize("first, second, expected", [
    (4999.99, 5000, "not comparable"), (5000, 4999.99, "not comparable"),
    (4999.98, 4999.99, "first"), (5000, 5000, "equal"), (5000.01, 5000, "second"),
])
def test_rent_and_sale_boundary(first, second, expected):
    assert pm.compare_prices(first, second) == expected
