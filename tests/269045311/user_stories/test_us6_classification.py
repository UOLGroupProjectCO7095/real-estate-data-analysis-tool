"""Unit tests for User Story 6: Property Category Classification (4 test cases).

Covers all 4 Acceptance Criteria (no duplicates):
1. Identify property types from property records.
2. Classify properties such as houses, flats and apartments.
3. Assign the correct category to each property.
4. Identify properties with missing or unknown categories.
"""

import copy
import unittest

from src.data_processing.us6_property_category_classification import (
    UNCLASSIFIED,
    category_summary,
    classify_category,
    classify_listing_type,
    classify_price_band,
    classify_property,
    classify_records,
    classify_size_band,
    generate_classification_report,
    identify_missing_or_unknown_categories,
    identify_property_types,
)


class TestUS6AC1IdentifyPropertyTypes(unittest.TestCase):
    def test_identifies_property_types_from_records(self):
        records = [
            {"property_id": "P1", "property_type": "  House "},
            {"property_id": "P2", "property_type": "FLAT"},
            {"property_id": "P3", "property_type": ""},
        ]
        result = identify_property_types(records)
        self.assertEqual([r["property_type"] for r in result], ["house", "flat", None])


class TestUS6AC2ClassifyHousesFlatsApartments(unittest.TestCase):
    def test_classifies_common_and_domain_property_types(self):
        self.assertEqual(classify_category("house"), "Residential")
        self.assertEqual(classify_category("flat"), "Residential")
        self.assertEqual(classify_category("apartment"), "Residential")
        self.assertEqual(classify_category("ensuite"), "Student Accommodation")
        self.assertEqual(classify_category("En-Suite"), "Student Accommodation")
        self.assertEqual(classify_category("office"), "Commercial")
        self.assertEqual(classify_category("land"), "Land")


class TestUS6AC3AssignCorrectCategory(unittest.TestCase):
    def test_assigns_category_bands_and_summary_without_mutating_input(self):
        record = {"property_id": "P1", "property_type": "house", "price": 320000, "bedrooms": 3}
        snapshot = copy.deepcopy(record)
        result = classify_property(record)
        self.assertEqual(record, snapshot)
        self.assertEqual(result["category"], "Residential")
        self.assertEqual(result["listing_type"], "Sale")
        self.assertEqual(result["price_band"], "Mid-range")
        self.assertEqual(result["size_band"], "Medium")

        self.assertEqual(classify_listing_type(115), "Rental")
        self.assertEqual(classify_price_band(115), "Budget")
        self.assertEqual(classify_price_band(1_200_000), "Luxury")
        self.assertEqual(classify_size_band(1), "Studio/Single")
        self.assertEqual(classify_size_band(5), "Large")

        records = [
            {"property_id": "P1", "property_type": "apartment", "price": 320000, "bedrooms": 2},
            {"property_id": "P2", "property_type": "ensuite", "price": 115, "bedrooms": 1},
        ]
        summary = category_summary(classify_records(records))
        self.assertEqual(summary["category"], {"Residential": 1, "Student Accommodation": 1})
        self.assertIn("Student Accommodation   : 1", generate_classification_report(records))


class TestUS6AC4MissingOrUnknownCategories(unittest.TestCase):
    def test_identifies_missing_and_unknown_categories(self):
        records = [
            {"property_id": "P1", "property_type": "house"},
            {"property_id": "P2", "property_type": ""},
            {"property_id": "P3", "property_type": None},
            {"property_id": "P4", "property_type": "castle"},
        ]
        flagged = identify_missing_or_unknown_categories(records)
        self.assertEqual([f["property_id"] for f in flagged], ["P2", "P3", "P4"])
        self.assertEqual(flagged[0]["reason"], "missing property type")
        self.assertEqual(flagged[1]["reason"], "missing property type")
        self.assertIn("unknown property type", flagged[2]["reason"])
        self.assertEqual(classify_category("castle"), UNCLASSIFIED)
        self.assertEqual(classify_category(""), UNCLASSIFIED)


if __name__ == "__main__":
    unittest.main()
