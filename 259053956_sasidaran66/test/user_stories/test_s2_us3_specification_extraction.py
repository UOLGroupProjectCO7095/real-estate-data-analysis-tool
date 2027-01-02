# ==============================================================================
# File: 259053956_sasidaran66/test/user_stories/test_s2_us3_specification_extraction.py
# Purpose: Acceptance tests for Sprint 02 User Story 3
#          (Property Specification Extraction: bedrooms, bathrooms, property_type).
# ==============================================================================

"""Sprint 02 User Story 3 Tests (Student User ID: 259053956_sasidaran66)."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.file_storage import load_properties_csv
from src.specification_extractor import (
    extract_and_store_specifications,
    extract_specification_details,
    extract_specifications_from_records,
    format_specification_extraction_report,
    identify_specification_info,
)


# --- Test Suite ---
class TestS2US3SpecificationExtraction(unittest.TestCase):
    """Acceptance criteria tests for Property Specification Extraction."""

    # Provision an isolated temporary workspace.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)

    # AC1: Identify specification data across aliases, nested dicts, and descriptive text.
    def test_identify_specification_sources(self) -> None:
        info = identify_specification_info(
            {"details": {"beds": 3, "baths": 1.5}, "summary": "Semi detached family home"}
        )
        self.assertEqual(info["bedrooms"][1], 3)
        self.assertEqual(info["bathrooms"][1], 1.5)
        self.assertEqual(info["property_type"][0], "summary")

    # AC2: Extract bedrooms, bathrooms, and canonical property_type cleanly.
    def test_extract_bedrooms_bathrooms_and_type(self) -> None:
        specs = extract_specification_details(
            {"description": "Two bedroom flat with 1.5 bathrooms"}
        )
        self.assertEqual(specs.bedrooms, 2)
        self.assertEqual(specs.bathrooms, 1.5)
        self.assertEqual(specs.property_type, "apartment")

    # AC3: Persist extracted specifications back to CSV with matching property records.
    def test_store_extracted_specifications_to_csv(self) -> None:
        csv_path = self.tmp / "properties.csv"
        csv_path.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "SPEC1,Semi Detached,Oxford,420000,3 beds,2 baths,https://example.com/spec1\n",
            encoding="utf-8",
        )
        res = extract_and_store_specifications(source_csv_path=csv_path, persist=True)
        self.assertEqual(res.complete_count, 1)
        stored = load_properties_csv(csv_path)
        self.assertEqual(stored[0]["property_type"], "semi-detached")
        self.assertEqual(stored[0]["bedrooms"], "3")
        self.assertEqual(stored[0]["bathrooms"], "2")

    # AC4: Identify missing and partial specification details accurately.
    def test_identify_missing_specifications(self) -> None:
        res = extract_specifications_from_records(
            [
                {"property_id": "SPEC_MISS", "property_type": "N/A", "bedrooms": "", "bathrooms": "N/A"},
                {"property_id": "SPEC_PART", "property_type": "house", "bedrooms": "3", "bathrooms": ""},
            ]
        )
        self.assertEqual(res.missing_count, 1)
        self.assertEqual(res.partial_count, 1)
        report = format_specification_extraction_report(res)
        self.assertIn("PROPERTY SPECIFICATION EXTRACTION REPORT", report)
        self.assertIn("SPEC_MISS", report)


if __name__ == "__main__":
    unittest.main()