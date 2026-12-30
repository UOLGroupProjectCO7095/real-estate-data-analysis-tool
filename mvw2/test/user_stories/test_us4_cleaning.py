"""Unit tests for User Story 4: Property Data Cleaning (4 test cases).

Covers all 4 Acceptance Criteria:
1. Identify incorrect or unnecessary property information.
2. Remove unwanted spaces and characters.
3. Correct data where possible.
4. Store the cleaned property records.
"""

import copy
import os
import tempfile
import unittest

from src.data_processing.common import load_properties
from src.data_processing.us4_property_data_cleaning import (
    clean_records,
    correct_property_data,
    generate_cleaning_report,
    identify_incorrect_or_unnecessary_info,
    impute_room_counts,
    remove_unwanted_spaces_and_characters,
    store_cleaned_records,
)


def rec(**overrides):
    record = {
        "property_id": "PROP1001",
        "property_type": "apartment",
        "location": "London Central",
        "price": "450000",
        "bedrooms": "2",
        "bathrooms": "1.5",
        "listing_url": "https://www.rightmove.co.uk/x.html",
    }
    record.update(overrides)
    return record


class TestUS4AC1IdentifyIncorrectOrUnnecessary(unittest.TestCase):
    def test_identifies_incorrect_values_and_unnecessary_extra_fields(self):
        bad_record = rec(price="-5000", bedrooms="two", location="N/A")
        findings = identify_incorrect_or_unnecessary_info(bad_record)
        self.assertIn("price", findings["incorrect_fields"])
        self.assertIn("bedrooms", findings["incorrect_fields"])
        self.assertIn("location", findings["incorrect_fields"])

        extra_record = rec(debug_note="internal only", scraped_at="2026-01-01")
        extra_findings = identify_incorrect_or_unnecessary_info(extra_record)
        self.assertEqual(set(extra_findings["unnecessary_fields"]), {"debug_note", "scraped_at"})
        self.assertEqual(extra_findings["incorrect_fields"], {})


class TestUS4AC2RemoveUnwantedSpacesAndCharacters(unittest.TestCase):
    def test_removes_spaces_control_chars_and_symbols(self):
        dirty = rec(
            location="  London\t\tCentral!! @# ",
            price=" £450,000 ",
            listing_url="  https://www.rightmove.co.uk/x.html  ",
        )
        cleaned = remove_unwanted_spaces_and_characters(dirty)
        self.assertEqual(cleaned["location"], "London Central")
        self.assertEqual(cleaned["price"], "450000")
        self.assertEqual(cleaned["listing_url"], "https://www.rightmove.co.uk/x.html")


class TestUS4AC3CorrectDataWherePossible(unittest.TestCase):
    def test_corrects_data_and_imputes_missing_rooms_without_mutating_input(self):
        raw = rec(
            price="£320,000",
            bedrooms="3",
            bathrooms="2",
            area_sqm="110 sqm",
            floor_area="N/A",
            extra_col="drop me",
        )
        corrected = correct_property_data(raw)
        self.assertEqual(corrected["price"], 320000.0)
        self.assertEqual(corrected["bedrooms"], 3)
        self.assertEqual(corrected["bathrooms"], 2.0)
        self.assertEqual(corrected["area_sqm"], 110.0)
        self.assertEqual(corrected["floor_area"], 110.0)
        self.assertNotIn("extra_col", corrected)

        records = [rec(), rec(property_id="P2", bedrooms="null", price="£250,000")]
        snapshot = copy.deepcopy(records)
        kept, removed, log = clean_records(records)
        self.assertEqual(records, snapshot)
        self.assertEqual(removed, [])
        self.assertEqual(kept[1]["bedrooms"], 2)
        self.assertEqual(kept[1]["price"], 250000.0)
        self.assertTrue(len(log) >= 2)

        rows = [
            {"property_id": "A", "bedrooms": 1, "bathrooms": 1.0},
            {"property_id": "B", "bedrooms": 3, "bathrooms": 2.0},
            {"property_id": "C", "bedrooms": None, "bathrooms": None},
        ]
        impute_room_counts(rows)
        self.assertEqual(rows[2]["bedrooms"], 2)
        self.assertEqual(rows[2]["bathrooms"], 1.5)


class TestUS4AC4StoreCleanedRecords(unittest.TestCase):
    def test_stores_cleaned_records_to_csv_and_generates_report(self):
        kept, _, _ = clean_records([rec(price="£450,000", extra_col="unused")])
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = os.path.join(tmpdir, "cleaned_properties.csv")
            saved_path = store_cleaned_records(kept, output_path=out_path)
            self.assertEqual(saved_path, out_path)
            self.assertTrue(os.path.exists(saved_path))
            reloaded = load_properties(saved_path)
            self.assertEqual(len(reloaded), 1)
            self.assertEqual(reloaded[0]["property_id"], "PROP1001")
            self.assertEqual(reloaded[0]["price"], "450000.0")
            self.assertNotIn("extra_col", reloaded[0])

        report = generate_cleaning_report([rec(), rec(property_id="", price="")])
        self.assertIn("Records cleaned    : 1", report)
        self.assertIn("Records removed    : 1", report)


if __name__ == "__main__":
    unittest.main()
