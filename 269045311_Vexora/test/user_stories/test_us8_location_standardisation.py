"""Unit tests for User Story 8: Property Location Standardisation (4 test cases).

Covers all 6 Acceptance Criteria:
1. Retrieve property location information from collected property records.
2. Standardise city and town names.
3. Standardise postcode formats.
4. Standardise property address information.
5. Identify incomplete or inconsistent location information.
6. Display the standardised property location information.
"""

import copy
import unittest

from src.data_processing.us8_property_location_standardisation import (
    display_standardised_locations,
    generate_location_standardisation_report,
    identify_incomplete_or_inconsistent_locations,
    retrieve_property_locations,
    standardise_address,
    standardise_city_or_town,
    standardise_location_record,
    standardise_location_records,
    standardise_postcode,
)


class TestUS8PropertyLocationStandardisation(unittest.TestCase):
    def test_retrieve_locations_and_standardise_city_and_postcode(self):
        records = [
            {"property_id": "P1", "location": "leicester le1", "postcode": "le17rh"},
            {"property_id": "P2", "location": "  LDN ", "city": "ldn"},
        ]
        retrieved = retrieve_property_locations(records)
        self.assertEqual(len(retrieved), 2)
        self.assertEqual(retrieved[0]["raw_location"], "leicester le1")
        self.assertEqual(retrieved[0]["raw_postcode"], "le17rh")

        self.assertEqual(standardise_city_or_town("  leicester "), "Leicester")
        self.assertEqual(standardise_city_or_town("ldn"), "London")
        self.assertEqual(standardise_city_or_town("mcr"), "Manchester")
        self.assertEqual(standardise_city_or_town("newcastle-upon-tyne"), "Newcastle upon Tyne")

        self.assertEqual(standardise_postcode("le17rh"), "LE1 7RH")
        self.assertEqual(standardise_postcode("  sw1a   1aa "), "SW1A 1AA")
        self.assertEqual(standardise_postcode("le1"), "LE1")
        self.assertIsNone(standardise_postcode("INVALID-99999"))

    def test_standardise_address_and_location_records_without_mutating_input(self):
        self.assertEqual(standardise_address("  12b   dover  st. , flat 4 "), "12B Dover Street, Flat 4")
        self.assertEqual(standardise_address("45 queens rd"), "45 Queens Road")

        raw = {
            "property_id": "P1",
            "location": "12 dover st, leicester le1 7rh",
        }
        snapshot = copy.deepcopy(raw)
        result = standardise_location_record(raw)
        self.assertEqual(raw, snapshot)
        self.assertEqual(result["standardised_address"], "12 Dover Street")
        self.assertEqual(result["standardised_city"], "Leicester")
        self.assertEqual(result["standardised_postcode"], "LE1 7RH")
        self.assertEqual(result["location"], "12 Dover Street, Leicester LE1 7RH")

        batch = standardise_location_records([
            {"property_id": "P2", "location": "  manchester m13 "},
            {"property_id": "P3", "city": "cambridge", "area": "central", "postcode": "cb2"},
        ])
        self.assertEqual(batch[0]["standardised_city"], "Manchester")
        self.assertEqual(batch[0]["standardised_postcode"], "M13")
        self.assertEqual(batch[1]["location"], "Central, Cambridge CB2")

    def test_identify_incomplete_or_inconsistent_locations(self):
        records = [
            {"property_id": "P_OK", "location": "Leicester LE1 7RH"},
            {"property_id": "P_EMPTY", "location": "   "},
            {"property_id": "P_NO_CITY", "location": "12 Dover St"},
            {"property_id": "P_MISMATCH", "location": "London LE1 7RH"},
            {"property_id": "P_BAD_PC", "location": "Oxford", "postcode": "99999"},
        ]
        issues = identify_incomplete_or_inconsistent_locations(records)
        by_id = {entry["property_id"]: entry["issues"] for entry in issues}
        self.assertNotIn("P_OK", by_id)
        self.assertIn("missing location information", by_id["P_EMPTY"])
        self.assertTrue(any("missing city or town" in msg for msg in by_id["P_NO_CITY"]))
        self.assertTrue(any("inconsistent city and postcode" in msg for msg in by_id["P_MISMATCH"]))
        self.assertTrue(any("invalid postcode format" in msg for msg in by_id["P_BAD_PC"]))

    def test_display_standardised_locations_and_generate_report(self):
        records = [
            {"property_id": "PROP1", "location": "10 oxford rd, manchester m13 9pl"},
            {"property_id": "PROP2", "location": ""},
        ]
        display = display_standardised_locations(records)
        self.assertIn("PROP1", display)
        self.assertIn("Manchester", display)
        self.assertIn("M13 9PL", display)
        self.assertIn("10 Oxford Road, Manchester M13 9PL", display)

        report = generate_location_standardisation_report(records)
        self.assertIn("Total records evaluated        : 2", report)
        self.assertIn("Incomplete/inconsistent rows   : 1", report)


if __name__ == "__main__":
    unittest.main()
