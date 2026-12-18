# ==============================================================================
# File: test/black_box/test_csv_importer.py
# Purpose: Pynguin black-box random tests (--algorithm RANDOM) for src/csv_importer.py.
# ==============================================================================
#  This file was automatically generated using Pynguin.

import random as _pynguin_random
import pytest
import weakref as _pynguin_weakref

_pynguin_orig_seed = getattr(
    _pynguin_random.Random.seed, "__pynguin_orig__", _pynguin_random.Random.seed
)
_pynguin_tracked = _pynguin_weakref.WeakSet()


def _pynguin_deterministic_seed(self, x=None):
    if x is None:
        x = 99
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import InvalidCsvFileError
import sys
import src.csv_importer

csv_importer_ = sys.modules["src.csv_importer"]
from src.csv_importer import CsvImportResult


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(99)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(99)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = "NBU\naUR"
    assert var_0 == "NBU\naUR"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 557
    assert var_1 == 557
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=1013.79,
        records_imported=var_1,
        records=var_1,
    )
    assert var_2 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )


def test_1():
    var_0 = "NBU\naUR"
    assert var_0 == "NBU\naUR"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 557
    assert var_1 == 557
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=1013.79,
        records_imported=var_1,
        records=var_1,
    )
    assert var_2 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    var_3 = "."
    assert var_3 == "."
    var_4 = 1366
    assert var_4 == 1366
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path={},
        records_read=var_4,
        records_imported=var_4,
        records=var_1,
    )
    assert var_5 == CsvImportResult(
        source_path=".",
        target_path={},
        records_read=1366,
        records_imported=1366,
        records=557,
    )


def test_2():
    var_0 = "NBU\naUR"
    assert var_0 == "NBU\naUR"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 557
    assert var_1 == 557
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=1013.79,
        records_imported=var_1,
        records=var_1,
    )
    assert var_2 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    var_3 = "."
    assert var_3 == "."
    var_4 = 1366
    assert var_4 == 1366
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path={},
        records_read=var_4,
        records_imported=var_4,
        records=var_1,
    )
    assert var_5 == CsvImportResult(
        source_path=".",
        target_path={},
        records_read=1366,
        records_imported=1366,
        records=557,
    )
    var_6 = "NBU\naUR"
    assert var_6 == "NBU\naUR"
    var_7 = 557
    assert var_7 == 557
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=1013.79,
        records_imported=var_7,
        records=var_7,
    )
    assert var_8 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    var_9 = float
    var_5.__eq__(other=var_9)


def test_3():
    var_0 = "NBU\naUR"
    assert var_0 == "NBU\naUR"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 557
    assert var_1 == 557
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=1013.79,
        records_imported=var_1,
        records=var_1,
    )
    assert var_2 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    var_3 = tuple
    var_4 = 70
    assert var_4 == 70
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_0,
        records_read=var_4,
        records_imported=var_3,
        records=var_3,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.target_path == "NBU\naUR"
    assert var_5.records_read == 70


def test_4():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(
            fieldnames="public_recordswDescription [wLondonwType ["
        )


def test_5():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=True)


@pytest.mark.xfail(strict=True)
def test_6():
    var_0 = csv_importer_.import_csv_file
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    csv_importer_.import_csv_file(file_path=var_0, target_csv_path=True)


@pytest.mark.xfail(strict=True)
def test_7():
    csv_importer_.check_required_columns(fieldnames=b"\x95", required_columns=-1691)


def test_8():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(
            file_path={"=": False, "Confirm removal of '": -1070.84, "-+-": 1.0}
        )


def test_9():
    var_0 = "NBU\naUR"
    assert var_0 == "NBU\naUR"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 557
    assert var_1 == 557
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=1013.79,
        records_imported=var_1,
        records=var_1,
    )
    assert var_2 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    var_3 = "--min-reliability"
    assert var_3 == "--min-reliability"
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_2)


def test_10():
    var_0 = "NBU\naUR"
    assert var_0 == "NBU\naUR"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 557
    assert var_1 == 557
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=1013.79,
        records_imported=var_1,
        records=var_1,
    )
    assert var_2 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames=[], required_columns={'G"9'})


def test_11():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=())


def test_12():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=None)


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = lambda *args, **kwargs: 250
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    csv_importer_.check_required_columns(fieldnames=var_0)


def test_14():
    var_0 = (
        lambda *args, **kwargs: "add Remove an unwanted data source. Removal cancelled. New description."
    )
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_0, required_columns=var_0)


def test_15():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=complex(2734.7677, -2537.3782))


@pytest.mark.xfail(strict=True)
def test_16():
    csv_importer_.check_required_columns(fieldnames=complex(2271.427051, 1039.595966))


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = set
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    csv_importer_.format_imported_records_table(records=var_0)


def test_18():
    var_0 = "NBU\naUR"
    assert var_0 == "NBU\naUR"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 557
    assert var_1 == 557
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=1013.79,
        records_imported=var_1,
        records=var_1,
    )
    assert var_2 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    var_3 = "NBU\naUR"
    assert var_3 == "NBU\naUR"
    var_4 = 557
    assert var_4 == 557
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_3,
        records_read=1013.79,
        records_imported=var_4,
        records=var_4,
    )
    assert var_5 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    var_6 = "."
    assert var_6 == "."
    var_7 = 1366
    assert var_7 == 1366
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path={},
        records_read=var_7,
        records_imported=var_7,
        records=var_4,
    )
    assert var_8 == CsvImportResult(
        source_path=".",
        target_path={},
        records_read=1366,
        records_imported=1366,
        records=557,
    )
    var_2.__eq__(other=3886)


def test_19():
    var_0 = "Price-.csv"
    assert var_0 == "Price-.csv"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path="O\x0cq8.zW\t!")


def test_20():
    var_0 = "dDn\nRN=c9y&Cw"
    assert var_0 == "dDn\nRN=c9y&Cw"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "update"
    assert var_1 == "update"
    var_2 = 8
    assert var_2 == 8
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_2)


def test_21():
    var_0 = "NBU\naUR"
    assert var_0 == "NBU\naUR"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 557
    assert var_1 == 557
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=1013.79,
        records_imported=var_1,
        records=var_1,
    )
    assert var_2 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_2)


def test_22():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=(1.0,))


def test_23():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path=b"\x06\xf7\xd67LgU\x81\nq\xa6", required_columns={}
        )


def test_24():
    var_0 = "NBU\naUR"
    assert var_0 == "NBU\naUR"
    assert csv_importer_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert csv_importer_.REQUIRED_CSV_COLUMNS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 557
    assert var_1 == 557
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=1013.79,
        records_imported=var_1,
        records=var_1,
    )
    assert var_2 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    var_3 = tuple
    var_4 = 70
    assert var_4 == 70
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_0,
        records_read=var_4,
        records_imported=var_3,
        records=var_3,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.target_path == "NBU\naUR"
    assert var_5.records_read == 70
    var_6 = "NBU\naUR"
    assert var_6 == "NBU\naUR"
    var_7 = 557
    assert var_7 == 557
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=1013.79,
        records_imported=var_7,
        records=var_7,
    )
    assert var_8 == CsvImportResult(
        source_path="NBU\naUR",
        target_path="NBU\naUR",
        records_read=1013.79,
        records_imported=557,
        records=557,
    )
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=2791)
