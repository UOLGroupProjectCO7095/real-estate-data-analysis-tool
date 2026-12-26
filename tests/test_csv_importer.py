# ==============================================================================
# File: tests/test_csv_importer.py
# Purpose: Verifies User Story 2 (CSV Data Importing) acceptance criteria:
#          uploading CSVs, reading records, checking required columns, and error handling.
# ==============================================================================

"""Unit tests for src.csv_importer (User Story 2)."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.csv_importer import (
    REQUIRED_CSV_COLUMNS,
    check_required_columns,
    format_imported_records_table,
    import_csv_file,
    read_properties_from_csv,
    validate_csv_upload,
)
from src.data_collection import fetch_raw_collected_data, import_csv_properties
from src.exceptions import InvalidCsvFileError


# --- CSV Importing Test Suite ---
class TestCsvImporter(unittest.TestCase):
    # Provision a temporary workspace per test case for CSV uploads and target storage.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)

    # Acceptance Criteria 1, 2 & 3: Upload valid CSV, check required columns, read & store rows.
    def test_upload_read_and_store_valid_csv(self) -> None:
        upload_csv = self.tmp / "upload.csv"
        target_csv = self.tmp / "Data" / "properties.csv"
        upload_csv.write_text(
            "\ufeffProperty_ID, PROPERTY_TYPE ,location,price,bedrooms,bathrooms,listing_url,extra_col\n"
            "PROP5001,apartment,Leicester LE1,185000,2,1,https://example.com/5001,ignored\n"
            "PROP5002,studio,London WC1,240,1,1,https://amberstudent.com/places/5002,ignored\n",
            encoding="utf-8",
        )

        result = import_csv_file(upload_csv, target_csv_path=target_csv)
        self.assertEqual(result.records_read, 2)
        self.assertEqual(result.records_imported, 2)
        self.assertEqual(tuple(result.records[0].keys()), REQUIRED_CSV_COLUMNS)
        self.assertEqual(result.records[0]["property_id"], "PROP5001")

        stored = fetch_raw_collected_data(csv_path=target_csv)
        self.assertEqual(len(stored), 2)
        self.assertEqual(stored[1]["property_id"], "PROP5002")

        # Verify wrapper in src.data_collection produces matching behavior.
        second_result = import_csv_properties(upload_csv, target_csv_path=target_csv, persist=False)
        self.assertEqual(second_result.records_read, 2)
        self.assertEqual(second_result.records_imported, 0)

        table = format_imported_records_table(result.records)
        self.assertIn("PROP5001", table)
        self.assertIn("Leicester LE1", table)

    # Verify 9-column CSV uploads preserve area_sqm and floor_area cleanly into target storage.
    def test_import_preserves_area_sqm_and_floor_area(self) -> None:
        upload_csv = self.tmp / "upload_with_area.csv"
        target_csv = self.tmp / "Data" / "properties.csv"
        upload_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url,area_sqm,floor_area\n"
            "PROP9001,apartment,London Central,450000,2,1.5,https://example.com/9001,72.0,72.0\n",
            encoding="utf-8",
        )
        result = import_csv_file(upload_csv, target_csv_path=target_csv)
        self.assertEqual(result.records[0]["area_sqm"], "72.0")
        self.assertEqual(result.records[0]["floor_area"], "72.0")

        # Appending a legacy 7-column CSV into the 9-column target must keep valid 9-column rows.
        legacy_csv = self.tmp / "upload_legacy.csv"
        legacy_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP9002,studio,Bristol,160000,0,1,https://example.com/9002\n",
            encoding="utf-8",
        )
        import_csv_file(legacy_csv, target_csv_path=target_csv)
        re_read = read_properties_from_csv(target_csv)
        self.assertEqual(len(re_read), 2)
        self.assertEqual(re_read[0]["area_sqm"], "72.0")
        self.assertEqual(re_read[1]["floor_area"], "")

        table = format_imported_records_table(result.records)
        self.assertIn("Area(sqm)", table)
        self.assertIn("72.0", table)

    # Acceptance Criterion 3: Reject CSVs missing any required columns and name them.
    def test_check_required_columns_rejects_missing_columns(self) -> None:
        bad_csv = self.tmp / "missing_cols.csv"
        bad_csv.write_text(
            "property_id,property_type,location,bedrooms,bathrooms\n"
            "PROP1,house,London,3,2\n",
            encoding="utf-8",
        )
        with self.assertRaises(InvalidCsvFileError) as ctx:
            read_properties_from_csv(bad_csv)
        msg = str(ctx.exception)
        self.assertIn("price", msg)
        self.assertIn("listing_url", msg)

        with self.assertRaises(InvalidCsvFileError):
            check_required_columns(None)

    # Acceptance Criterion 4: Reject missing, non-CSV, directory, empty, binary, and malformed CSVs.
    def test_invalid_csv_uploads_raise_clear_errors(self) -> None:
        # Missing file
        with self.assertRaises(InvalidCsvFileError) as missing_ctx:
            validate_csv_upload(self.tmp / "does_not_exist.csv")
        self.assertIn("not found", str(missing_ctx.exception))

        # Directory path instead of file
        with self.assertRaises(InvalidCsvFileError):
            validate_csv_upload(self.tmp)

        # Wrong file extension
        txt_file = self.tmp / "properties.txt"
        txt_file.write_text("hello", encoding="utf-8")
        with self.assertRaises(InvalidCsvFileError) as ext_ctx:
            import_csv_file(txt_file)
        self.assertIn(".csv", str(ext_ctx.exception))

        # Empty CSV file
        empty_csv = self.tmp / "empty.csv"
        empty_csv.write_text("   \n", encoding="utf-8")
        with self.assertRaises(InvalidCsvFileError) as empty_ctx:
            read_properties_from_csv(empty_csv)
        self.assertIn("empty", str(empty_ctx.exception))

        # Invalid UTF-8 / binary file
        binary_csv = self.tmp / "binary.csv"
        binary_csv.write_bytes(b"\xff\xfe\x00\x80\x81")
        with self.assertRaises(InvalidCsvFileError) as utf_ctx:
            read_properties_from_csv(binary_csv)
        self.assertIn("UTF-8", str(utf_ctx.exception))

        # Malformed row with extra columns
        malformed_csv = self.tmp / "malformed.csv"
        malformed_csv.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP1,house,London,300000,3,2,https://example.com,EXTRA_CELL\n",
            encoding="utf-8",
        )
        with self.assertRaises(InvalidCsvFileError) as row_ctx:
            read_properties_from_csv(malformed_csv)
        self.assertIn("Malformed CSV row", str(row_ctx.exception))


if __name__ == "__main__":
    unittest.main()
