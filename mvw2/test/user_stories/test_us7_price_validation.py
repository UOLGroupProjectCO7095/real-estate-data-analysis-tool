"""Unit tests for User Story 7: Property Price Validation (4 test cases).

Covers all 6 Acceptance Criteria:
1. Retrieve property prices from collected property records.
2. Validate that property prices contain valid numerical values.
3. Identify zero, negative, or invalid property prices.
4. Identify unusually high or low property prices based on predefined validation rules.
5. Flag invalid property prices for further review.
6. Allow only valid property prices to be used in further analysis.
"""

import copy
import unittest

from src.data_processing.us7_property_price_validation import (
    MAX_VALID_PRICE,
    MIN_VALID_PRICE,
    filter_valid_price_records,
    flag_invalid_prices,
    generate_price_validation_report,
    identify_invalid_prices,
    identify_unusual_prices,
    is_valid_numerical_price,
    parse_numerical_price,
    retrieve_property_prices,
)


class TestUS7PropertyPriceValidation(unittest.TestCase):
    def test_retrieve_and_validate_numerical_prices(self):
        records = [
            {"property_id": "P1", "price": "£320,000"},
            {"property_id": "P2", "price": 115.5},
            {"property_id": "P3", "price": "N/A"},
        ]
        retrieved = retrieve_property_prices(records)
        self.assertEqual(len(retrieved), 3)
        self.assertEqual(retrieved[0], {"index": 0, "property_id": "P1", "raw_price": "£320,000"})

        self.assertEqual(parse_numerical_price("£320,000"), 320000.0)
        self.assertEqual(parse_numerical_price("450k"), 450000.0)
        self.assertEqual(parse_numerical_price("£125 pw"), 125.0)
        self.assertTrue(is_valid_numerical_price("250000"))
        self.assertFalse(is_valid_numerical_price("abc"))
        self.assertFalse(is_valid_numerical_price(True))
        self.assertFalse(is_valid_numerical_price(float("nan")))

    def test_identify_zero_negative_and_invalid_prices(self):
        records = [
            {"property_id": "P1", "price": 250000},
            {"property_id": "P2", "price": 0},
            {"property_id": "P3", "price": "-5000"},
            {"property_id": "P4", "price": "free"},
            {"property_id": "P5", "price": "N/A"},
        ]
        invalid = identify_invalid_prices(records)
        reasons_by_id = {item["property_id"]: item["reason"] for item in invalid}
        self.assertNotIn("P1", reasons_by_id)
        self.assertEqual(reasons_by_id["P2"], "zero price")
        self.assertIn("negative price", reasons_by_id["P3"])
        self.assertIn("non-numerical price", reasons_by_id["P4"])
        self.assertEqual(reasons_by_id["P5"], "missing price")

    def test_identify_unusually_high_or_low_prices(self):
        records = [
            {"property_id": "P_LOW", "price": 10.0},
            {"property_id": "P_MIN", "price": MIN_VALID_PRICE},
            {"property_id": "P_OK", "price": 320_000.0},
            {"property_id": "P_MAX", "price": MAX_VALID_PRICE},
            {"property_id": "P_HIGH", "price": 95_000_000.0},
        ]
        unusual = identify_unusual_prices(records)
        reasons_by_id = {item["property_id"]: item["reason"] for item in unusual}
        self.assertEqual(set(reasons_by_id.keys()), {"P_LOW", "P_HIGH"})
        self.assertIn("unusually low price", reasons_by_id["P_LOW"])
        self.assertIn("unusually high price", reasons_by_id["P_HIGH"])

    def test_flag_invalid_prices_and_allow_only_valid_in_analysis(self):
        records = [
            {"property_id": "P1", "price": "£320,000"},
            {"property_id": "P2", "price": -100},
            {"property_id": "P3", "price": 15},
            {"property_id": "P4", "price": "unknown"},
        ]
        snapshot = copy.deepcopy(records)

        flagged_all = flag_invalid_prices(records)
        self.assertEqual(records, snapshot)
        self.assertFalse(flagged_all[0]["flagged_for_review"])
        self.assertTrue(flagged_all[0]["price_valid"])
        self.assertEqual(flagged_all[0]["validated_price"], 320000.0)
        self.assertTrue(all(r["flagged_for_review"] for r in flagged_all[1:]))

        valid_only, rejected = filter_valid_price_records(records)
        self.assertEqual([r["property_id"] for r in valid_only], ["P1"])
        self.assertEqual(valid_only[0]["price"], 320000.0)
        self.assertEqual(len(rejected), 3)

        report = generate_price_validation_report(records)
        self.assertIn("Valid price records     : 1", report)
        self.assertIn("Flagged for review      : 3", report)


if __name__ == "__main__":
    unittest.main()
