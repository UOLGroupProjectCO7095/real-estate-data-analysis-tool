"""Unit tests for User Story 5: Data Format Standardisation.

Covers all 4 Acceptance Criteria (no duplicates):
1. Identify different formats in property records.
2. Standardise property prices and numerical values.
3. Use consistent formats for dates and locations.
4. Store the standardised records.
"""

import copy
import os
import tempfile
import unittest

from src.data_processing.common import load_properties
from src.data_processing.us5_data_format_standardisation import (
    generate_standardisation_report,
    identify_format_differences,
    standardise_area,
    standardise_date,
    standardise_location,
    standardise_price,
    standardise_property_id,
    standardise_property_type,
    standardise_record,
    standardise_records,
    standardise_room_count,
    standardise_url,
    store_standardised_records,
)


class TestUS5AC1IdentifyDifferentFormats(unittest.TestCase):
    def test_identifies_non_standard_formats_in_records(self):
        records = [
            {
                "property_id": "prop 1001",
                "property_type": "Flat",
                "location": "  leicester le1 ",
                "price": "£320,000",
                "bedrooms": "two",
                "bathrooms": "1",
                "listing_url": "www.rightmove.co.uk/London.html/",
                "listing_date": "01/09/2026",
            }
        ]
        findings = identify_format_differences(records)
        self.assertEqual(len(findings), 1)
        diffs = findings[0]["differences"]
        self.assertEqual(diffs["property_id"], ("prop 1001", "PROP_1001"))
        self.assertEqual(diffs["price"], ("£320,000", 320000.0))
        self.assertEqual(diffs["location"], ("  leicester le1 ", "Leicester LE1"))
        self.assertEqual(diffs["listing_date"], ("01/09/2026", "2026-09-01"))


class TestUS5AC2StandardisePricesAndNumbers(unittest.TestCase):
    def test_standardises_prices_and_room_counts(self):
        self.assertEqual(standardise_price("£320,000"), 320000.0)
        self.assertEqual(standardise_price("450k"), 450000.0)
        self.assertEqual(standardise_price("1.2m"), 1200000.0)
        self.assertEqual(standardise_price("£115 pw"), 115.0)
        self.assertEqual(standardise_room_count("2 bed", "bedrooms"), 2)
        self.assertEqual(standardise_room_count("two", "bedrooms"), 2)
        self.assertEqual(standardise_room_count("1.5", "bathrooms"), 1.5)
        self.assertEqual(standardise_area("72 sqm"), 72.0)
        self.assertEqual(standardise_area("1000 sq ft"), 92.9)


class TestUS5AC3ConsistentDatesAndLocations(unittest.TestCase):
    def test_consistent_dates_locations_and_text_fields(self):
        for raw_date in ("2026-09-01", "01/09/2026", "01-09-2026", "1 September 2026"):
            self.assertEqual(standardise_date(raw_date), "2026-09-01")
        self.assertEqual(standardise_location("  leicester   le1 "), "Leicester LE1")
        self.assertEqual(standardise_location("LONDON wc1"), "London WC1")
        self.assertEqual(standardise_property_id(" prop 1001 "), "PROP_1001")
        self.assertEqual(standardise_property_type("Semi Detached"), "semi-detached")
        self.assertEqual(
            standardise_url("www.rightmove.co.uk/property-to-rent/London.html/"),
            "https://www.rightmove.co.uk/property-to-rent/London.html",
        )


class TestUS5AC4StoreStandardisedRecords(unittest.TestCase):
    def test_stores_standardised_records_to_csv_without_mutating_input(self):
        raw = {
            "property_id": "prop2002",
            "property_type": "Flat",
            "location": "  london central ",
            "price": "£320,000",
            "bedrooms": "two",
            "bathrooms": "1",
            "listing_url": "www.x.com/a/",
            "listing_date": "01/09/2026",
        }
        snapshot = copy.deepcopy(raw)
        standardised, issues = standardise_records([raw])
        self.assertEqual(raw, snapshot)
        self.assertEqual(issues, [])

        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = os.path.join(tmpdir, "standardised_properties.csv")
            saved = store_standardised_records(standardised, output_path=out_path)
            self.assertEqual(saved, out_path)
            self.assertTrue(os.path.exists(saved))
            reloaded = load_properties(saved)
            self.assertEqual(len(reloaded), 1)
            self.assertEqual(reloaded[0]["property_id"], "PROP2002")
            self.assertEqual(reloaded[0]["property_type"], "apartment")
            self.assertEqual(reloaded[0]["location"], "London Central")
            self.assertEqual(reloaded[0]["price"], "320000.0")
            self.assertEqual(reloaded[0]["listing_date"], "2026-09-01")

        self.assertIn("Records with issues    : 1", generate_standardisation_report([raw, {"price": "abc"}]))


if __name__ == "__main__":
    unittest.main()
