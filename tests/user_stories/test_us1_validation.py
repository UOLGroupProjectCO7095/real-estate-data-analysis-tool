"""Unit tests for User Story 1: Property Record Validation."""

import unittest

from src.user_stories.us1_property_record_validation import (
    generate_validation_report,
    validate_listing_url,
    validate_location,
    validate_price,
    validate_property_id,
    validate_property_type,
    validate_record,
    validate_records,
    validate_required_fields,
    validate_room_count,
)


def valid_record(**overrides):
    record = {
        "property_id": "PROP1001",
        "property_type": "apartment",
        "location": "London Central",
        "price": "450000",
        "bedrooms": "2",
        "bathrooms": "1.5",
        "listing_url": "https://www.rightmove.co.uk/property-to-rent/London.html",
    }
    record.update(overrides)
    return record


class TestUS1AC1RequiredFields(unittest.TestCase):
    def test_complete_record_has_no_errors(self):
        self.assertEqual(validate_required_fields(valid_record()), [])

    def test_missing_and_empty_fields_reported(self):
        record = valid_record(location="   ")
        del record["price"]
        errors = validate_required_fields(record)
        self.assertIn("missing required field: location", errors)
        self.assertIn("missing required field: price", errors)

    def test_non_dict_record(self):
        self.assertEqual(validate_required_fields(None), ["record must be a dictionary"])


class TestUS1AC2Price(unittest.TestCase):
    def test_valid_prices(self):
        for price in (450000, 115.0, "250000", " 1 "):
            self.assertIsNone(validate_price(price), price)

    def test_zero_and_negative(self):
        self.assertIn("greater than zero", validate_price(0))
        self.assertIn("greater than zero", validate_price("-5000"))

    def test_non_numeric(self):
        self.assertIn("numeric", validate_price("abc"))
        self.assertIn("numeric", validate_price(True))

    def test_boundaries(self):
        self.assertIsNone(validate_price(100_000_000))
        self.assertIsNotNone(validate_price(100_000_001))
        self.assertIsNone(validate_price(1))
        self.assertIsNotNone(validate_price(0.5))


class TestUS1AC3Formats(unittest.TestCase):
    def test_property_id(self):
        self.assertIsNone(validate_property_id("PROP_AMBER_LDN_01"))
        self.assertIsNotNone(validate_property_id("1BAD"))
        self.assertIsNotNone(validate_property_id("P"))

    def test_property_type(self):
        self.assertIsNone(validate_property_type("Apartment"))
        self.assertIsNotNone(validate_property_type("castle"))

    def test_location(self):
        self.assertIsNone(validate_location("Leicester LE1"))
        self.assertIsNotNone(validate_location("123"))

    def test_room_counts(self):
        self.assertIsNone(validate_room_count("0", "bedrooms"))
        self.assertIsNotNone(validate_room_count("1.5", "bedrooms"))
        self.assertIsNone(validate_room_count("1.5", "bathrooms"))
        self.assertIsNotNone(validate_room_count("1.3", "bathrooms"))

    def test_url(self):
        self.assertIsNone(validate_listing_url("https://amberstudent.com/places/x-123"))
        self.assertIsNotNone(validate_listing_url("not-a-url"))


class TestUS1AC4AndAC5(unittest.TestCase):
    def test_split_dataset_and_report(self):
        records = [valid_record(), valid_record(property_id="", price="0"), "not a dict"]
        valid, invalid = validate_records(records)
        self.assertEqual(len(valid), 1)
        self.assertEqual([e["index"] for e in invalid], [1, 2])

        report = generate_validation_report(records[:2])
        self.assertIn("Total records   : 2", report)
        self.assertIn("Invalid records : 1", report)


if __name__ == "__main__":
    unittest.main()
