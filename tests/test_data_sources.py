# ==============================================================================
# File: tests/test_data_sources.py
# Purpose: Verifies User Story 1 acceptance criteria in DataSourceManager (add, list, update, remove).
# ==============================================================================

"""Unit tests for DataSourceManager covering all User Story 1 acceptance criteria."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.data_sources import DataSourceManager, SourceType
from src.exceptions import (
    DuplicateSourceError,
    InvalidSourceDataError,
    SourceNotFoundError,
)
from src.file_storage import JsonSourceRepository


# --- DataSourceManager CRUD Test Suite ---
class TestDataSourceManager(unittest.TestCase):
    # Create an isolated temporary JSON registry for each test case.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.repo = JsonSourceRepository(Path(self._tmpdir.name) / "data_sources.json")
        self.manager = DataSourceManager(self.repo)

    # Acceptance Criteria 1 & 2: Verify adding sources, filtering, and table formatting.
    def test_add_and_display_available_sources(self) -> None:
        s1 = self.manager.add_source(
            name="Rightmove Scraper",
            source_type="web_scraper",
            location="https://www.rightmove.co.uk/property-to-rent/London.html",
            reliability_score=0.85,
        )
        s2 = self.manager.add_source(
            name="City Assessor API",
            source_type=SourceType.PUBLIC_RECORDS,
            location="https://assessor.example.gov/api",
            reliability_score=0.99,
            is_active=False,
        )

        all_sources = self.manager.list_sources()
        self.assertEqual([s.name for s in all_sources], ["City Assessor API", "Rightmove Scraper"])

        active_sources = self.manager.list_sources(active_only=True)
        self.assertEqual([s.source_id for s in active_sources], [s1.source_id])

        public_sources = self.manager.list_sources(source_type="public_records")
        self.assertEqual([s.source_id for s in public_sources], [s2.source_id])

        high_rel = self.manager.list_sources(min_reliability=0.9)
        self.assertEqual([s.source_id for s in high_rel], [s2.source_id])

        table = self.manager.format_sources_table(all_sources)
        self.assertIn("City Assessor API", table)
        self.assertIn("Rightmove Scraper", table)
        self.assertIn("inactive", table)

    # Verify duplicate source names are blocked regardless of letter casing.
    def test_duplicate_name_rejected_case_insensitively(self) -> None:
        self.manager.add_source(
            name="Metro MLS",
            source_type="mls",
            location="https://mls.example.com",
        )
        with self.assertRaises(DuplicateSourceError):
            self.manager.add_source(
                name="metro mls",
                source_type="mls",
                location="https://mls2.example.com",
            )

    # Acceptance Criterion 3: Verify updating source name, location, score, and status.
    def test_update_source_information(self) -> None:
        created = self.manager.add_source(
            name="Regional Feed",
            source_type="api",
            location="https://old.example.com/properties",
            description="Initial endpoint",
            reliability_score=0.7,
        )

        updated = self.manager.update_source(
            created.source_id,
            name="Regional Feed v2",
            location="https://new.example.com/v2/properties",
            description="Upgraded v2 endpoint",
            reliability_score=0.95,
            is_active=False,
        )

        self.assertEqual(updated.source_id, created.source_id)
        self.assertEqual(updated.name, "Regional Feed v2")
        self.assertEqual(updated.location, "https://new.example.com/v2/properties")
        self.assertEqual(updated.description, "Upgraded v2 endpoint")
        self.assertEqual(updated.reliability_score, 0.95)
        self.assertFalse(updated.is_active)

        fetched = self.manager.get_source("Regional Feed v2")
        self.assertEqual(fetched.location, "https://new.example.com/v2/properties")

    # Verify updates reject duplicate names and malformed URLs.
    def test_update_rejects_duplicate_name_and_invalid_location(self) -> None:
        first = self.manager.add_source(
            name="Source One",
            source_type="api",
            location="https://one.example.com",
        )
        self.manager.add_source(
            name="Source Two",
            source_type="api",
            location="https://two.example.com",
        )

        with self.assertRaises(DuplicateSourceError):
            self.manager.update_source(first.source_id, name="source two")

        with self.assertRaises(InvalidSourceDataError):
            self.manager.update_source(first.source_id, location="invalid-url")

    # Acceptance Criterion 4: Verify unwanted sources are removed and missing lookups error.
    def test_remove_unwanted_source(self) -> None:
        kept = self.manager.add_source(
            name="Kept Source",
            source_type="api",
            location="https://kept.example.com",
        )
        removed_target = self.manager.add_source(
            name="Unwanted Source",
            source_type="csv_feed",
            location="Data/old.csv",
        )

        removed = self.manager.remove_source("Unwanted Source")
        self.assertEqual(removed.source_id, removed_target.source_id)

        remaining = self.manager.list_sources()
        self.assertEqual([s.source_id for s in remaining], [kept.source_id])

        with self.assertRaises(SourceNotFoundError):
            self.manager.remove_source("Unwanted Source")


if __name__ == "__main__":
    unittest.main()
