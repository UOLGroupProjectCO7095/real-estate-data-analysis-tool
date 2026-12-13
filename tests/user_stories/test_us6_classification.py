"""Unit tests for User Story 6: Property Category Classification."""

import copy
import unittest

from src.user_stories.us6_property_category_classification import (
    UNCLASSIFIED,
    category_summary,
    classify_category,
    classify_listing_type,
    classify_price_band,
    classify_property,
    classify_records,
    classify_size_band,
    generate_classification_report,
)


class TestUS6Classification(unittest.TestCase):
    def test_category_listing_price_and_size_bands(self):
        self.assertEqual(classify_category("apartment"), "Residential")
        self.assertEqual(classify_category("ensuite"), "Student Accommodation")
        self.assertEqual(classify_category("office"), "Commercial")
        self.assertEqual(classify_category("land"), "Land")
        self.assertEqual(classify_category("castle"), UNCLASSIFIED)

        self.assertEqual(classify_listing_type(115), "Rental")
        self.assertEqual(classify_listing_type(450000), "Sale")
        self.assertEqual(classify_price_band(115), "Budget")
        self.assertEqual(classify_price_band(150), "Mid-range")
        self.assertEqual(classify_price_band(240), "Premium")
        self.assertEqual(classify_price_band(1_200_000), "Luxury")

        self.assertEqual(classify_size_band(1), "Studio/Single")
        self.assertEqual(classify_size_band(2), "Small")
        self.assertEqual(classify_size_band(3), "Medium")
        self.assertEqual(classify_size_band(5), "Large")

    def test_classify_property_summary_and_report(self):
        record = {"property_id": "P1", "property_type": "house", "price": 320000, "bedrooms": 3}
        snapshot = copy.deepcopy(record)
        result = classify_property(record)
        self.assertEqual(record, snapshot)
        self.assertEqual(result["category"], "Residential")
        self.assertEqual(result["listing_type"], "Sale")
        self.assertEqual(result["price_band"], "Mid-range")
        self.assertEqual(result["size_band"], "Medium")

        records = [record, {"property_id": "P2", "property_type": "ensuite", "price": 115, "bedrooms": 1}]
        summary = category_summary(classify_records(records))
        self.assertEqual(summary["category"], {"Residential": 1, "Student Accommodation": 1})
        self.assertIn("Student Accommodation   : 1", generate_classification_report(records))


if __name__ == "__main__":
    unittest.main()
