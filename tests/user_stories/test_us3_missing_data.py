"""Unit tests for User Story 3: Missing Data Identification."""

import unittest

from src.user_stories.us3_missing_data_identification import (
    completeness_percentage,
    find_missing_fields,
    generate_missing_data_report,
    identify_incomplete_records,
    is_missing,
    missing_field_summary,
)


def rec(**overrides):
    record = {
        "property_id": "PROP1001",
        "property_type": "apartment",
        "location": "London Central",
        "price": "450000",
        "bedrooms": "2",
        "bathrooms": "1",
        "listing_url": "https://www.rightmove.co.uk/x.html",
    }
    record.update(overrides)
    return record


class TestUS3MissingData(unittest.TestCase):
    def test_is_missing(self):
        for value in (None, "", "   ", "N/A", "NULL", "None", "nan", "-", "Unknown", float("nan")):
            self.assertTrue(is_missing(value), repr(value))
        for value in ("0", 0, "London", "studio"):
            self.assertFalse(is_missing(value), repr(value))

    def test_find_missing_fields(self):
        record = rec(price="N/A", location="")
        del record["bathrooms"]
        self.assertEqual(find_missing_fields(record), ["location", "price", "bathrooms"])

    def test_incomplete_summary_completeness_and_report(self):
        records = [rec(), rec(property_id="", price="null")]
        incomplete = identify_incomplete_records(records)
        self.assertEqual(len(incomplete), 1)
        self.assertEqual(incomplete[0]["missing_fields"], ["property_id", "price"])

        summary = missing_field_summary(records)
        self.assertEqual(summary["price"], 1)
        self.assertEqual(summary["property_id"], 1)
        self.assertEqual(completeness_percentage(records), 85.71)
        self.assertIn("85.71%", generate_missing_data_report(records))


if __name__ == "__main__":
    unittest.main()
