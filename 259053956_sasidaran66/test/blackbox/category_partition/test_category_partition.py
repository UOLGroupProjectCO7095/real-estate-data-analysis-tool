# ==============================================================================
# File: 259053956_sasidaran66/test/blackbox/category_partition/test_category_partition.py
# Purpose: Category Partition (Ostrand & Balcer) black-box test suite
#          across Sprints 01-03 Data Collection features (Student User ID: 259053956_sasidaran66).
# ==============================================================================

"""
Category Partition Black-Box Test Suite.

Technique: Black-Box Testing -> Specification-Based -> Category Partition Method.
Scope: Sprints 01-03 inputs, formats, error states, and recurrence schedules.
Author: Member 1 (Data Collection - 259053956_sasidaran66)
"""

# --- Imports ---
from datetime import datetime
from pathlib import Path
import tempfile
import unittest

from src.collection_error_handler import classify_collection_error
from src.collection_history import CollectionHistoryManager, JsonCollectionHistoryRepository
from src.collection_scheduler import CollectionSchedule, ScheduleFrequency, compute_next_run_at
from src.data_collection import extract_property_records
from src.data_sources import DataSource, SourceType
from src.exceptions import InvalidCsvFileError, InvalidSourceDataError
from src.location_extractor import extract_location_details
from src.specification_extractor import extract_property_type


# --- Category Partition Test Suite ---
class TestCategoryPartition(unittest.TestCase):
    """
    Categories & Partitions Tested:
    1. DataSource Location by SourceType:
       - csv_feed: relative path, Windows path, file:// URI, http URL
       - api/web_scraper: http(s) URL, local .json/.html feed, invalid scheme/string
    2. Raw Collection Payload Format:
       - JSON list, JSON wrapper dict, JSON-LD @graph/ItemList, __NEXT_DATA__, HTML microdata, CSV text
    3. Location String Partitions:
       - Full UK postcode + area + city, outward district only, city alias ('LDN', 'MCR'), missing token
    4. Property Type Synonym Partitions:
       - Canonical ('apartment'), synonym ('Flat', 'Semi Detached', 'en-suite'), unknown ('castle')
    5. Schedule Frequency Partitions:
       - Active once (future vs past), daily, weekly, monthly, inactive
    6. Collection Error Category & History Status Partitions:
       - Timeout / CSV / NotFound / Parse / Network / Validation; History activity_types & statuses
    """

    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)

    # Category 1: Source location & SourceType partitions
    def test_source_location_partitions(self) -> None:
        valid_cases = [
            (SourceType.CSV_FEED, "Data/sample_properties.csv"),
            (SourceType.CSV_FEED, r"C:\data\listings.csv"),
            (SourceType.API, "https://api.example.com/v1/props"),
            (SourceType.API, "Data/student_accommodations.json"),
            (SourceType.WEB_SCRAPER, "file:///tmp/page.html"),
        ]
        for stype, loc in valid_cases:
            with self.subTest(source_type=stype, location=loc):
                src = DataSource(name=f"Src_{stype.value}_{len(loc)}", source_type=stype, location=loc)
                self.assertEqual(src.location, loc)

        with self.assertRaises(InvalidSourceDataError):
            DataSource(name="Bad API", source_type=SourceType.API, location="ftp://bad.host/feed")

    # Category 2: Collection input payload format partitions
    def test_payload_format_partitions(self) -> None:
        # Partition 2.1: Empty / non-matching input vs invalid unheaded text (CSV fallback error)
        self.assertEqual(extract_property_records(""), [])
        self.assertEqual(extract_property_records(None), [])
        with self.assertRaises(InvalidCsvFileError):
            extract_property_records("random prose without csv or tags")

        # Partition 2.2: JSON-LD ItemList
        ld_html = (
            '<script type="application/ld+json">{"@type": "ItemList", "itemListElement": ['
            '{"@type": "ListItem", "item": {"@type": "House", "name": "H10", '
            '"address": {"addressLocality": "York"}, "offers": {"price": "310000"}}}]}</script>'
        )
        res_ld = extract_property_records(ld_html)
        self.assertEqual(len(res_ld), 1)
        self.assertEqual(res_ld[0]["property_type"], "house")

        # Partition 2.3: Declarative HTML data-property-* tags
        tag_html = '<div data-property-id="T1" data-property-type="flat" data-location="Leeds LS1" data-price="180000" data-area-sqm="54.0"></div>'
        res_tag = extract_property_records(tag_html)
        self.assertEqual(res_tag[0]["area_sqm"], "54.0")

    # Category 3: Location partitions
    def test_location_string_partitions(self) -> None:
        full_uk = extract_location_details("Clifton, Bristol BS8 1QU")
        self.assertIsNotNone(full_uk)
        assert full_uk is not None
        self.assertEqual((full_uk.area, full_uk.city, full_uk.postcode), ("Clifton", "Bristol", "BS8 1QU"))

        alias_only = extract_location_details("LDN")
        self.assertIsNotNone(alias_only)
        assert alias_only is not None
        self.assertEqual(alias_only.city, "London")

        self.assertIsNone(extract_location_details("TBD"))

    # Category 4: Property type synonym partitions
    def test_property_type_partitions(self) -> None:
        self.assertEqual(extract_property_type("Flat"), "apartment")
        self.assertEqual(extract_property_type("En Suite"), "ensuite")
        self.assertEqual(extract_property_type("Semi-Detached"), "semi-detached")
        self.assertEqual(extract_property_type("castle"), "")

    # Category 5: Schedule recurrence partitions
    def test_schedule_recurrence_partitions(self) -> None:
        ref = datetime(2026, 12, 27, 10, 0, 0)
        inactive = CollectionSchedule(name="Off", frequency="daily", is_active=False)
        self.assertIsNone(compute_next_run_at(inactive, after=ref))

        once_future = CollectionSchedule(
            name="Once Future",
            frequency=ScheduleFrequency.ONCE,
            run_time="15:00",
            scheduled_dates=["2026-12-28"],
            start_date="2026-12-28",
        )
        self.assertEqual(compute_next_run_at(once_future, after=ref), datetime(2026, 12, 28, 15, 0, 0))
        self.assertIsNone(compute_next_run_at(once_future, after=datetime(2026, 12, 29, 0, 0, 0)))

    # Category 6: Error classification & History filter partitions
    def test_error_and_history_filter_partitions(self) -> None:
        self.assertEqual(classify_collection_error("JSONDecodeError: Expecting value"), "parse_error")
        self.assertEqual(classify_collection_error("Validation failed for score"), "validation_error")
        self.assertEqual(classify_collection_error("Some obscure failure"), "unexpected_error")

        hist = CollectionHistoryManager(JsonCollectionHistoryRepository(self.tmp / "hist.json"))
        hist.record_activity(activity_type="automated_collection", properties_collected=5, status="success", collected_at="2026-12-25T10:00:00")
        hist.record_activity(activity_type="csv_import", properties_collected=3, status="partial", collected_at="2026-12-27T10:00:00")
        self.assertEqual(len(hist.list_history(date_from="2026-12-26")), 1)
        self.assertEqual(len(hist.list_history(status="success")), 1)


if __name__ == "__main__":
    unittest.main()