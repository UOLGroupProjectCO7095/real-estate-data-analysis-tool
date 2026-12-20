# ==============================================================================
# File: tests/test_specification_extractor.py
# Purpose: Unit tests for Sprint 02 User Story 3 (Property Specification Extraction),
#          verifying AC1 (identify specifications), AC2 (extract bedrooms, bathrooms,
#          and property_type), AC3 (store with matching record), and AC4 (missing specs).
# ==============================================================================

"""Unit tests for src.specification_extractor."""

# --- Imports ---
import csv
from pathlib import Path
import tempfile
import unittest

from src.data_collection import extract_collected_property_specifications
from src.exceptions import SpecificationExtractionError
from src.specification_extractor import (
    ExtractedSpecifications,
    extract_and_store_specifications,
    extract_bathrooms,
    extract_bedrooms,
    extract_property_type,
    extract_specification_details,
    extract_specifications_from_records,
    format_specification_extraction_report,
    identify_specification_info,
)


# --- Property Specification Extraction Test Suite ---
class TestSpecificationExtractor(unittest.TestCase):
    # Acceptance Criterion 1: Identify specification info from direct aliases, nested dicts, and text.
    def test_identify_specification_info_sources(self) -> None:
        direct = identify_specification_info(
            {
                "property_id": "P1",
                "beds": "3",
                "baths": "2",
                "type": "Semi Detached",
            }
        )
        self.assertEqual(direct["bedrooms"], ("beds", "3"))
        self.assertEqual(direct["bathrooms"], ("baths", "2"))
        self.assertEqual(direct["property_type"], ("type", "Semi Detached"))

        nested = identify_specification_info(
            {
                "property_id": "P2",
                "specifications": {
                    "bedroom_count": 2,
                    "bathroom_count": 1.5,
                    "home_type": "flat",
                },
            }
        )
        self.assertEqual(nested["bedrooms"], ("bedroom_count", 2))
        self.assertEqual(nested["bathrooms"], ("bathroom_count", 1.5))
        self.assertEqual(nested["property_type"], ("home_type", "flat"))

        from_text = identify_specification_info(
            {
                "property_id": "P3",
                "bedrooms": "",
                "bathrooms": "N/A",
                "property_type": "",
                "description": "Bright 2-bedroom terraced house with 1.5 bathrooms",
            }
        )
        self.assertEqual(from_text["bedrooms"][0], "description")
        self.assertEqual(from_text["bathrooms"][0], "description")
        self.assertEqual(from_text["property_type"][0], "description")

    # Acceptance Criterion 2: Extract bedrooms, bathrooms, and property_type cleanly.
    def test_extract_bedrooms_bathrooms_and_property_type(self) -> None:
        self.assertEqual(extract_bedrooms(3), 3)
        self.assertEqual(extract_bedrooms("three bedrooms"), 3)
        self.assertEqual(extract_bedrooms("Spacious 2-bed apartment"), 2)
        self.assertEqual(extract_bedrooms("studio"), 0)
        self.assertIsNone(extract_bedrooms(-1))
        self.assertIsNone(extract_bedrooms("2.5"))
        self.assertIsNone(extract_bedrooms(80))
        self.assertIsNone(extract_bedrooms("N/A"))

        self.assertEqual(extract_bathrooms(2), 2.0)
        self.assertEqual(extract_bathrooms("1.5 baths"), 1.5)
        self.assertEqual(extract_bathrooms("two bathrooms"), 2.0)
        self.assertIsNone(extract_bathrooms(-0.5))
        self.assertIsNone(extract_bathrooms(75))
        self.assertIsNone(extract_bathrooms("Unknown"))

        self.assertEqual(extract_property_type("flat"), "apartment")
        self.assertEqual(extract_property_type("Semi Detached"), "semi-detached")
        self.assertEqual(extract_property_type("en suite"), "ensuite")
        self.assertEqual(extract_property_type("Modern 2-bed terraced house"), "terraced")
        self.assertEqual(extract_property_type("TBD"), "")

        combined = extract_specification_details(
            {
                "property_id": "P4",
                "property_type": "studio apartment",
                "bathrooms": "1 bathroom",
            }
        )
        self.assertIsInstance(combined, ExtractedSpecifications)
        self.assertEqual(combined.property_type, "studio")
        self.assertEqual(combined.bedrooms, 0)
        self.assertEqual(combined.bathrooms, 1.0)

    # Acceptance Criteria 3 & 4: Store extracted specs with matching records and identify missing items.
    def test_extract_specifications_from_records_and_missing_detection(self) -> None:
        records = [
            {
                "property_id": "PROP301",
                "property_type": "Semi Detached",
                "location": "Leeds LS6",
                "price": "325000",
                "bedrooms": "3 beds",
                "bathrooms": "1.5 baths",
                "listing_url": "https://example.com/301",
            },
            {
                "property_id": "PROP302",
                "property_type": "house",
                "location": "Manchester",
                "price": "280000",
                "bedrooms": "N/A",
                "bathrooms": "",
                "listing_url": "https://example.com/302",
            },
            {
                "property_id": "PROP303",
                "property_type": "???",
                "location": "Bristol",
                "price": "210000",
                "bedrooms": "",
                "bathrooms": "Unknown",
                "listing_url": "https://example.com/303",
            },
        ]

        result = extract_specifications_from_records(records)
        self.assertEqual(result.total_records, 3)
        self.assertEqual(result.complete_count, 1)
        self.assertEqual(result.partial_count, 1)
        self.assertEqual(result.missing_count, 1)
        self.assertEqual(result.bedrooms_extracted, 1)
        self.assertEqual(result.bathrooms_extracted, 1)
        self.assertEqual(result.property_type_extracted, 2)

        first = result.updated_records[0]
        self.assertEqual(first["property_id"], "PROP301")
        self.assertEqual(first["bedrooms"], "3")
        self.assertEqual(first["bathrooms"], "1.5")
        self.assertEqual(first["property_type"], "semi-detached")

        self.assertEqual(len(result.issues), 2)
        self.assertEqual(result.issues[0].property_id, "PROP302")
        self.assertEqual(result.issues[0].missing_fields, ["bedrooms", "bathrooms"])
        self.assertEqual(result.issues[1].property_id, "PROP303")
        self.assertEqual(
            result.issues[1].missing_fields,
            ["bedrooms", "bathrooms", "property_type"],
        )

        # Caller list remains unmutated.
        self.assertEqual(records[0]["bedrooms"], "3 beds")

    # Acceptance Criterion 3: Persist extracted specifications to CSV and format clear report.
    def test_extract_and_store_specifications_persists_csv_and_formats_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            source_csv = Path(tmp) / "collected_specs.csv"
            target_csv = Path(tmp) / "stored_specs.csv"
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
                        "property_id": "PROP401",
                        "property_type": "en suite",
                        "location": "Leicester LE1",
                        "price": "135",
                        "bedrooms": "one",
                        "bathrooms": "1",
                        "listing_url": "https://example.com/401",
                    }
                )
                writer.writerow(
                    {
                        "property_id": "PROP402",
                        "property_type": "TBD",
                        "location": "London NW1",
                        "price": "450000",
                        "bedrooms": "",
                        "bathrooms": "2",
                        "listing_url": "https://example.com/402",
                    }
                )

            dry_result = extract_collected_property_specifications(
                source_csv_path=source_csv,
                target_csv_path=target_csv,
                persist=False,
            )
            self.assertEqual(dry_result.persisted_count, 0)
            self.assertFalse(target_csv.exists())

            saved_result = extract_and_store_specifications(
                source_csv_path=source_csv,
                target_csv_path=target_csv,
                persist=True,
            )
            self.assertEqual(saved_result.persisted_count, 2)
            self.assertTrue(target_csv.exists())

            with target_csv.open("r", encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["property_type"], "ensuite")
            self.assertEqual(rows[0]["bedrooms"], "1")
            self.assertEqual(rows[0]["bathrooms"], "1")
            self.assertEqual(rows[1]["property_type"], "")

            report = format_specification_extraction_report(saved_result)
            self.assertIn("PROPERTY SPECIFICATION EXTRACTION REPORT", report)
            self.assertIn("PROP402", report)

    # Verify invalid inputs raise SpecificationExtractionError.
    def test_error_conditions(self) -> None:
        with self.assertRaises(SpecificationExtractionError):
            extract_specifications_from_records("invalid")  # type: ignore[arg-type]

        with self.assertRaises(SpecificationExtractionError):
            extract_and_store_specifications(source_csv_path=Path("non_existent_specs.csv"))


if __name__ == "__main__":
    unittest.main()
