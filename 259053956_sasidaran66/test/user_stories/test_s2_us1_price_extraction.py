# ==============================================================================
# File: 259053956_sasidaran66/test/user_stories/test_s2_us1_price_extraction.py
# Purpose: Acceptance tests for Sprint 02 User Story 1
#          (Property Price Extraction: identify, extract, store, flag invalid/missing).
# ==============================================================================

"""Sprint 02 User Story 1 Tests (Student User ID: 259053956_sasidaran66)."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.file_storage import load_properties_csv
from src.price_extractor import (
    extract_and_store_prices,
    extract_prices_from_records,
    extract_property_price,
    format_price_extraction_report,
    identify_price_info,
)


# --- Test Suite ---
class TestS2US1PriceExtraction(unittest.TestCase):
    """Acceptance criteria tests for Property Price Extraction."""

    # Set up temporary directory for CSV storage verification.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)

    # AC1: Identify price fields across aliases and embedded descriptive text.
    def test_identify_price_info_fields_and_text(self) -> None:
        field_a, val_a = identify_price_info({"asking_price": "£375,000"})
        self.assertEqual(field_a, "asking_price")
        self.assertEqual(val_a, "£375,000")

        field_b, val_b = identify_price_info({"description": "Modern flat at £1,250 pcm"})
        self.assertEqual(field_b, "description")
        self.assertIn("1,250", str(val_b))

    # AC2: Extract clean positive numerical prices from varied currency/unit formats.
    def test_extract_property_price_formats(self) -> None:
        self.assertEqual(extract_property_price("£450,000"), 450000.0)
        self.assertEqual(extract_property_price("250k"), 250000.0)
        self.assertEqual(extract_property_price("1.25m"), 1250000.0)
        self.assertEqual(extract_property_price("£135 pw"), 135.0)
        self.assertIsNone(extract_property_price("POA"))

    # AC3: Store extracted prices back with their matching CSV property records.
    def test_store_extracted_prices_in_csv(self) -> None:
        csv_path = self.tmp / "properties.csv"
        csv_path.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url,area_sqm,floor_area\n"
            "PROP1,apartment,London,£420k,2,1,https://example.com/1,70.0,70.0\n",
            encoding="utf-8",
        )
        res = extract_and_store_prices(source_csv_path=csv_path, persist=True)
        self.assertEqual(res.extracted_count, 1)
        self.assertEqual(res.persisted_count, 1)

        saved = load_properties_csv(csv_path)
        self.assertEqual(saved[0]["price"], "420000")
        self.assertEqual(saved[0]["area_sqm"], "70.0")

    # AC4: Identify missing and invalid prices and report them clearly.
    def test_identify_missing_and_invalid_prices(self) -> None:
        records = [
            {"property_id": "P_MISS", "price": "N/A"},
            {"property_id": "P_ZERO", "price": "0"},
            {"property_id": "P_NEG", "price": "-100"},
            {"property_id": "P_BAD", "price": "negotiable"},
        ]
        res = extract_prices_from_records(records)
        self.assertEqual(res.missing_count, 1)
        self.assertEqual(res.invalid_count, 3)
        report = format_price_extraction_report(res)
        self.assertIn("PROPERTY PRICE EXTRACTION REPORT", report)
        self.assertIn("P_ZERO", report)


if __name__ == "__main__":
    unittest.main()