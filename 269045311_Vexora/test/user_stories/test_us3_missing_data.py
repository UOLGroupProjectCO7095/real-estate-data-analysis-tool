"""Unit tests for User Story 3: Missing Data Identification (4 test cases)."""

import unittest

from src.data_processing.us3_missing_data_identification import (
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
    def test_is_missing_recognises_blanks_and_placeholders(self):
        for value in (None, "", "   ", "N/A", "NULL", "None", "nan", "-", "Unknown", float("nan")):
            self.assertTrue(is_missing(value), repr(value))
        for value in ("0", 0, "London", "studio"):
            self.assertFalse(is_missing(value), repr(value))

    def test_find_missing_fields_in_record(self):
        self.assertEqual(find_missing_fields(rec()), [])
        record = rec(price="N/A", location="")
        del record["bathrooms"]
        self.assertEqual(find_missing_fields(record), ["location", "price", "bathrooms"])

    def test_identify_incomplete_records_and_field_summary(self):
        records = [rec(), rec(property_id="", price="null"), rec(location="N/A", price="--")]
        incomplete = identify_incomplete_records(records)
        self.assertEqual(len(incomplete), 2)
        self.assertEqual(incomplete[0]["missing_fields"], ["property_id", "price"])
        self.assertEqual(incomplete[1]["missing_fields"], ["location", "price"])

        summary = missing_field_summary(records)
        self.assertEqual(summary["price"], 2)
        self.assertEqual(summary["property_id"], 1)
        self.assertEqual(summary["location"], 1)

    def test_completeness_percentage_and_missing_data_report(self):
        records = [rec(), rec(property_id="", price="null")]
        self.assertEqual(completeness_percentage([]), 100.0)
        self.assertEqual(completeness_percentage(records), 85.71)
        report = generate_missing_data_report(records)
        self.assertIn("85.71%", report)
        self.assertIn("Incomplete records  : 1", report)


if __name__ == "__main__":
    unittest.main()
