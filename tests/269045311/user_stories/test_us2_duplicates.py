"""Unit tests for User Story 2: Duplicate Property Detection (4 test cases)."""

import unittest

from src.data_processing.us2_duplicate_property_detection import (
    find_duplicates,
    generate_duplicate_report,
    is_attribute_duplicate,
    is_exact_duplicate,
    is_id_duplicate,
    is_url_duplicate,
    normalise_url,
    remove_duplicates,
)


def rec(**overrides):
    record = {
        "property_id": "PROP1002",
        "property_type": "house",
        "location": "Manchester South",
        "price": "320000",
        "bedrooms": "3",
        "bathrooms": "2",
        "listing_url": "https://www.rightmove.co.uk/property-to-rent/Manchester.html",
    }
    record.update(overrides)
    return record


class TestUS2Duplicates(unittest.TestCase):
    def test_exact_and_property_id_duplicates(self):
        self.assertTrue(is_exact_duplicate(rec(), rec(location="  manchester   SOUTH ")))
        self.assertFalse(is_exact_duplicate(rec(), rec(price="320001")))
        self.assertTrue(is_id_duplicate(rec(), rec(price="1")))
        self.assertFalse(is_id_duplicate(rec(property_id=""), rec(property_id="")))

    def test_url_normalisation_and_url_duplicates(self):
        self.assertEqual(
            normalise_url("HTTP://WWW.RIGHTMOVE.CO.UK/property-to-rent/London.html/?ref=1#top"),
            "rightmove.co.uk/property-to-rent/london.html",
        )
        self.assertTrue(
            is_url_duplicate(rec(), rec(listing_url="rightmove.co.uk/property-to-rent/manchester.html/"))
        )

    def test_attribute_duplicates(self):
        self.assertTrue(is_attribute_duplicate(rec(), rec(property_id="X1", price="£320,000", listing_url="")))
        self.assertTrue(is_attribute_duplicate(rec(), rec(price="320k")))
        self.assertTrue(
            is_attribute_duplicate(
                rec(property_type="Flat", price="115"),
                rec(property_type="apartment", price="£115 pw"),
            )
        )
        self.assertFalse(is_attribute_duplicate(rec(), rec(bedrooms="4")))

    def test_find_remove_duplicates_and_report(self):
        records = [
            rec(),
            rec(),
            rec(property_id="PROP9", price="£320,000"),
            rec(property_id="PROP5", price="999999"),
        ]
        pairs = find_duplicates(records)
        reasons = {(p["index_a"], p["index_b"]): p["reason"] for p in pairs}
        self.assertEqual(reasons[(0, 1)], "exact")
        self.assertEqual(reasons[(0, 2)], "url+attributes")
        self.assertFalse(any(3 in key for key in reasons))

        unique, removed = remove_duplicates(records)
        self.assertEqual(len(unique), 2)
        self.assertEqual(len(removed), 2)
        self.assertIn("Duplicate pairs", generate_duplicate_report(records))


if __name__ == "__main__":
    unittest.main()
