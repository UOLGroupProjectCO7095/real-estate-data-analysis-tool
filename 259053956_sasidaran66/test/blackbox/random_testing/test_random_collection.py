# ==============================================================================
# File: 259053956_sasidaran66/test/blackbox/random_testing/test_random_collection.py
# Purpose: Seeded random black-box fuzz testing across Sprints 01-03
#          Data Collection, Extraction, Storage, and History modules (Student User ID: 259053956_sasidaran66).
# ==============================================================================

"""
Random-Based Black-Box Test Suite for Member 1 (Data Collection).

Technique: Black-Box Testing -> Seeded Random Input Generation & Fuzzing.
Seed: 259053956_sasidaran66 (deterministic reproducibility across runs).
Author: Member 1 (Data Collection - 259053956_sasidaran66)
"""

# --- Imports ---
from datetime import datetime, timedelta
from pathlib import Path
import random
import tempfile
import unittest

from src.collection_history import CollectionHistoryManager, JsonCollectionHistoryRepository
from src.data_collection import deduplicate_property_records, extract_property_records
from src.file_storage import append_properties_csv, load_properties_csv
from src.location_extractor import extract_location_details
from src.price_extractor import extract_property_price
from src.specification_extractor import ALLOWED_PROPERTY_TYPES, extract_specification_details

# --- Random Generator Helpers ---
_CITIES = ["London", "Manchester", "Birmingham", "Leicester", "Leeds", "Bristol", "York", "Oxford"]
_POSTCODES = ["LE1 7RH", "M13 9PL", "WC1E 6BT", "B15 2TT", "LS6 3AA", "BS8 1TH", "YO1 7EP"]


def _generate_random_valid_raw_record(rng: random.Random, idx: int) -> dict:
    """Build a valid randomized raw listing payload with varied aliases and formats."""
    ptype = rng.choice(sorted(ALLOWED_PROPERTY_TYPES))
    city = rng.choice(_CITIES)
    postcode = rng.choice(_POSTCODES)
    price_num = rng.randint(90, 650) * 1000 if ptype not in ("ensuite", "studio") else rng.randint(100, 260)
    price_expr = rng.choice([f"£{price_num:,}", f"{price_num}", f"£{price_num} pw" if price_num < 500 else f"{price_num / 1000:.0f}k"])
    beds = 0 if ptype in ("studio", "land", "plot") else rng.randint(1, 6)
    baths = 0 if ptype in ("land", "plot") else rng.choice([1, 1.5, 2, 2.5, 3])
    area = round(rng.uniform(14.0, 180.0), 1)
    return {
        "id": f"RAND_{idx}_{rng.randint(100, 999)}",
        "type": ptype,
        "location": f"{city} {postcode}",
        "asking_price": price_expr,
        "beds": beds,
        "baths": baths,
        "area_sqm": f"{area} sqm",
        "floor_area": str(area),
        "url": f"https://example.org/listings/{idx}",
    }


# --- Randomized Black-Box Test Suite ---
class TestRandomCollectionFuzzing(unittest.TestCase):
    """Randomized robustness & invariant checks across Sprints 01-03."""

    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)
        self.rng = random.Random("259053956_sasidaran66")

    # Fuzz extraction pipeline with 60 randomized valid listings and verify invariants.
    def test_random_valid_records_extract_and_persist_csv(self) -> None:
        raw_batch = [_generate_random_valid_raw_record(self.rng, i) for i in range(60)]
        extracted = extract_property_records(raw_batch)
        self.assertEqual(len(extracted), 60)

        unique, dups = deduplicate_property_records(extracted + extracted[:10])
        self.assertEqual(len(unique), 60)
        self.assertEqual(dups, 10)

        csv_path = self.tmp / "rand_properties.csv"
        append_properties_csv(unique, csv_path)
        loaded = load_properties_csv(csv_path)
        self.assertEqual(len(loaded), 60)
        for row in loaded:
            self.assertIn("area_sqm", row)
            self.assertGreater(float(row["price"]), 0)
            self.assertGreater(float(row["area_sqm"]), 0)

    # Fuzz price, location, and specification extractors with chaotic non-standard inputs.
    def test_extractors_never_crash_on_fuzzed_inputs(self) -> None:
        chaotic_values = [
            None, "", "   ", "POA", "N/A", "??? ", -50, 0, True, False,
            float("nan"), float("inf"), [], {}, "1.2m", "£0", "99999 bedrooms",
            "£250,000 - £300,000", "Flat in MCR M1 1AE", "Basement 12345",
        ]
        for _ in range(100):
            sample = self.rng.choice(chaotic_values)
            price = extract_property_price(sample)
            if price is not None:
                self.assertGreater(price, 0.0)
            loc = extract_location_details(sample) if isinstance(sample, str) else None
            if loc is not None:
                self.assertTrue(bool(loc.formatted_location))
            specs = extract_specification_details({"description": sample, "bedrooms": sample, "bathrooms": sample})
            if specs.bedrooms is not None:
                self.assertTrue(0 <= specs.bedrooms <= 50)
            if specs.bathrooms is not None:
                self.assertTrue(0.0 <= specs.bathrooms <= 50.0)

    # Fuzz CollectionHistoryManager with randomized activities and verify total invariants.
    def test_random_history_entries_aggregate_accurately(self) -> None:
        mgr = CollectionHistoryManager(JsonCollectionHistoryRepository(self.tmp / "rand_hist.json"))
        activities = ["automated_collection", "csv_import", "scheduled_collection", "error_retry"]
        expected_total = 0
        base_dt = datetime(2026, 12, 1, 8, 0, 0)

        for i in range(25):
            count = self.rng.randint(0, 30)
            expected_total += count
            mgr.record_activity(
                activity_type=self.rng.choice(activities),
                properties_collected=count,
                status=self.rng.choice(["success", "partial", "failed"]),
                collected_at=base_dt + timedelta(hours=i * 3),
            )

        stats = mgr.get_summary_stats()
        self.assertEqual(stats["total_activities"], 25)
        self.assertEqual(stats["total_properties_collected"], expected_total)


if __name__ == "__main__":
    unittest.main()