# ==============================================================================
# File: 259053956_sasidaran66/test/user_stories/test_s1_us2_csv_importer.py
# Purpose: Acceptance tests for Sprint 01 User Story 2
#          (CSV Data Importing: upload, read, check columns, error reporting).
# ==============================================================================

"""Sprint 01 User Story 2 Tests (Student User ID: 259053956_sasidaran66)."""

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
from src.exceptions import InvalidCsvFileError
from src.file_storage import load_properties_csv


# --- Test Suite ---
class TestS1US2CsvImporting(unittest.TestCase):
    """Acceptance criteria tests for CSV Data Importing."""

    # Create an isolated temporary workspace for upload and target CSV files.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)

    # AC1 & AC2: Upload a valid CSV file and persist records into storage.
    def test_upload_and_import_valid_csv(self) -> None:
        upload = self.tmp / "listings.csv"
        target = self.tmp / "Data" / "properties.csv"
        upload.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url,area_sqm,floor_area\n"
            "PROP101,apartment,London E1,425000,2,1,https://example.com/101,68.5,68.5\n",
            encoding="utf-8",
        )

        result = import_csv_file(upload, target_csv_path=target, persist=True)
        self.assertEqual(result.records_read, 1)
        self.assertEqual(result.records_imported, 1)
        self.assertEqual(result.records[0]["area_sqm"], "68.5")

        stored = load_properties_csv(target)
        self.assertEqual(len(stored), 1)
        self.assertEqual(stored[0]["floor_area"], "68.5")

    # AC2: Read CSV rows accurately including BOM and case-insensitive column headers.
    def test_read_normalizes_headers_and_preserves_values(self) -> None:
        upload = self.tmp / "case_headers.csv"
        upload.write_text(
            "\ufeffProperty_ID, PROPERTY_TYPE ,Location,Price,Bedrooms,Bathrooms,Listing_URL\n"
            "PROP202,studio,Leeds LS1,145,1,1,https://example.com/202\n",
            encoding="utf-8",
        )
        rows = read_properties_from_csv(upload)
        self.assertEqual(tuple(rows[0].keys()), REQUIRED_CSV_COLUMNS)
        self.assertEqual(rows[0]["property_id"], "PROP202")
        table = format_imported_records_table(rows)
        self.assertIn("PROP202", table)

    # AC3: Reject CSV files missing required columns and identify missing names.
    def test_check_required_columns_reports_missing_names(self) -> None:
        bad_csv = self.tmp / "missing.csv"
        bad_csv.write_text(
            "property_id,property_type,location,bedrooms,bathrooms\n"
            "PROP1,house,Oxford,3,2\n",
            encoding="utf-8",
        )
        with self.assertRaises(InvalidCsvFileError) as ctx:
            read_properties_from_csv(bad_csv)
        self.assertIn("price", str(ctx.exception))
        self.assertIn("listing_url", str(ctx.exception))
        with self.assertRaises(InvalidCsvFileError):
            check_required_columns([])

    # AC4: Report clear errors for missing files, wrong extensions, empty files, and malformed rows.
    def test_invalid_uploads_raise_clear_errors(self) -> None:
        with self.assertRaises(InvalidCsvFileError):
            validate_csv_upload(self.tmp / "missing.csv")

        txt_path = self.tmp / "not_csv.txt"
        txt_path.write_text("data", encoding="utf-8")
        with self.assertRaises(InvalidCsvFileError):
            validate_csv_upload(txt_path)

        malformed = self.tmp / "malformed.csv"
        malformed.write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "PROP1,house,Bristol,300000,3,2\n",
            encoding="utf-8",
        )
        with self.assertRaises(InvalidCsvFileError):
            read_properties_from_csv(malformed)


if __name__ == "__main__":
    unittest.main()