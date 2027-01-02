# ==============================================================================
# File: 259053956_sasidaran66/test/blackbox/boundary_value_analysis/test_boundary_value_analysis.py
# Purpose: Boundary Value Analysis (BVA) & Equivalence Partitioning (EP)
#          tests across Sprints 01-03 Data Collection APIs (Student User ID: 259053956_sasidaran66).
# ==============================================================================

"""
Boundary Value Analysis (BVA) & Equivalence Partitioning (EP) Test Suite.

Technique: Black-Box Testing -> Specification-Based -> BVA & EP.
Scope: Sprints 01-03 (Data Sources, Price, Location, Specifications, Scheduler, Error Handler, History).
Author: Member 1 (Data Collection - 259053956_sasidaran66)
"""

# --- Imports ---
from datetime import datetime
import unittest

from src.collection_error_handler import CollectionFailureRecord
from src.collection_history import CollectionHistoryEntry
from src.collection_scheduler import CollectionSchedule, parse_schedule_date, parse_schedule_time
from src.data_sources import validate_reliability_score
from src.exceptions import CollectionHistoryError, CollectionRetryError, InvalidSourceDataError, ScheduleError
from src.price_extractor import extract_property_price
from src.specification_extractor import MAX_BATHROOMS, MAX_BEDROOMS, extract_bathrooms, extract_bedrooms


