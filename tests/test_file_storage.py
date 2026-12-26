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

    # Verify appending to an existing 9-column CSV preserves area_sqm and floor_area cleanly.
    def test_append_preserves_area_sqm_and_floor_area_headers(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = Path(tmpdir) / "properties.csv"
            csv_path.write_text(
                "property_id,property_type,location,price,bedrooms,bathrooms,listing_url,area_sqm,floor_area\n"
                "PROP1001,apartment,London Central,450000,2,1.5,https://example.com/1,72.0,72.0\n",
                encoding="utf-8",
            )
            append_properties_csv(
                [
                    {
                        "property_id": "PROP1002",
                        "property_type": "house",
                        "location": "Manchester South",
                        "price": "320000",
                        "bedrooms": "3",
                        "bathrooms": "2",
                        "listing_url": "https://example.com/2",
                    }
                ],
                csv_path,
            )
            loaded = load_properties_csv(csv_path)
            self.assertEqual(len(loaded), 2)
            self.assertEqual(loaded[0]["area_sqm"], "72.0")
            self.assertEqual(loaded[1]["area_sqm"], "")
            self.assertEqual(loaded[1]["floor_area"], "")
            self.assertIn("area_sqm", loaded[1])
            self.assertIn("floor_area", loaded[1])


if __name__ == "__main__":
    unittest.main()
