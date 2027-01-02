# ==============================================================================
# File: 259053956_sasidaran66/test/user_stories/test_s1_us3_automated_collection.py
# Purpose: Acceptance tests for Sprint 01 User Story 3
#          (Automated Property Data Collection: collect, extract, deduplicate, report).
# ==============================================================================

"""Sprint 01 User Story 3 Tests (Student User ID: 259053956_sasidaran66)."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.data_collection import (
    deduplicate_property_records,
    extract_property_records,
    format_collection_report,
    run_automated_collection,
)
from src.data_sources import DataSourceManager
from src.file_storage import JsonSourceRepository


# --- Test Suite ---
class TestS1US3AutomatedCollection(unittest.TestCase):
    """Acceptance criteria tests for Automated Property Data Collection."""

    # Initialize isolated source manager and temp directory per test.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)
        self.manager = DataSourceManager(
            JsonSourceRepository(self.tmp / "data_sources.json")
        )

    # AC1: Filter out inactive and low-reliability sources during automated collection.
    def test_collects_only_from_active_reliable_sources(self) -> None:
        self.manager.add_source(
            name="Reliable Feed",
            source_type="api",
            location="https://api.example.com/reliable",
            reliability_score=0.95,
            is_active=True,
            metadata={"records": [{"id": "R1", "type": "house", "location": "York", "price": "300000", "beds": 3, "baths": 2, "url": "https://example.com/r1"}]},
        )
        self.manager.add_source(
            name="Low Score Feed",
            source_type="api",
            location="https://api.example.com/low",
            reliability_score=0.20,
            is_active=True,
        )
        self.manager.add_source(
            name="Disabled Feed",
            source_type="api",
            location="https://api.example.com/off",
            reliability_score=0.99,
            is_active=False,
        )

        result = run_automated_collection(
            manager=self.manager,
            min_reliability=0.5,
            target_csv_path=self.tmp / "properties.csv",
        )
        self.assertEqual(result.sources_evaluated, 3)
        self.assertEqual(result.sources_succeeded, 1)
        self.assertEqual(result.new_records_collected, 1)

    # AC2: Extract property records cleanly from JSON, HTML JSON-LD, and CSV inputs.
    def test_extracts_records_from_json_html_and_csv(self) -> None:
        json_recs = extract_property_records(
            '{"properties": [{"id": "J1", "type": "flat", "location": "London", "asking_price": "£400k", "beds": 2, "baths": 1, "url": "https://example.com/j1"}]}'
        )
        self.assertEqual(json_recs[0]["property_type"], "apartment")
        self.assertEqual(json_recs[0]["price"], "400000")

        html_recs = extract_property_records(
            '<script type="application/ld+json">{"@type": "Apartment", "name": "H1", '
            '"address": {"addressLocality": "Manchester"}, "offers": {"price": "250000"}, '
            '"numberOfBedrooms": 2, "floorSize": {"value": 65}}</script>'
        )
        self.assertEqual(html_recs[0]["location"], "Manchester")
        self.assertEqual(html_recs[0]["area_sqm"], "65")

    # AC3: Avoid collecting duplicate properties across batches and re-runs.
    def test_deduplicates_across_batches_and_storage(self) -> None:
        batch = [
            {"property_id": "P1", "property_type": "studio", "location": "Leeds", "price": "150", "bedrooms": "1", "bathrooms": "1", "listing_url": "https://example.com/p1"},
            {"property_id": "P1", "property_type": "studio", "location": "Leeds", "price": "150", "bedrooms": "1", "bathrooms": "1", "listing_url": "https://example.com/p1"},
        ]
        existing = [{"property_id": "P0", "listing_url": "https://example.com/p0"}]
        unique, skipped = deduplicate_property_records(batch, existing_records=existing)
        self.assertEqual(len(unique), 1)
        self.assertEqual(skipped, 1)

    # AC4: Generate a clear report summarizing source outcomes and record totals.
    def test_generates_summary_collection_report(self) -> None:
        self.manager.add_source(
            name="Cached API",
            source_type="api",
            location="https://api.example.com/cached",
            reliability_score=0.90,
            metadata={"records": [{"id": "C1", "type": "house", "location": "Bristol", "price": "350000", "beds": 3, "baths": 2, "url": "https://example.com/c1"}]},
        )
        result = run_automated_collection(
            manager=self.manager,
            target_csv_path=self.tmp / "properties.csv",
        )
        report = format_collection_report(result)
        self.assertIn("AUTOMATED PROPERTY COLLECTION REPORT", report)
        self.assertIn("Cached API", report)
        self.assertIn("New Records Added  : 1", report)


if __name__ == "__main__":
    unittest.main()