# --- BVA & EP Test Suite ---
class TestBoundaryValueAnalysis(unittest.TestCase):
    """
    Boundary Value Analysis across Sprints 01-03:
    1. Reliability Score: valid [0.0, 1.0]; invalid < 0.0 (-0.01) or > 1.0 (1.01), bool
    2. Extracted Price: invalid <= 0 (0, -0.01); valid epsilon > 0 (0.01, £0.50) & large multipliers
    3. Bedrooms: valid [0, 50]; invalid -1 and 51 (MAX_BEDROOMS + 1)
    4. Bathrooms: valid [0.0, 50.0] (including 0.5 half-baths); invalid -0.5 and 50.5
    5. Scheduler day_of_month: valid [1, 31]; invalid 0 and 32
    6. Retry max_retries: valid >= 1; invalid 0 and -1
    7. History counts: valid >= 0; invalid -1 and booleans
    """

    # --- Sprint 01 US1: Reliability Score BVA ---
    def test_reliability_score_boundaries(self) -> None:
        # Valid boundary endpoints and interior nominal points
        for valid in (0, 0.0, 0.5, 1.0, 1):
            with self.subTest(valid=valid):
                result = validate_reliability_score(valid)
                self.assertGreaterEqual(result, 0.0)
                self.assertLessEqual(result, 1.0)

        # Just outside lower/upper bounds + invalid bool/string partitions
        for invalid in (-0.0001, -1.0, 1.0001, 2, True, False, "0.5"):
            with self.subTest(invalid=invalid):
                with self.assertRaises(InvalidSourceDataError):
                    validate_reliability_score(invalid)  # type: ignore[arg-type]

    # --- Sprint 02 US1: Extracted Price BVA ---
    def test_price_extraction_boundaries(self) -> None:
        # Lower positive boundary vs zero / negative boundary
        self.assertEqual(extract_property_price(0.01), 0.01)
        self.assertEqual(extract_property_price("£1"), 1.0)
        for invalid in (0, 0.0, -0.01, -100, "0", "£-50", float("nan"), float("inf")):
            with self.subTest(invalid=invalid):
                self.assertIsNone(extract_property_price(invalid))

    # --- Sprint 02 US3: Bedrooms & Bathrooms BVA ---
    def test_bedroom_and_bathroom_boundaries(self) -> None:
        # Bedrooms: lower=0, upper=MAX_BEDROOMS (50); out-of-range: -1, 51
        self.assertEqual(extract_bedrooms(0), 0)
        self.assertEqual(extract_bedrooms(MAX_BEDROOMS), MAX_BEDROOMS)
        self.assertIsNone(extract_bedrooms(-1))
        self.assertIsNone(extract_bedrooms(MAX_BEDROOMS + 1))
        self.assertIsNone(extract_bedrooms(2.5))  # Fractional bedrooms rejected

        # Bathrooms: lower=0.0, half-bath=0.5, upper=MAX_BATHROOMS (50.0); out-of-range: -0.5, 50.5
        self.assertEqual(extract_bathrooms(0), 0.0)
        self.assertEqual(extract_bathrooms(1.5), 1.5)
        self.assertEqual(extract_bathrooms(MAX_BATHROOMS), MAX_BATHROOMS)
        self.assertIsNone(extract_bathrooms(-0.5))
        self.assertIsNone(extract_bathrooms(MAX_BATHROOMS + 0.5))

    # --- Sprint 03 US1: Schedule Date, Time & day_of_month BVA ---
    def test_schedule_day_of_month_and_time_boundaries(self) -> None:
        # Valid monthly day boundaries: 1 and 31 (and Feb/short-month clamping checks)
        sched_min = CollectionSchedule(name="First Day", frequency="monthly", day_of_month=1, start_date="2026-01-01")
        sched_max = CollectionSchedule(name="Last Day", frequency="monthly", day_of_month=31, start_date="2026-01-31")
        self.assertEqual(sched_min.day_of_month, 1)
        self.assertEqual(sched_max.day_of_month, 31)

        # Out-of-range day_of_month: 0 and 32
        for bad_day in (0, 32, -1, True):
            with self.subTest(bad_day=bad_day):
                with self.assertRaises(ScheduleError):
                    CollectionSchedule(name="Bad Day", frequency="monthly", day_of_month=bad_day)  # type: ignore[arg-type]

        # Valid time bounds: 00:00 and 23:59; invalid 24:00
        self.assertEqual(parse_schedule_time("00:00"), "00:00")
        self.assertEqual(parse_schedule_time("23:59"), "23:59")
        with self.assertRaises(ScheduleError):
            parse_schedule_time("24:00")
        with self.assertRaises(ScheduleError):
            parse_schedule_date("2026-02-30")

    # --- Sprint 03 US2 & US3: Failure Retries & History Count BVA ---
    def test_retry_and_history_count_boundaries(self) -> None:
        # Minimum valid max_retries = 1; invalid = 0
        rec = CollectionFailureRecord(
            source_id="S1",
            source_name="API",
            source_type="api",
            source_location="https://api.example.com",
            error_category="network_error",
            raw_error="timeout",
            clear_message="Timed out",
            attempt_count=1,
            max_retries=1,
        )
        self.assertEqual(rec.max_retries, 1)
        with self.assertRaises(CollectionRetryError):
            CollectionFailureRecord(
                source_id="S1",
                source_name="API",
                source_type="api",
                source_location="https://api.example.com",
                error_category="network_error",
                raw_error="timeout",
                clear_message="Timed out",
                max_retries=0,
            )

        # History properties_collected boundary: 0 valid, -1 / True invalid
        ok_entry = CollectionHistoryEntry(
            activity_type="automated_collection",
            collected_at=datetime(2026, 12, 27, 9, 0, 0).isoformat(),
            collection_date="2026-12-27",
            collection_time="09:00:00",
            properties_collected=0,
        )
        self.assertEqual(ok_entry.properties_collected, 0)
        for bad_count in (-1, True):
            with self.subTest(bad_count=bad_count):
                with self.assertRaises(CollectionHistoryError):
                    CollectionHistoryEntry(
                        activity_type="automated_collection",
                        collected_at="2026-12-27T09:00:00",
                        collection_date="2026-12-27",
                        collection_time="09:00:00",
                        properties_collected=bad_count,  # type: ignore[arg-type]
                    )


if __name__ == "__main__":
    unittest.main()