# ==============================================================================
# File: tests/test_price_extractor.py
# Purpose: Verifies Sprint 02 User Story 1 (Property Price Extraction) acceptance criteria:
#          identifying price info, extracting numeric prices, storing with matching records,
#          and identifying missing or invalid property prices.
# ==============================================================================

"""Unit tests for src.price_extractor (Sprint 02 - User Story 1)."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.data_collection import extract_collected_property_prices, fetch_raw_collected_data
from src.exceptions import PriceExtractionError
from src.file_storage import write_properties_csv
from src.price_extractor import (
    extract_and_store_prices,
    extract_prices_from_records,
    extract_property_price,
    format_extracted_price,
    format_price_extraction_report,
    identify_price_info,
)


# --- Property Price Extraction Test Suite ---
class TestPriceExtractor(unittest.TestCase):
    # Create a temporary workspace per test case for CSV persistence checks.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)

    # Acceptance Criterion 1: Identify price info across primary field, aliases, and descriptive text.
    def test_identify_price_info_from_fields_and_text(self) -> None:
        field, raw = identify_price_info({"property_id": "P1", "price": "£350,000"})
        self.assertEqual((field, raw), ("price", "£350,000"))

        field_alias, raw_alias = identify_price_info(
            {"property_id": "P2", "asking_price": "$425k"}
        )
        self.assertEqual((field_alias, raw_alias), ("asking_price", "$425k"))

        field_text, raw_text = identify_price_info(
            {"property_id": "P3", "description": "Spacious studio available at £145 pw near campus."}
        )
        self.assertEqual(field_text, "description")
        self.assertIn("£145 pw", raw_text)

        none_field, none_raw = identify_price_info({"property_id": "P4", "location": "London"})
        self.assertIsNone(none_field)
        self.assertIsNone(none_raw)

    # Acceptance Criterion 2: Extract positive numeric prices from currencies, suffixes, and k/m shorthand.
    def test_extract_property_price_formats(self) -> None:
        self.assertEqual(extract_property_price(450000), 450000.0)
        self.assertEqual(extract_property_price("£325,000"), 325000.0)
        self.assertEqual(extract_property_price("$1,250.50 pcm"), 1250.5)
        self.assertEqual(extract_property_price("£135 per week"), 135.0)
        self.assertEqual(extract_property_price("£250k"), 250000.0)
        self.assertEqual(extract_property_price("€1.25m"), 1250000.0)
        self.assertEqual(extract_property_price("Offers over £410,000"), 410000.0)

        self.assertEqual(format_extracted_price(450000.0), "450000")
        self.assertEqual(format_extracted_price(1250.5), "1250.5")

    # Acceptance Criterion 4: Identify missing and invalid property prices cleanly.
    def test_identify_missing_and_invalid_prices(self) -> None:
        for missing_val in (None, "", "   ", "N/A", "TBD", "POA", "unknown", "-"):
            self.assertIsNone(extract_property_price(missing_val))

        for invalid_val in (0, -250, True, float("nan"), float("inf"), "contact agent", "£100k - £200k"):
            self.assertIsNone(extract_property_price(invalid_val))

        records = [
            {"property_id": "VALID_1", "price": "£295,000"},
            {"property_id": "MISS_1", "price": "N/A"},
            {"property_id": "MISS_2", "location": "Leeds"},
            {"property_id": "MISS_3", "price": "POA"},
            {"property_id": "INV_1", "price": "-500"},
            {"property_id": "INV_2", "price": "Contact Agent"},
        ]
        result = extract_prices_from_records(records)
        self.assertEqual(result.total_records, 6)
        self.assertEqual(result.extracted_count, 1)
        self.assertEqual(result.missing_count, 3)  # N/A, missing field, and POA
        self.assertEqual(result.invalid_count, 2)  # -500 and Contact Agent

        issue_map = {issue.property_id: issue.issue_type for issue in result.issues}
        self.assertEqual(issue_map["MISS_1"], "missing")
        self.assertEqual(issue_map["MISS_2"], "missing")
        self.assertEqual(issue_map["MISS_3"], "missing")
        self.assertEqual(issue_map["INV_1"], "invalid")
        self.assertEqual(issue_map["INV_2"], "invalid")

        report = format_price_extraction_report(result)
        self.assertIn("PROPERTY PRICE EXTRACTION REPORT", report)
        self.assertIn("[MISSING] Row #2 (ID: MISS_1)", report)
        self.assertIn("[INVALID] Row #5 (ID: INV_1)", report)

    # Acceptance Criterion 3: Store extracted prices back with their exact matching property records.
    def test_extract_and_store_prices_persists_with_matching_records(self) -> None:
        csv_path = self.tmp / "Data" / "properties.csv"
        write_properties_csv(
            [
                {
                    "property_id": "PROP101",
                    "property_type": "apartment",
                    "location": "London E1",
                    "price": "£450,000",
                    "bedrooms": "2",
                    "bathrooms": "1",
                    "listing_url": "https://example.com/101",
                },
                {
                    "property_id": "PROP102",
                    "property_type": "ensuite",
                    "location": "Leicester LE1",
                    "price": "£135 pw",
                    "bedrooms": "1",
                    "bathrooms": "1",
                    "listing_url": "https://example.com/102",
                },
                {
                    "property_id": "PROP103",
                    "property_type": "house",
                    "location": "Manchester M1",
                    "price": "invalid_price",
                    "bedrooms": "3",
                    "bathrooms": "2",
                    "listing_url": "https://example.com/103",
                },
            ],
            csv_path,
        )

        result = extract_collected_property_prices(source_csv_path=csv_path, persist=True)
        self.assertEqual(result.extracted_count, 2)
        self.assertEqual(result.invalid_count, 1)
        self.assertEqual(result.persisted_count, 3)

        reloaded = fetch_raw_collected_data(csv_path=csv_path)
        by_id = {row["property_id"]: row for row in reloaded}
        self.assertEqual(by_id["PROP101"]["price"], "450000")
        self.assertEqual(by_id["PROP101"]["location"], "London E1")
        self.assertEqual(by_id["PROP102"]["price"], "135")
        self.assertEqual(by_id["PROP102"]["property_type"], "ensuite")
        self.assertEqual(by_id["PROP103"]["price"], "invalid_price")

        with self.assertRaises(PriceExtractionError):
            extract_and_store_prices(source_csv_path=self.tmp / "missing.csv")


if __name__ == "__main__":
    unittest.main()
