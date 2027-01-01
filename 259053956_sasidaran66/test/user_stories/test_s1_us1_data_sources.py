# ==============================================================================
# File: 259053956_sasidaran66/test/user_stories/test_s1_us1_data_sources.py
# Purpose: Acceptance tests for Sprint 01 User Story 1
#          (Property Data Source Management: add, display, update, remove).
# ==============================================================================

"""Sprint 01 User Story 1 Tests (Student User ID: 259053956_sasidaran66)."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.data_sources import DataSourceManager, SourceType
from src.exceptions import DuplicateSourceError, InvalidSourceDataError, SourceNotFoundError
from src.file_storage import JsonSourceRepository


# --- Test Suite ---
class TestS1US1DataSourceManagement(unittest.TestCase):
    """Acceptance criteria tests for Property Data Source Management."""

    # Set up an isolated temporary repository before each test case.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.manager = DataSourceManager(
            JsonSourceRepository(Path(self._tmpdir.name) / "data_sources.json")
        )

    # AC1: Add valid property data sources and reject duplicate names.
    def test_add_sources_and_reject_duplicates(self) -> None:
        created = self.manager.add_source(
            name="UK MLS Feed",
            source_type="mls",
            location="https://mls.example.co.uk/listings",
            description="National residential MLS feed",
            reliability_score=0.92,
        )
        self.assertEqual(created.source_type, SourceType.MLS)
        self.assertTrue(created.is_active)

        with self.assertRaises(DuplicateSourceError):
            self.manager.add_source(
                name="uk mls feed",
                source_type="mls",
                location="https://mls.example.co.uk/other",
            )

    # AC2: Display and filter available data sources in table and detailed views.
    def test_display_and_filter_sources(self) -> None:
        self.manager.add_source(
            name="Primary API",
            source_type="api",
            location="https://api.example.com/props",
            reliability_score=0.95,
            is_active=True,
        )
        self.manager.add_source(
            name="Legacy CSV",
            source_type="csv_feed",
            location="Data/legacy.csv",
            reliability_score=0.40,
            is_active=False,
        )

        active_sources = self.manager.list_sources(active_only=True, min_reliability=0.8)
        self.assertEqual([s.name for s in active_sources], ["Primary API"])

        table = self.manager.format_sources_table(self.manager.list_sources())
        self.assertIn("Primary API", table)
        self.assertIn("Legacy CSV", table)

    # AC3: Update existing data source properties and validate constraints.
    def test_update_source_information(self) -> None:
        src = self.manager.add_source(
            name="Council Records",
            source_type="public_records",
            location="https://records.example.gov.uk/feed",
            reliability_score=0.80,
        )
        updated = self.manager.update_source(
            src.source_id,
            name="Council Records v2",
            reliability_score=0.94,
            is_active=False,
        )
        self.assertEqual(updated.name, "Council Records v2")
        self.assertEqual(updated.reliability_score, 0.94)
        self.assertFalse(updated.is_active)

        with self.assertRaises(InvalidSourceDataError):
            self.manager.update_source(src.source_id, location="bad-url")

    # AC4: Remove unwanted sources by ID or name and raise error if missing.
    def test_remove_unwanted_source(self) -> None:
        src = self.manager.add_source(
            name="Temporary Feed",
            source_type="csv_feed",
            location="Data/temp.csv",
        )
        removed = self.manager.remove_source(src.name)
        self.assertEqual(removed.source_id, src.source_id)
        self.assertEqual(self.manager.list_sources(), [])

        with self.assertRaises(SourceNotFoundError):
            self.manager.remove_source("Does Not Exist")


if __name__ == "__main__":
    unittest.main()