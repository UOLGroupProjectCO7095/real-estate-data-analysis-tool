# ==============================================================================
# File: tests/test_location_extractor.py
# Purpose: Unit tests for Sprint 02 User Story 2 (Property Location Extraction),
#          verifying AC1 (identify location), AC2 (extract city/area/postcode),
#          AC3 (store with matching record), and AC4 (flag missing locations).
# ==============================================================================

"""Unit tests for src.location_extractor."""

# --- Imports ---
import csv
from pathlib import Path
import tempfile
import unittest

from src.data_collection import extract_collected_property_locations
from src.exceptions import LocationExtractionError
from src.location_extractor import (
    ExtractedLocation,
    extract_and_store_locations,
    extract_location_details,
    extract_locations_from_records,
    format_location_extraction_report,
    identify_location_info,
)


# --- Property Location Extraction Test Suite ---
class TestLocationExtractor(unittest.TestCase):
    # Acceptance Criterion 1: Identify location data from primary fields, split fields, text, or URL.
    def test_identify_location_info_sources(self) -> None:
        field_name, raw_val = identify_location_info(
            {"property_id": "P1", "location": "Camden, London NW1 8QH"}
        )
        self.assertEqual(field_name, "location")
        self.assertEqual(raw_val, "Camden, London NW1 8QH")

        field_name, raw_val = identify_location_info(
            {
                "property_id": "P2",
                "full_address": "15 Headingley Lane, Leeds LS6 3AA",
            }
        )
        self.assertEqual(field_name, "full_address")
        self.assertEqual(raw_val, "15 Headingley Lane, Leeds LS6 3AA")

        field_name, raw_val = identify_location_info(
            {
                "property_id": "P3",
                "address": {
                    "streetAddress": "10 Deansgate",
                    "addressLocality": "Manchester",
                    "postalCode": "M3 4LQ",
                },
            }
        )
        self.assertEqual(field_name, "address")
        self.assertEqual(raw_val, "10 Deansgate, Manchester, M3 4LQ")

        field_name, raw_val = identify_location_info(
            {
                "property_id": "P4",
                "area": "Edgbaston",
                "city": "Birmingham",
                "postcode": "B15 2TT",
            }
        )
        self.assertEqual(field_name, "area+city+postcode")
        self.assertEqual(raw_val, "Edgbaston, Birmingham, B15 2TT")

        field_name, raw_val = identify_location_info(
            {
                "property_id": "P5",
                "location": "",
                "description": "Bright flat near Oxford city centre OX1 2JD",
            }
        )
        self.assertEqual(field_name, "description")
        self.assertIn("OX1 2JD", raw_val)

        field_name, raw_val = identify_location_info(
            {
                "property_id": "P6",
                "location": "",
                "listing_url": "https://example.com/listings/edinburgh/flat-10",
            }
        )
        self.assertEqual(field_name, "listing_url")
        self.assertEqual(raw_val, "Edinburgh")

        field_name, raw_val = identify_location_info({"property_id": "P7", "bedrooms": "2"})
        self.assertIsNone(field_name)
        self.assertIsNone(raw_val)

    # Acceptance Criterion 2: Extract city, area, and UK full/outward postcodes accurately.
    def test_extract_location_details_components(self) -> None:
        details = extract_location_details("Camden Town, London NW1 8QH")
        self.assertIsInstance(details, ExtractedLocation)
        assert details is not None
        self.assertEqual(details.city, "London")
        self.assertEqual(details.area, "Camden Town")
        self.assertEqual(details.postcode, "NW1 8QH")
        self.assertEqual(details.formatted_location, "Camden Town, London NW1 8QH")

        # City alias expansion and outward-only postcode handling.
        alias_details = extract_location_details("Didsbury, Mcr M20")
        assert alias_details is not None
        self.assertEqual(alias_details.city, "Manchester")
        self.assertEqual(alias_details.area, "Didsbury")
        self.assertEqual(alias_details.postcode, "M20")

        # Postcode-only input should infer known city from UK outward prefix.
        postcode_only = extract_location_details("ox1 1dp")
        assert postcode_only is not None
        self.assertEqual(postcode_only.city, "Oxford")
        self.assertEqual(postcode_only.postcode, "OX1 1DP")
        self.assertEqual(postcode_only.area, "")

        # Multi-segment non-alias town still extracts area and city cleanly.
        town_details = extract_location_details("10 High Street, Caversham, Reading")
        assert town_details is not None
        self.assertEqual(town_details.area, "10 High Street, Caversham")
        self.assertEqual(town_details.city, "Reading")
        self.assertEqual(town_details.postcode, "")

        # Missing tokens or punctuation-only strings return None.
        for missing_val in (None, "", "N/A", "Unknown", "TBD", "---"):
            self.assertIsNone(extract_location_details(missing_val))

    # Acceptance Criteria 3 & 4: Store extracted details with matching records and flag missing items.
    def test_extract_locations_from_records_and_missing_detection(self) -> None:
        records = [
            {
                "property_id": "PROP101",
                "property_type": "apartment",
                "location": "Clifton, Bristol BS8 4AB",
                "price": "315000",
                "bedrooms": "2",
                "bathrooms": "1",
                "listing_url": "https://example.com/101",
            },
            {
                "property_id": "PROP102",
                "property_type": "house",
                "location": "N/A",
                "price": "280000",
                "bedrooms": "3",
                "bathrooms": "2",
                "listing_url": "https://example.com/102",
            },
            {
                "property_id": "PROP103",
                "property_type": "studio",
                "location": "",
                "price": "150",
                "bedrooms": "1",
                "bathrooms": "1",
                "listing_url": "",
            },
        ]

        result = extract_locations_from_records(records)
        self.assertEqual(result.total_records, 3)
        self.assertEqual(result.extracted_count, 1)
        self.assertEqual(result.missing_count, 2)
        self.assertEqual(result.city_count, 1)
        self.assertEqual(result.area_count, 1)
        self.assertEqual(result.postcode_count, 1)

        first = result.updated_records[0]
        self.assertEqual(first["property_id"], "PROP101")
        self.assertEqual(first["city"], "Bristol")
        self.assertEqual(first["area"], "Clifton")
        self.assertEqual(first["postcode"], "BS8 4AB")
        self.assertEqual(first["location"], "Clifton, Bristol BS8 4AB")

        second = result.updated_records[1]
        self.assertEqual(second["location"], "")
        self.assertEqual(second["city"], "")
        self.assertEqual(len(result.issues), 2)
        self.assertEqual(result.issues[0].property_id, "PROP102")
        self.assertEqual(result.issues[0].issue_type, "missing")
        self.assertEqual(result.issues[1].property_id, "PROP103")

        # Original caller list remains untouched.
        self.assertEqual(records[1]["location"], "N/A")

    # Acceptance Criterion 3: Persist extracted locations and component columns to CSV storage.
    def test_extract_and_store_locations_persists_csv_and_formats_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            source_csv = Path(tmp) / "collected.csv"
            target_csv = Path(tmp) / "with_locations.csv"
            with source_csv.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(
                    handle,
                    fieldnames=[
                        "property_id",
                        "property_type",
                        "location",
                        "price",
                        "bedrooms",
                        "bathrooms",
                        "listing_url",
                    ],
                )
                writer.writeheader()
                writer.writerow(
                    {
                        "property_id": "PROP201",
                        "property_type": "house",
                        "location": "Headingley, Leeds LS6 3AA",
                        "price": "410000",
                        "bedrooms": "4",
                        "bathrooms": "2",
                        "listing_url": "https://example.com/201",
                    }
                )
                writer.writerow(
                    {
                        "property_id": "PROP202",
                        "property_type": "studio",
                        "location": "Unknown",
                        "price": "180",
                        "bedrooms": "1",
                        "bathrooms": "1",
                        "listing_url": "https://example.com/202",
                    }
                )

            dry_result = extract_collected_property_locations(
                source_csv_path=source_csv,
                target_csv_path=target_csv,
                persist=False,
            )
            self.assertEqual(dry_result.persisted_count, 0)
            self.assertFalse(target_csv.exists())

            saved_result = extract_and_store_locations(
                source_csv_path=source_csv,
                target_csv_path=target_csv,
                persist=True,
            )
            self.assertEqual(saved_result.persisted_count, 2)
            self.assertTrue(target_csv.exists())

            with target_csv.open("r", encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["property_id"], "PROP201")
            self.assertEqual(rows[0]["city"], "Leeds")
            self.assertEqual(rows[0]["area"], "Headingley")
            self.assertEqual(rows[0]["postcode"], "LS6 3AA")
            self.assertEqual(rows[1]["city"], "")

            report = format_location_extraction_report(saved_result)
            self.assertIn("PROPERTY LOCATION EXTRACTION REPORT", report)
            self.assertIn("PROP202", report)

    # Verify invalid inputs raise LocationExtractionError.
    def test_error_conditions(self) -> None:
        with self.assertRaises(LocationExtractionError):
            extract_locations_from_records("not-a-list")  # type: ignore[arg-type]

        with self.assertRaises(LocationExtractionError):
            extract_and_store_locations(source_csv_path=Path("non_existent_locations.csv"))


if __name__ == "__main__":
    unittest.main()
