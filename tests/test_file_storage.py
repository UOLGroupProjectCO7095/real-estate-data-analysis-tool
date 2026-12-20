# ==============================================================================
# File: tests/test_file_storage.py
# Purpose: Verifies JSON source repository persistence and canonical CSV property storage helpers.
# ==============================================================================

"""Unit tests for src.file_storage."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.data_sources import DataSource, SourceType
from src.exceptions import InvalidSourceDataError
from src.file_storage import (
    JsonSourceRepository,
    append_properties_csv,
    load_properties_csv,
)


# --- Storage & Persistence Test Suite ---
class TestFileStorage(unittest.TestCase):
    # Verify loading from a non-existent registry file returns an empty list.
    def test_load_returns_empty_when_file_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            repo = JsonSourceRepository(Path(tmpdir) / "missing.json")
            self.assertEqual(repo.load_all(), [])

    # Verify saving and reloading sources preserves all fields across nested directories.
    def test_save_and_load_round_trip(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            repo = JsonSourceRepository(Path(tmpdir) / "nested" / "data_sources.json")
            source = DataSource(
                name="MLS Feed",
                source_type=SourceType.MLS,
                location="https://mls.example.com/listings",
                reliability_score=0.95,
            )
            repo.save_all([source])

            loaded = repo.load_all()
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0], source)

    # Verify malformed JSON raises InvalidSourceDataError instead of crashing silently.
    def test_corrupted_json_raises_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "data_sources.json"
            path.write_text("{not valid json", encoding="utf-8")
            repo = JsonSourceRepository(path)
            with self.assertRaises(InvalidSourceDataError):
                repo.load_all()

    # Verify appending and reading property rows in Data/properties.csv format.
    def test_append_and_load_properties_csv(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "properties.csv"
            rows = [
                {
                    "property_id": "PROP1001",
                    "property_type": "apartment",
                    "location": "Leicester LE1",
                    "price": "185000",
                    "bedrooms": "2",
                    "bathrooms": "1",
                    "listing_url": "https://example.com/PROP1001",
                }
            ]
            written = append_properties_csv(rows, csv_path)
            self.assertEqual(written, 1)
            loaded = load_properties_csv(csv_path)
            self.assertEqual(loaded, rows)


if __name__ == "__main__":
    unittest.main()
