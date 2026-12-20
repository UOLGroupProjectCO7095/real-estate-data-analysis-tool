# ==============================================================================
# File: tests/test_models.py
# Purpose: Verifies DataSource validation, normalization, and JSON dict serialization.
# ==============================================================================

"""Unit tests for DataSource model and validation."""

# --- Imports ---
import unittest

from src.data_sources import DataSource, SourceType
from src.exceptions import InvalidSourceDataError


# --- Model Validation & Serialization Test Suite ---
class TestDataSourceModel(unittest.TestCase):
    # Verify valid API source normalization and to_dict/from_dict round-trip.
    def test_valid_api_source_and_serialization(self) -> None:
        source = DataSource(
            name="  County Records API  ",
            source_type="api",
            location="https://api.example.org/v1/properties",
            description=" Official county property endpoint ",
            reliability_score=0.92,
        )
        self.assertEqual(source.name, "County Records API")
        self.assertEqual(source.source_type, SourceType.API)
        self.assertEqual(source.description, "Official county property endpoint")
        self.assertEqual(source.reliability_score, 0.92)
        self.assertTrue(source.is_active)

        restored = DataSource.from_dict(source.to_dict())
        self.assertEqual(restored, source)

    # Verify csv_feed allows both relative paths and Windows drive paths.
    def test_csv_feed_accepts_local_and_windows_paths(self) -> None:
        rel_source = DataSource(
            name="Weekly CSV Export",
            source_type=SourceType.CSV_FEED,
            location="Data/properties.csv",
        )
        win_source = DataSource(
            name="Windows CSV Export",
            source_type=SourceType.CSV_FEED,
            location=r"C:\data\feeds\listings.csv",
        )
        self.assertEqual(rel_source.source_type, SourceType.CSV_FEED)
        self.assertEqual(rel_source.location, "Data/properties.csv")
        self.assertEqual(win_source.location, r"C:\data\feeds\listings.csv")

    # Verify whitespace-only or empty source names are rejected.
    def test_rejects_blank_name(self) -> None:
        with self.assertRaises(InvalidSourceDataError):
            DataSource(
                name="   ",
                source_type=SourceType.API,
                location="https://api.example.org/properties",
            )

    # Verify non-CSV source types require a valid http:// or https:// URL.
    def test_rejects_invalid_url_for_non_csv_source(self) -> None:
        with self.assertRaises(InvalidSourceDataError):
            DataSource(
                name="Bad Endpoint",
                source_type=SourceType.WEB_SCRAPER,
                location="not-a-valid-url",
            )

    # Verify out-of-range or non-numeric reliability scores raise InvalidSourceDataError.
    def test_rejects_invalid_reliability_score(self) -> None:
        for invalid in (-0.1, 1.5, True, "0.5"):
            with self.assertRaises(InvalidSourceDataError):
                DataSource(
                    name="Score Test",
                    source_type=SourceType.MLS,
                    location="https://mls.example.org/feed",
                    reliability_score=invalid,  # type: ignore[arg-type]
                )

    # Verify unrecognized source types raise InvalidSourceDataError.
    def test_rejects_unknown_source_type(self) -> None:
        with self.assertRaises(InvalidSourceDataError):
            DataSource(
                name="Unknown Type",
                source_type="ftp_server",  # type: ignore[arg-type]
                location="https://example.org",
            )


if __name__ == "__main__":
    unittest.main()
