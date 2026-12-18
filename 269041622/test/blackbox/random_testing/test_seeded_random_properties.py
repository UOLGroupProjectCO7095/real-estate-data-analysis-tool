"""
Student ID: 269041622
Technique:  Black-box - Random Testing with a fixed seed
Targets:    register, retrieve, update, delete, search, filter and sort (US-4.1 to US-4.9)

Inputs are random, but the seed is fixed so a failure can be repeated. Results are
checked against a simple Python model or a property that must always hold.
"""

import random
import string

import pytest

from src.properties import Property_manager as pm

SEED = 269041622


def random_record(rng, number):
    return {
        "property_id": f"RND{number}",
        "property_type": rng.choice(["apartment", "house", "studio", "villa", "land"]),
        "location": rng.choice(["Leicester", "London, West", 'Leeds "North"', "York"]),
        "price": str(rng.randint(1, 900000)),
        "bedrooms": str(rng.randint(0, 6)),
        "bathrooms": str(rng.randint(0, 8) / 2),
        "listing_url": f"https://example.com/{number}",
    }


# Student ID: 269041622 | Target: US-4.1 to US-4.4 | Seeded Random Testing
# 300 random operations must leave the CSV equal to a dictionary that had the same changes
def test_random_operations_match_model():
    rng = random.Random(SEED)
    pm.save_properties([])
    model = {}
    for _ in range(300):
        number = rng.randint(1, 25)
        key = f"RND{number}"
        action = rng.choice(["register", "update", "delete", "retrieve"])
        if action == "register":
            record = random_record(rng, number)
            assert pm.register_property(record) is (key not in model)
            model.setdefault(key, record)
        elif action == "update":
            price = str(rng.randint(1, 900000))
            assert pm.update_property(key, {"price": price}) is (key in model)
            if key in model:
                model[key] = {**model[key], "price": price}
        elif action == "delete":
            assert pm.delete_property(key) is (key in model)
            model.pop(key, None)
        else:
            assert pm.get_property(key) == model.get(key)
    assert pm.load_properties() == list(model.values())


# Student ID: 269041622 | Target: filters and sorting (US-4.5 to US-4.9) | Seeded Random Testing
def test_random_queries():
    rng = random.Random(SEED)
    records = [random_record(rng, number) for number in range(200)]
    pm.save_properties(records)
    for _ in range(50):
        low, high = sorted(rng.randint(0, 900000) for _ in range(2))
        expected = [r for r in records if low <= int(r["price"]) <= high]
        assert pm.filter_by_price(low, high) == expected
        kind = rng.choice(["apartment", "house", "studio", "villa", "land"])
        assert pm.filter_by_type(kind) == [r for r in records if r["property_type"] == kind]
        city = rng.choice(["Leicester", "London", "Leeds", "York"])
        assert pm.filter_by_location(city) == [r for r in records if city in r["location"]]
        assert pm.filter_by_location(city) == pm.search_properties(city)
    prices = [int(r["price"]) for r in pm.sort_properties("price")]
    assert prices == sorted(int(r["price"]) for r in records)


# Student ID: 269041622 | Target: register_property (US-4.1) | Seeded Random Testing (fuzzing)
# Random printable text must never crash registration or damage the stored file
@pytest.mark.parametrize("field", pm.FIELDS)
def test_fuzzed_fields(new_property, field):
    rng = random.Random(f"{SEED}-{field}")
    for _ in range(100):
        text = "".join(rng.choices(string.printable, k=rng.randint(0, 15)))
        stored = pm.register_property({**new_property, field: text})
        assert stored is (len(pm.load_properties()) == 6)
        if stored:
            assert pm.load_properties()[-1][field] == pm.clean_record(
                {**new_property, field: text})[field]
            assert pm.delete_property(pm.load_properties()[-1]["property_id"]) is True
