"""
Student ID: 269041622
Technique:  Black-box - Category Partition
Targets:    register_property (US-4.1), filter_by_price (US-4.7)

Categories and choices are combined into test frames. [error] choices are tested
once each instead of in every combination, which keeps the number of frames small.

register_property
    Property type : apartment | land | studio
    Bedrooms      : zero | whole number
    Price format  : plain | pound sign and commas
    Database      : empty | has records
    Property ID   : new | duplicate [error]

filter_by_price
    Minimum : none | below all prices | between prices
    Maximum : none | above all prices | between prices
"""

from itertools import product

import pytest

from src.properties import Property_manager as pm

REGISTER_FRAMES = list(product(
    ["apartment", "land", "studio"],
    ["0", "3"],
    [("250000", "250000"), ("£250,000", "250000")],
    ["empty", "has records"],
))


# Student ID: 269041622 | Target: register_property (US-4.1) | Category Partition
# 3 x 2 x 2 x 2 = 24 test frames
@pytest.mark.parametrize("property_type, bedrooms, price, database", REGISTER_FRAMES)
def test_register_frames(new_property, property_type, bedrooms, price, database):
    if database == "empty":
        pm.save_properties([])
    before = pm.load_properties()
    entered, stored = price
    new_property.update(property_type=property_type, bedrooms=bedrooms, price=entered)

    assert pm.register_property(new_property) is True

    after = pm.load_properties()
    assert after[:-1] == before
    assert after[-1]["property_type"] == property_type
    assert after[-1]["bedrooms"] == bedrooms
    assert after[-1]["price"] == stored


# Student ID: 269041622 | Target: register_property (US-4.1) | Category Partition
# Single [error] frame: duplicate ID
def test_register_duplicate_frame(new_property):
    assert pm.register_property(new_property) is True
    assert pm.register_property(new_property) is False
    assert len(pm.load_properties()) == 6


# Student ID: 269041622 | Target: filter_by_price (US-4.7) | Category Partition
# 3 x 3 = 9 test frames. Sample prices: 115, 145, 190000, 320000, 450000
@pytest.mark.parametrize("minimum, maximum, count", [
    (None, None, 5), (None, 999999, 5), (None, 200000, 3),
    (1, None, 5), (1, 999999, 5), (1, 200000, 3),
    (1000, None, 3), (1000, 999999, 3), (1000, 200000, 1),
])
def test_price_filter_frames(minimum, maximum, count):
    assert len(pm.filter_by_price(minimum, maximum)) == count
