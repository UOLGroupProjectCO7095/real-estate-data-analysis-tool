"""Unit tests for User Story 5: Data Format Standardisation."""

import copy
import unittest

from src.user_stories.us5_data_format_standardisation import (
    generate_standardisation_report,
    standardise_date,
    standardise_location,
    standardise_price,
    standardise_property_id,
    standardise_property_type,
    standardise_record,
    standardise_records,
    standardise_room_count,
    standardise_url,
)


class TestUS5Standardisation(unittest.TestCase):
    def test_property_id_and_type(self):
        self.assertEqual(standardise_property_id(" prop 1001 "), "PROP_1001")
        self.assertEqual(standardise_property_type("Flat"), "apartment")
        self.assertEqual(standardise_property_type("  En-Suite "), "ensuite")
        self.assertEqual(standardise_property_type("Semi Detached"), "semi-detached")

    def test_location_price_rooms_url_date(self):
        self.assertEqual(standardise_location("  leicester   le1 "), "Leicester LE1")
        self.assertEqual(standardise_price("£320,000"), 320000.0)
        self.assertEqual(standardise_price("450k"), 450000.0)
        self.assertEqual(standardise_price("1.2m"), 1200000.0)
        self.assertEqual(standardise_room_count("2 bed", "bedrooms"), 2)
        self.assertEqual(standardise_room_count("two", "bedrooms"), 2)
        self.assertEqual(standardise_room_count("1.5", "bathrooms"), 1.5)
        self.assertEqual(
            standardise_url("www.rightmove.co.uk/property-to-rent/London.html/"),
            "https://www.rightmove.co.uk/property-to-rent/London.html",
        )
        self.assertEqual(standardise_date("01/09/2026"), "2026-09-01")

    def test_record_dataset_and_report(self):
        raw = {
            "property_id": "prop2002",
            "property_type": "Flat",
            "location": "  london central ",
            "price": "£320,000",
            "bedrooms": "two",
            "bathrooms": "1",
            "listing_url": "www.x.com/a/",
        }
        snapshot = copy.deepcopy(raw)
        result, issues = standardise_record(raw)
        self.assertEqual(raw, snapshot)
        self.assertEqual(issues, [])
        self.assertEqual(result["property_id"], "PROP2002")
        self.assertEqual(result["property_type"], "apartment")

        _, problems = standardise_records([raw, {"property_id": "B2", "price": "abc"}])
        self.assertEqual(len(problems), 1)
        self.assertIn("Records with issues    : 1", generate_standardisation_report([raw, {"price": "abc"}]))


if __name__ == "__main__":
    unittest.main()
