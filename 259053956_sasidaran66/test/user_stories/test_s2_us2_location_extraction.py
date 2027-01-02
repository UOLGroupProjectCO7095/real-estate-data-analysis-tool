# ==============================================================================
# File: 259053956_sasidaran66/test/user_stories/test_s2_us2_location_extraction.py
# Purpose: Acceptance tests for Sprint 02 User Story 2
#          (Property Location Extraction: identify, extract city/area/postcode, store, missing).
# ==============================================================================

"""Sprint 02 User Story 2 Tests (Student User ID: 259053956_sasidaran66)."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.file_storage import load_properties_csv
from src.location_extractor import (
    extract_and_store_locations,
    extract_location_details,
    extract_locations_from_records,
    format_location_extraction_report,
    identify_location_info,
)


# --- Test Suite ---
class TestS2US2LocationExtraction(unittest.TestCase):
    """Acceptance criteria tests for Property Location Extraction."""

    # Create temporary directory per test.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)

    # AC1: Identify location data from fields, split address keys, and descriptive text.
    def test_identify_location_sources(self) -> None:
        field_a, val_a = identify_location_info({"address": {"area": "Clifton", "city": "Bristol", "postalCode": "BS8 1AB"}})
        self.assertEqual(field_a, "address")
        self.assertIn("Bristol", str(val_a))

        field_b, _ = identify_location_info({"description": "Spacious flat in Headingley, Leeds LS6"})
        self.assertEqual(field_b, "description")

    # AC2: Extract city, area, and UK postcode components cleanly.
    def test_extract_city_area_and_postcode(self) -> None:
        details = extract_location_details("Clarendon Park, Leicester LE2 3AB")
        self.assertIsNotNone(details)
        assert details is not None
        self.assertEqual(details.city, "Leicester")
        self.assertEqual(details.area, "Clarendon Park")
        self.assertEqual(details.postcode, "LE2 3AB")

    # AC3: Persist formatted location and city/area/postcode columns with records.
    def test_store_extracted_locations_to_csv(self) -> None:
        csv_path = self.tmp / "properties.csv"
        csv_path.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            'PROP1,ensuite,"City Centre, Leicester LE1 7RH",120,1,1,https://example.com/1\n',
            encoding="utf-8",
        )
        res = extract_and_store_locations(source_csv_path=csv_path, persist=True)
        self.assertEqual(res.extracted_count, 1)
        stored = load_properties_csv(csv_path)
        self.assertEqual(stored[0]["city"], "Leicester")
        self.assertEqual(stored[0]["postcode"], "LE1 7RH")

    # AC4: Identify missing location records clearly and include them in the report.
    def test_identify_missing_locations(self) -> None:
        res = extract_locations_from_records(
            [
                {"property_id": "LOC_OK", "location": "London WC1"},
                {"property_id": "LOC_MISS", "location": "Unknown"},
            ]
        )
        self.assertEqual(res.extracted_count, 1)
        self.assertEqual(res.missing_count, 1)
        report = format_location_extraction_report(res)
        self.assertIn("PROPERTY LOCATION EXTRACTION REPORT", report)
        self.assertIn("LOC_MISS", report)


if __name__ == "__main__":
    unittest.main()