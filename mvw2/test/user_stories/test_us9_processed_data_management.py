"""Unit tests for User Story 9: Processed Property Data Management (4 test cases).

Covers all 6 Acceptance Criteria:
1. Retrieve collected property records for processing.
2. Store original property records separately from processed records.
3. Save validated and cleaned property records.
4. Maintain references between original and processed property records.
5. Track the processing status of property records.
6. Allow users to retrieve processed property records for further analysis.
"""

import copy
import os
import tempfile
import unittest

from src.data_processing.common import load_properties, save_properties
from src.data_processing.us9_processed_property_data_management import (
    ProcessedPropertyManager,
    STATUS_PROCESSED,
    STATUS_REJECTED,
    generate_data_management_report,
    get_record_reference,
    get_status_summary,
    link_original_and_processed,
    retrieve_collected_records,
    retrieve_processed_records,
    save_processed_records,
    store_original_records,
    track_processing_status,
)


def sample_raw_records():
    return [
        {
            "property_id": "prop 1001",
            "property_type": "Flat",
            "location": "  leicester le1 ",
            "price": "£250,000",
            "bedrooms": "2",
            "bathrooms": "1",
            "listing_url": "https://www.rightmove.co.uk/properties/1001",
            "area_sqm": "68 sqm",
            "floor_area": "68.0",
        },
        {
            "property_id": "PROP1002",
            "property_type": "house",
            "location": "Manchester M13",
            "price": "320000",
            "bedrooms": "3",
            "bathrooms": "2",
            "listing_url": "https://www.rightmove.co.uk/properties/1002",
        },
        {
            "property_id": "PROP_BAD",
            "property_type": "castle",
            "location": "Oxford",
            "price": "-5000",
            "bedrooms": "two",
            "bathrooms": "1",
            "listing_url": "not-a-url",
        },
    ]


class TestUS9ProcessedPropertyDataManagement(unittest.TestCase):
    def test_retrieve_collected_and_store_originals_separately(self):
        raw = sample_raw_records()
        snapshot = copy.deepcopy(raw)

        with tempfile.TemporaryDirectory() as tmpdir:
            collected_csv = os.path.join(tmpdir, "collected.csv")
            original_csv = os.path.join(tmpdir, "original_store.csv")
            processed_csv = os.path.join(tmpdir, "processed_store.csv")

            save_properties(raw, collected_csv)
            retrieved = retrieve_collected_records(collected_csv)
            self.assertEqual(len(retrieved), 3)
            self.assertEqual(retrieved[0]["price"], "£250,000")

            saved_orig = store_original_records(raw, original_csv)
            saved_proc, _ = save_processed_records(raw, processed_csv)
            self.assertNotEqual(os.path.abspath(saved_orig), os.path.abspath(saved_proc))
            self.assertEqual(raw, snapshot)

            stored_originals = load_properties(saved_orig)
            self.assertEqual(len(stored_originals), 3)
            self.assertEqual(stored_originals[0]["price"], "£250,000")
            self.assertEqual(stored_originals[0]["property_id"], "prop 1001")

    def test_save_validated_and_cleaned_records(self):
        raw = sample_raw_records()
        with tempfile.TemporaryDirectory() as tmpdir:
            processed_csv = os.path.join(tmpdir, "processed_properties.csv")
            saved_path, saved_records = save_processed_records(raw, processed_csv)
            self.assertEqual(saved_path, processed_csv)
            self.assertEqual(len(saved_records), 2)
            self.assertEqual(saved_records[0]["property_id"], "PROP_1001")
            self.assertEqual(saved_records[0]["property_type"], "apartment")
            self.assertEqual(saved_records[0]["location"], "Leicester LE1")
            self.assertEqual(saved_records[0]["price"], 250000.0)
            self.assertEqual(saved_records[0]["area_sqm"], 68.0)
            self.assertEqual(saved_records[0]["floor_area"], 68.0)
            self.assertEqual(saved_records[0]["category"], "Residential")
            self.assertEqual(saved_records[0]["listing_type"], "Sale")

            reloaded = load_properties(saved_path)
            self.assertEqual([r["property_id"] for r in reloaded], ["PROP_1001", "PROP1002"])

    def test_maintain_references_and_track_processing_status(self):
        raw = sample_raw_records()
        tracked = track_processing_status(raw)
        summary = get_status_summary(tracked)
        self.assertEqual(summary, {"total": 3, STATUS_PROCESSED: 2, STATUS_REJECTED: 1})

        self.assertEqual(tracked[0]["stages"], ["collected", "cleaned", "validated", "processed"])
        self.assertEqual(tracked[2]["status"], STATUS_REJECTED)
        self.assertTrue(len(tracked[2]["errors"]) >= 1)

        references = link_original_and_processed(tracked)
        ref_by_id = get_record_reference(references, "PROP_1001")
        self.assertIsNotNone(ref_by_id)
        self.assertEqual(ref_by_id["source_ref_id"], "ORIG-0001")
        self.assertEqual(ref_by_id["original_record"]["property_id"], "prop 1001")
        self.assertEqual(ref_by_id["processed_record"]["property_id"], "PROP_1001")

    def test_retrieve_processed_records_for_analysis_and_report(self):
        raw = sample_raw_records()
        with tempfile.TemporaryDirectory() as tmpdir:
            manager = ProcessedPropertyManager(
                original_store_path=os.path.join(tmpdir, "orig.csv"),
                processed_store_path=os.path.join(tmpdir, "proc.csv"),
            )
            summary = manager.ingest_and_process(raw, persist=True)
            self.assertEqual(summary[STATUS_PROCESSED], 2)

            all_processed = manager.get_processed()
            self.assertEqual(len(all_processed), 2)

            leicester_only = retrieve_processed_records(
                manager.processed_store_path, location="Leicester"
            )
            self.assertEqual(len(leicester_only), 1)
            self.assertEqual(leicester_only[0]["property_id"], "PROP_1001")

            self.assertEqual(manager.get_reference("ORIG-0002")["processed_property_id"], "PROP1002")

        report = generate_data_management_report(raw)
        self.assertIn("Collected records retrieved : 3", report)
        self.assertIn("Processed & ready records   : 2", report)
        self.assertIn("Rejected records            : 1", report)


if __name__ == "__main__":
    unittest.main()
