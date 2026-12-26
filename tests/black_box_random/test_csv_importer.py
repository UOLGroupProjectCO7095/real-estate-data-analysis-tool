# ==============================================================================
# File: test/black_box/test_csv_importer.py
# Purpose: Pynguin-generated black-box tests (RANDOM) covering API inputs & edge cases.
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
        x = 1798233902126238900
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
    _pynguin_random.seed(1798233902126238900)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1798233902126238900)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None


def test_1():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_2():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = var_5.__eq__(other=var_9)
    assert var_10 is False


def test_3():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = var_5.__eq__(other=var_5)
    assert var_10 is True


def test_4():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = -3895
    assert var_8 == -3895
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_6,
        records_read=var_8,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert isinstance(var_9.source_path, csv_importer_.CsvImportResult)
    assert var_9.records_read == -3895
    assert var_9.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_9.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_7.__eq__(other=var_4)


def test_5():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1


def test_6():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = -3895
    assert var_7 == -3895
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_5,
        records_read=var_7,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert isinstance(var_8.source_path, csv_importer_.CsvImportResult)
    assert var_8.records_read == -3895
    assert var_8.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_8.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = -1340
    assert var_13 == -1340
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=var_3,
        records_read=var_1,
        records_imported=var_13,
        records=945,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.target_path == "data-property-type"
    assert var_14.records_read == -1
    assert var_14.records_imported == -1340
    assert var_14.records == 945


def test_7():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = -3895
    assert var_8 == -3895
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_6,
        records_read=var_8,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert isinstance(var_9.source_path, csv_importer_.CsvImportResult)
    assert var_9.records_read == -3895
    assert var_9.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_9.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_7.__eq__(other=var_6)


def test_8():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))


def test_9():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None


def test_10():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_3.__eq__(other=var_2)


def test_11():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = -3895
    assert var_7 == -3895
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_5,
        records_read=var_7,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert isinstance(var_8.source_path, csv_importer_.CsvImportResult)
    assert var_8.records_read == -3895
    assert var_8.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_8.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_9 = "#Y1"
    assert var_9 == "#Y1"
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_5,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "#Y1"
    assert var_10.target_path == "#Y1"
    assert var_10.records_imported == 850
    assert var_10.records is None
    var_11 = "data-property-type"
    assert var_11 == "data-property-type"
    var_12 = -474
    assert var_12 == -474
    var_13 = csv_importer_.CsvImportResult
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=-1785.72,
        records_read=var_12,
        records_imported=None,
        records=var_13,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "data-property-type"
    assert var_14.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_14.records_read == -474
    assert var_14.records_imported is None
    var_15 = -3895
    assert var_15 == -3895
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_13,
        records_read=var_15,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert isinstance(var_16.source_path, csv_importer_.CsvImportResult)
    assert var_16.records_read == -3895
    assert var_16.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_16.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_17 = "data-property-type"
    assert var_17 == "data-property-type"
    var_18 = -474
    assert var_18 == -474
    var_19 = csv_importer_.CsvImportResult
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=-1785.72,
        records_read=var_18,
        records_imported=None,
        records=var_19,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "data-property-type"
    assert var_20.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_20.records_read == -474
    assert var_20.records_imported is None
    var_21 = "data-property-type"
    assert var_21 == "data-property-type"
    var_22 = -474
    assert var_22 == -474
    var_23 = csv_importer_.CsvImportResult
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=-1785.72,
        records_read=var_22,
        records_imported=None,
        records=var_23,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "data-property-type"
    assert var_24.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_24.records_read == -474
    assert var_24.records_imported is None
    var_25 = lambda *args, **kwargs: False
    var_26 = -1
    assert var_26 == -1
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=var_25,
        records_read=var_25,
        records_imported=var_26,
        records=var_25,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.records_imported == -1
    var_27.__eq__(other=complex(1460.5485, 1802.0))
    var_29 = -2149
    assert var_29 == -2149
    var_30 = -1137
    assert var_30 == -1137
    var_31 = csv_importer_.CsvImportResult(
        source_path={"http://"},
        target_path=set(),
        records_read=var_29,
        records_imported=var_30,
        records="Missing required history field(s): ",
    )
    assert var_31 == CsvImportResult(
        source_path={"http://"},
        target_path=set(),
        records_read=-2149,
        records_imported=-1137,
        records="Missing required history field(s): ",
    )


def test_12():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = lambda *args, **kwargs: False
    var_13 = -1
    assert var_13 == -1
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_12,
        records_imported=var_13,
        records=var_12,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.records_imported == -1
    var_14.__eq__(other=complex(1460.5485, 1802.0))
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = -3895
    assert var_20 == -3895
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_18,
        records_read=var_20,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert isinstance(var_21.source_path, csv_importer_.CsvImportResult)
    assert var_21.records_read == -3895
    assert var_21.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_21.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_22 = "data-property-type"
    assert var_22 == "data-property-type"
    var_23 = -474
    assert var_23 == -474
    var_24 = csv_importer_.CsvImportResult
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=-1785.72,
        records_read=var_23,
        records_imported=None,
        records=var_24,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.source_path == "data-property-type"
    assert var_25.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_25.records_read == -474
    assert var_25.records_imported is None
    var_26 = "data-property-type"
    assert var_26 == "data-property-type"
    var_27 = -474
    assert var_27 == -474
    var_28 = csv_importer_.CsvImportResult
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=-1785.72,
        records_read=var_27,
        records_imported=None,
        records=var_28,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.source_path == "data-property-type"
    assert var_29.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_29.records_read == -474
    assert var_29.records_imported is None
    var_29.__eq__(other=var_28)
    var_31 = lambda *args, **kwargs: False
    var_32 = -1
    assert var_32 == -1
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=var_31,
        records_read=var_31,
        records_imported=var_32,
        records=var_31,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.records_imported == -1
    var_34 = "DT`"
    assert var_34 == "DT`"
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=var_26,
        records_read=var_26,
        records_imported=var_20,
        records=1000000.0,
    )
    assert var_35 == CsvImportResult(
        source_path="DT`",
        target_path="data-property-type",
        records_read="data-property-type",
        records_imported=-3895,
        records=1000000.0,
    )


def test_13():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_9.__eq__(other=var_8)
    var_11 = "data-property-type"
    assert var_11 == "data-property-type"
    var_12 = -474
    assert var_12 == -474
    var_13 = csv_importer_.CsvImportResult
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=-1785.72,
        records_read=var_12,
        records_imported=None,
        records=var_13,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "data-property-type"
    assert var_14.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_14.records_read == -474
    assert var_14.records_imported is None
    var_15 = -3895
    assert var_15 == -3895
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_13,
        records_read=var_15,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert isinstance(var_16.source_path, csv_importer_.CsvImportResult)
    assert var_16.records_read == -3895
    assert var_16.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_16.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_17 = "#Y1"
    assert var_17 == "#Y1"
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_13,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "#Y1"
    assert var_18.target_path == "#Y1"
    assert var_18.records_imported == 850
    assert var_18.records is None
    var_19 = "data-property-type"
    assert var_19 == "data-property-type"
    var_20 = -474
    assert var_20 == -474
    var_21 = csv_importer_.CsvImportResult
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=-1785.72,
        records_read=var_20,
        records_imported=None,
        records=var_21,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.source_path == "data-property-type"
    assert var_22.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_22.records_read == -474
    assert var_22.records_imported is None
    var_23 = lambda *args, **kwargs: False
    var_24 = -1
    assert var_24 == -1
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_23,
        records_read=var_23,
        records_imported=var_24,
        records=var_23,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.records_imported == -1
    var_25.__eq__(other=complex(1460.5485, 1802.0))
    var_27 = "data-property-type"
    assert var_27 == "data-property-type"
    var_28 = -474
    assert var_28 == -474
    var_29 = csv_importer_.CsvImportResult
    var_30 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=-1785.72,
        records_read=var_28,
        records_imported=None,
        records=var_29,
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.source_path == "data-property-type"
    assert var_30.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_30.records_read == -474
    assert var_30.records_imported is None
    var_25.__eq__(other=set())


def test_14():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)


def test_15():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []


def test_16():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = -3895
    assert var_17 == -3895
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_15,
        records_read=var_17,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert isinstance(var_18.source_path, csv_importer_.CsvImportResult)
    assert var_18.records_read == -3895
    assert var_18.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_18.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_19 = "#Y1"
    assert var_19 == "#Y1"
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_19,
        records_read=var_15,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "#Y1"
    assert var_20.target_path == "#Y1"
    assert var_20.records_imported == 850
    assert var_20.records is None
    var_21 = "<E--reliability"
    assert var_21 == "<E--reliability"
    var_22 = dict
    var_23 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_21,
        records_read="Gs$r",
        records_imported=var_22,
        records=[],
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_23.target_path == "<E--reliability"
    assert var_23.records_read == "Gs$r"
    assert var_23.records == []
    var_23.__eq__(other=None)


def test_17():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = lambda *args, **kwargs: False
    var_10 = -1
    assert var_10 == -1
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_9,
        records_imported=var_10,
        records=var_9,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.records_imported == -1
    var_12 = "<E--reliability"
    assert var_12 == "<E--reliability"
    var_13 = dict
    var_14 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_12,
        records_read="Gs$r",
        records_imported=var_13,
        records=[],
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_14.target_path == "<E--reliability"
    assert var_14.records_read == "Gs$r"
    assert var_14.records == []
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_18.__eq__(other=var_17)
    var_20 = "data-property-type"
    assert var_20 == "data-property-type"
    var_21 = -474
    assert var_21 == -474
    var_22 = csv_importer_.CsvImportResult
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=-1785.72,
        records_read=var_21,
        records_imported=None,
        records=var_22,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "data-property-type"
    assert var_23.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_23.records_read == -474
    assert var_23.records_imported is None
    var_24 = -3895
    assert var_24 == -3895
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_22,
        records_read=var_24,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert isinstance(var_25.source_path, csv_importer_.CsvImportResult)
    assert var_25.records_read == -3895
    assert var_25.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_25.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_26 = "data-property-type"
    assert var_26 == "data-property-type"
    var_27 = -474
    assert var_27 == -474
    var_28 = csv_importer_.CsvImportResult
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=-1785.72,
        records_read=var_27,
        records_imported=None,
        records=var_28,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.source_path == "data-property-type"
    assert var_29.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_29.records_read == -474
    assert var_29.records_imported is None
    var_30 = "              PROPERTY SPECIFICATION EXTRACTION REPORT                .update.Each history record must be a JSON object."
    assert (
        var_30
        == "              PROPERTY SPECIFICATION EXTRACTION REPORT                .update.Each history record must be a JSON object."
    )
    var_31 = "Reliability score between 0.0 and 1.0 (default: 1.0)."
    assert var_31 == "Reliability score between 0.0 and 1.0 (default: 1.0)."
    var_32 = -1426
    assert var_32 == -1426
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=var_31,
        records_read=var_2,
        records_imported=var_32,
        records=var_28,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert (
        var_33.source_path
        == "              PROPERTY SPECIFICATION EXTRACTION REPORT                .update.Each history record must be a JSON object."
    )
    assert var_33.target_path == "Reliability score between 0.0 and 1.0 (default: 1.0)."
    assert var_33.records_imported == -1426


def test_18():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = "<E--reliability"
    assert var_12 == "<E--reliability"
    var_13 = dict
    var_14 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_12,
        records_read="Gs$r",
        records_imported=var_13,
        records=[],
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_14.target_path == "<E--reliability"
    assert var_14.records_read == "Gs$r"
    assert var_14.records == []
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_19 = lambda *args, **kwargs: False
    var_20 = -1
    assert var_20 == -1
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_19,
        records_read=var_19,
        records_imported=var_20,
        records=var_19,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.records_imported == -1
    var_21.__eq__(other=complex(1460.5485, 1802.0))
    var_18.__eq__(other=var_19)
    var_24 = "data-property-type"
    assert var_24 == "data-property-type"
    var_25 = -474
    assert var_25 == -474
    var_26 = csv_importer_.CsvImportResult
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=-1785.72,
        records_read=var_25,
        records_imported=None,
        records=var_26,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.source_path == "data-property-type"
    assert var_27.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_27.records_read == -474
    assert var_27.records_imported is None
    var_28 = -3895
    assert var_28 == -3895
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_26,
        records_read=var_28,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert isinstance(var_29.source_path, csv_importer_.CsvImportResult)
    assert var_29.records_read == -3895
    assert var_29.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_29.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_30 = "#Y1"
    assert var_30 == "#Y1"
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=var_30,
        records_read=var_26,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.source_path == "#Y1"
    assert var_31.target_path == "#Y1"
    assert var_31.records_imported == 850
    assert var_31.records is None
    var_32 = "data-property-type"
    assert var_32 == "data-property-type"
    var_33 = -474
    assert var_33 == -474
    var_34 = csv_importer_.CsvImportResult
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=-1785.72,
        records_read=var_33,
        records_imported=None,
        records=var_34,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert var_35.source_path == "data-property-type"
    assert var_35.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_35.records_read == -474
    assert var_35.records_imported is None
    var_36 = -3895
    assert var_36 == -3895
    var_37 = csv_importer_.CsvImportResult(
        source_path=var_35,
        target_path=var_34,
        records_read=var_36,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_37, csv_importer_.CsvImportResult)
    assert isinstance(var_37.source_path, csv_importer_.CsvImportResult)
    assert var_37.records_read == -3895
    assert var_37.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_37.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_38 = "data-property-type"
    assert var_38 == "data-property-type"
    var_39 = -474
    assert var_39 == -474
    var_40 = csv_importer_.CsvImportResult
    var_41 = csv_importer_.CsvImportResult(
        source_path=var_38,
        target_path=-1785.72,
        records_read=var_39,
        records_imported=None,
        records=var_40,
    )
    assert isinstance(var_41, csv_importer_.CsvImportResult)
    assert var_41.source_path == "data-property-type"
    assert var_41.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_41.records_read == -474
    assert var_41.records_imported is None
    var_41.__eq__(other=var_40)
    var_31.__eq__(other=-1310.17)


def test_19():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_8,
        records_read=var_4,
        records_imported=var_7,
        records=3305,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == -3895
    assert var_10.records_read == -3895
    assert var_10.records_imported == -474
    assert var_10.records == 3305


def test_20():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_11.__eq__(other=var_10)
    var_13 = csv_importer_.format_imported_records_table(records=[])
    assert var_13 == "No property records found in CSV file."


def test_21():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = lambda *args, **kwargs: False
    var_12 = -1
    assert var_12 == -1
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_11,
        records_imported=var_12,
        records=var_11,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.records_imported == -1
    var_13.__eq__(other=complex(1460.5485, 1802.0))
    var_10.__eq__(other=var_11)
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = lambda *args, **kwargs: False
    var_21 = -1
    assert var_21 == -1
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_20,
        records_read=var_20,
        records_imported=var_21,
        records=var_20,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.records_imported == -1
    var_22.__eq__(other=complex(1460.5485, 1802.0))
    var_24 = "data-property-type"
    assert var_24 == "data-property-type"
    var_25 = -474
    assert var_25 == -474
    var_26 = csv_importer_.CsvImportResult
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=-1785.72,
        records_read=var_25,
        records_imported=None,
        records=var_26,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.source_path == "data-property-type"
    assert var_27.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_27.records_read == -474
    assert var_27.records_imported is None
    var_28 = -3895
    assert var_28 == -3895
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_26,
        records_read=var_28,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert isinstance(var_29.source_path, csv_importer_.CsvImportResult)
    assert var_29.records_read == -3895
    assert var_29.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_29.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_30 = "#Y1"
    assert var_30 == "#Y1"
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=var_30,
        records_read=var_26,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.source_path == "#Y1"
    assert var_31.target_path == "#Y1"
    assert var_31.records_imported == 850
    assert var_31.records is None
    var_32 = 277
    assert var_32 == 277
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=var_21,
        records_read=var_32,
        records_imported=var_2,
        records=var_8,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.source_path == -1
    assert var_33.target_path == -1
    assert var_33.records_read == 277
    assert var_33.records == -474


def test_22():
    var_0 = "-dCEw~"
    assert var_0 == "-dCEw~"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_0,
    )
    assert var_1 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )


def test_23():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = csv_importer_.CsvImportResult(
        source_path={
            '\': expected {"errors": [...]}.': True,
            "collection_errors.json": 10.0,
        },
        target_path=var_8,
        records_read=False,
        records_imported=False,
        records=var_4,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == {
        '\': expected {"errors": [...]}.': True,
        "collection_errors.json": 10.0,
    }
    assert var_12.target_path == "data-property-type"
    assert var_12.records_read is False
    assert var_12.records_imported is False


def test_24():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = "<E--reliability"
    assert var_12 == "<E--reliability"
    var_13 = dict
    var_14 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_12,
        records_read="Gs$r",
        records_imported=var_13,
        records=[],
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_14.target_path == "<E--reliability"
    assert var_14.records_read == "Gs$r"
    assert var_14.records == []
    var_15 = -1685
    assert var_15 == -1685
    var_16 = csv_importer_.CsvImportResult(
        source_path={},
        target_path=b"\xa9\x19\x80\x89\xbb\xbb",
        records_read=var_15,
        records_imported=[],
        records=var_3,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == {}
    assert var_16.target_path == b"\xa9\x19\x80\x89\xbb\xbb"
    assert var_16.records_read == -1685
    assert var_16.records_imported == []
    assert isinstance(var_16.records, csv_importer_.CsvImportResult)


def test_25():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = var_2.__eq__(other=var_2)
    assert var_3 is True


def test_26():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = lambda *args, **kwargs: False
    var_9 = -1
    assert var_9 == -1
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_8,
        records_imported=var_9,
        records=var_8,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.records_imported == -1
    var_11 = "<E--reliability"
    assert var_11 == "<E--reliability"
    var_12 = dict
    var_13 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_11,
        records_read="Gs$r",
        records_imported=var_12,
        records=[],
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_13.target_path == "<E--reliability"
    assert var_13.records_read == "Gs$r"
    assert var_13.records == []
    var_13.__eq__(other=5174.74)


def test_27():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_3.__eq__(other=var_2)
    var_5 = "data-property-type"
    assert var_5 == "data-property-type"
    var_6 = -474
    assert var_6 == -474
    var_7 = csv_importer_.CsvImportResult
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=-1785.72,
        records_read=var_6,
        records_imported=None,
        records=var_7,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert var_8.source_path == "data-property-type"
    assert var_8.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_8.records_read == -474
    assert var_8.records_imported is None
    var_9 = -3895
    assert var_9 == -3895
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_7,
        records_read=var_9,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert isinstance(var_10.source_path, csv_importer_.CsvImportResult)
    assert var_10.records_read == -3895
    assert var_10.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_10.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_11 = lambda *args, **kwargs: False
    var_12 = -1
    assert var_12 == -1
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_11,
        records_imported=var_12,
        records=var_11,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.records_imported == -1
    var_14 = var_13.__eq__(other=var_13)
    assert var_14 is True
    var_15 = "-dCEw~"
    assert var_15 == "-dCEw~"
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_15,
        records_read=var_15,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_15,
    )
    assert var_16 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_17 = "data-property-type"
    assert var_17 == "data-property-type"
    var_18 = -474
    assert var_18 == -474
    var_19 = csv_importer_.CsvImportResult
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=-1785.72,
        records_read=var_18,
        records_imported=None,
        records=var_19,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "data-property-type"
    assert var_20.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_20.records_read == -474
    assert var_20.records_imported is None
    var_21 = -3895
    assert var_21 == -3895
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_19,
        records_read=var_21,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert isinstance(var_22.source_path, csv_importer_.CsvImportResult)
    assert var_22.records_read == -3895
    assert var_22.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_22.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_23 = "#Y1"
    assert var_23 == "#Y1"
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_23,
        records_read=var_19,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "#Y1"
    assert var_24.target_path == "#Y1"
    assert var_24.records_imported == 850
    assert var_24.records is None
    var_25 = "data-property-type"
    assert var_25 == "data-property-type"
    var_26 = -474
    assert var_26 == -474
    var_27 = csv_importer_.CsvImportResult
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=-1785.72,
        records_read=var_26,
        records_imported=None,
        records=var_27,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.source_path == "data-property-type"
    assert var_28.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_28.records_read == -474
    assert var_28.records_imported is None
    var_29 = lambda *args, **kwargs: False
    var_30 = -1
    assert var_30 == -1
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=var_29,
        records_read=var_29,
        records_imported=var_30,
        records=var_29,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.records_imported == -1
    var_31.__eq__(other=complex(1460.5485, 1802.0))
    var_28.__eq__(other=var_29)
    var_34 = lambda *args, **kwargs: False
    var_35 = -1
    assert var_35 == -1
    var_36 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=var_34,
        records_read=var_34,
        records_imported=var_35,
        records=var_34,
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert var_36.records_imported == -1
    var_37 = "data-property-type"
    assert var_37 == "data-property-type"
    var_38 = -474
    assert var_38 == -474
    var_39 = csv_importer_.CsvImportResult
    var_40 = csv_importer_.CsvImportResult(
        source_path=var_37,
        target_path=-1785.72,
        records_read=var_38,
        records_imported=None,
        records=var_39,
    )
    assert isinstance(var_40, csv_importer_.CsvImportResult)
    assert var_40.source_path == "data-property-type"
    assert var_40.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_40.records_read == -474
    assert var_40.records_imported is None
    var_41 = lambda *args, **kwargs: False
    var_42 = -1
    assert var_42 == -1
    var_43 = csv_importer_.CsvImportResult(
        source_path=var_41,
        target_path=var_41,
        records_read=var_41,
        records_imported=var_42,
        records=var_41,
    )
    assert isinstance(var_43, csv_importer_.CsvImportResult)
    assert var_43.records_imported == -1
    var_43.__eq__(other=complex(1460.5485, 1802.0))
    var_45 = "data-property-type"
    assert var_45 == "data-property-type"
    var_46 = -474
    assert var_46 == -474
    var_47 = csv_importer_.CsvImportResult
    var_48 = csv_importer_.CsvImportResult(
        source_path=var_45,
        target_path=-1785.72,
        records_read=var_46,
        records_imported=None,
        records=var_47,
    )
    assert isinstance(var_48, csv_importer_.CsvImportResult)
    assert var_48.source_path == "data-property-type"
    assert var_48.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_48.records_read == -474
    assert var_48.records_imported is None
    var_49 = "<E--reliability"
    assert var_49 == "<E--reliability"
    var_50 = dict
    var_51 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_49,
        records_read="Gs$r",
        records_imported=var_50,
        records=[],
    )
    assert isinstance(var_51, csv_importer_.CsvImportResult)
    assert var_51.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_51.target_path == "<E--reliability"
    assert var_51.records_read == "Gs$r"
    assert var_51.records == []
    var_52 = csv_importer_.CsvImportResult(
        source_path=var_45,
        target_path=var_45,
        records_read=None,
        records_imported=set(),
        records="day_of_month must be between 1 and 31.?--max-retries",
    )
    assert var_52 == CsvImportResult(
        source_path="data-property-type",
        target_path="data-property-type",
        records_read=None,
        records_imported=set(),
        records="day_of_month must be between 1 and 31.?--max-retries",
    )


def test_28():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = lambda *args, **kwargs: False
    var_9 = -1
    assert var_9 == -1
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_8,
        records_imported=var_9,
        records=var_8,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.records_imported == -1
    csv_importer_.check_required_columns(fieldnames=var_0, required_columns=var_0)


def test_29():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_7.__eq__(other=var_6)
    var_9 = "<E--reliability"
    assert var_9 == "<E--reliability"
    var_10 = dict
    var_11 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_9,
        records_read="Gs$r",
        records_imported=var_10,
        records=[],
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_11.target_path == "<E--reliability"
    assert var_11.records_read == "Gs$r"
    assert var_11.records == []
    var_12 = "data-property-type"
    assert var_12 == "data-property-type"
    var_13 = -474
    assert var_13 == -474
    var_14 = csv_importer_.CsvImportResult
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=-1785.72,
        records_read=var_13,
        records_imported=None,
        records=var_14,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "data-property-type"
    assert var_15.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_15.records_read == -474
    assert var_15.records_imported is None
    var_16 = -3895
    assert var_16 == -3895
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_14,
        records_read=var_16,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert isinstance(var_17.source_path, csv_importer_.CsvImportResult)
    assert var_17.records_read == -3895
    assert var_17.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_17.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_18 = "data-property-type"
    assert var_18 == "data-property-type"
    var_19 = -474
    assert var_19 == -474
    var_20 = csv_importer_.CsvImportResult
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=-1785.72,
        records_read=var_19,
        records_imported=None,
        records=var_20,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.source_path == "data-property-type"
    assert var_21.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_21.records_read == -474
    assert var_21.records_imported is None
    var_22 = lambda *args, **kwargs: False
    var_23 = -1
    assert var_23 == -1
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=var_22,
        records_read=var_22,
        records_imported=var_23,
        records=var_22,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.records_imported == -1
    var_24.__eq__(other=complex(1460.5485, 1802.0))
    var_26 = "-dCEw~"
    assert var_26 == "-dCEw~"
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=var_26,
        records_read=var_26,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_26,
    )
    assert var_27 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_28 = lambda *args, **kwargs: False
    var_29 = -1
    assert var_29 == -1
    var_30 = csv_importer_.CsvImportResult(
        source_path=var_28,
        target_path=var_28,
        records_read=var_28,
        records_imported=var_29,
        records=var_28,
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.records_imported == -1
    var_31 = var_30.__eq__(other=var_30)
    assert var_31 is True
    var_32 = "data-property-type"
    assert var_32 == "data-property-type"
    var_33 = -474
    assert var_33 == -474
    var_34 = csv_importer_.CsvImportResult
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=-1785.72,
        records_read=var_33,
        records_imported=None,
        records=var_34,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert var_35.source_path == "data-property-type"
    assert var_35.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_35.records_read == -474
    assert var_35.records_imported is None
    var_36 = lambda *args, **kwargs: False
    var_37 = -1
    assert var_37 == -1
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=var_36,
        records_read=var_36,
        records_imported=var_37,
        records=var_36,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert var_38.records_imported == -1
    var_38.__eq__(other=complex(1460.5485, 1802.0))
    var_35.__eq__(other=var_36)
    var_41 = "data-property-type"
    assert var_41 == "data-property-type"
    var_42 = -474
    assert var_42 == -474
    var_43 = csv_importer_.CsvImportResult
    var_44 = csv_importer_.CsvImportResult(
        source_path=var_41,
        target_path=-1785.72,
        records_read=var_42,
        records_imported=None,
        records=var_43,
    )
    assert isinstance(var_44, csv_importer_.CsvImportResult)
    assert var_44.source_path == "data-property-type"
    assert var_44.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_44.records_read == -474
    assert var_44.records_imported is None
    var_45 = -3895
    assert var_45 == -3895
    var_46 = csv_importer_.CsvImportResult(
        source_path=var_44,
        target_path=var_43,
        records_read=var_45,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_46, csv_importer_.CsvImportResult)
    assert isinstance(var_46.source_path, csv_importer_.CsvImportResult)
    assert var_46.records_read == -3895
    assert var_46.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_46.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_47 = "#Y1"
    assert var_47 == "#Y1"
    var_48 = csv_importer_.CsvImportResult(
        source_path=var_47,
        target_path=var_47,
        records_read=var_43,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_48, csv_importer_.CsvImportResult)
    assert var_48.source_path == "#Y1"
    assert var_48.target_path == "#Y1"
    assert var_48.records_imported == 850
    assert var_48.records is None
    var_49 = var_44.__eq__(other=var_46)
    assert var_49 is False


def test_30():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = "data-property-type"
    assert var_10 == "data-property-type"
    var_11 = -474
    assert var_11 == -474
    var_12 = csv_importer_.CsvImportResult
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=-1785.72,
        records_read=var_11,
        records_imported=None,
        records=var_12,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == "data-property-type"
    assert var_13.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_13.records_read == -474
    assert var_13.records_imported is None
    var_14 = lambda *args, **kwargs: False
    var_15 = -1
    assert var_15 == -1
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_14,
        records_read=var_14,
        records_imported=var_15,
        records=var_14,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.records_imported == -1
    var_16.__eq__(other=complex(1460.5485, 1802.0))
    var_18 = lambda *args, **kwargs: False
    var_19 = -1
    assert var_19 == -1
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=var_18,
        records_read=var_18,
        records_imported=var_19,
        records=var_18,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.records_imported == -1
    var_21 = var_20.__eq__(other=var_20)
    assert var_21 is True
    var_22 = "<E--reliability"
    assert var_22 == "<E--reliability"
    var_23 = dict
    var_24 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_22,
        records_read="Gs$r",
        records_imported=var_23,
        records=[],
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_24.target_path == "<E--reliability"
    assert var_24.records_read == "Gs$r"
    assert var_24.records == []
    var_25 = "data-property-type"
    assert var_25 == "data-property-type"
    var_26 = -474
    assert var_26 == -474
    var_27 = csv_importer_.CsvImportResult
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=-1785.72,
        records_read=var_26,
        records_imported=None,
        records=var_27,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.source_path == "data-property-type"
    assert var_28.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_28.records_read == -474
    assert var_28.records_imported is None
    var_28.__eq__(other=var_27)
    var_30 = "data-property-type"
    assert var_30 == "data-property-type"
    var_31 = -474
    assert var_31 == -474
    var_32 = csv_importer_.CsvImportResult
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=-1785.72,
        records_read=var_31,
        records_imported=None,
        records=var_32,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.source_path == "data-property-type"
    assert var_33.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_33.records_read == -474
    assert var_33.records_imported is None
    var_34 = -3895
    assert var_34 == -3895
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_33,
        target_path=var_32,
        records_read=var_34,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert isinstance(var_35.source_path, csv_importer_.CsvImportResult)
    assert var_35.records_read == -3895
    assert var_35.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_35.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_36 = "#Y1"
    assert var_36 == "#Y1"
    var_37 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=var_36,
        records_read=var_32,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_37, csv_importer_.CsvImportResult)
    assert var_37.source_path == "#Y1"
    assert var_37.target_path == "#Y1"
    assert var_37.records_imported == 850
    assert var_37.records is None
    var_38 = lambda *args, **kwargs: False
    var_39 = -1
    assert var_39 == -1
    var_40 = csv_importer_.CsvImportResult(
        source_path=var_38,
        target_path=var_38,
        records_read=var_38,
        records_imported=var_39,
        records=var_38,
    )
    assert isinstance(var_40, csv_importer_.CsvImportResult)
    assert var_40.records_imported == -1
    var_41 = "-dCEw~"
    assert var_41 == "-dCEw~"
    var_42 = csv_importer_.CsvImportResult(
        source_path=var_41,
        target_path=var_41,
        records_read=var_41,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_41,
    )
    assert var_42 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_43 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=var_38,
        records_read=var_34,
        records_imported=var_13,
        records=250,
    )
    assert isinstance(var_43, csv_importer_.CsvImportResult)
    assert var_43.source_path == "#Y1"
    assert var_43.records_read == -3895
    assert isinstance(var_43.records_imported, csv_importer_.CsvImportResult)
    assert var_43.records == 250


def test_31():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_12.__eq__(other=complex(1460.5485, 1802.0))
    var_9.__eq__(other=var_10)
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_19 = var_5.__eq__(other=var_3)
    assert var_19 is False


def test_32():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = lambda *args, **kwargs: False
    var_10 = -1
    assert var_10 == -1
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_9,
        records_imported=var_10,
        records=var_9,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.records_imported == -1
    var_12 = var_11.__eq__(other=var_11)
    assert var_12 is True
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = -3895
    assert var_17 == -3895
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_15,
        records_read=var_17,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert isinstance(var_18.source_path, csv_importer_.CsvImportResult)
    assert var_18.records_read == -3895
    assert var_18.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_18.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_19 = "#Y1"
    assert var_19 == "#Y1"
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_19,
        records_read=var_15,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "#Y1"
    assert var_20.target_path == "#Y1"
    assert var_20.records_imported == 850
    assert var_20.records is None
    var_21 = "-dCEw~"
    assert var_21 == "-dCEw~"
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=var_21,
        records_read=var_21,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_21,
    )
    assert var_22 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_23 = "data-property-type"
    assert var_23 == "data-property-type"
    var_24 = -474
    assert var_24 == -474
    var_25 = csv_importer_.CsvImportResult
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=-1785.72,
        records_read=var_24,
        records_imported=None,
        records=var_25,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == "data-property-type"
    assert var_26.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_26.records_read == -474
    assert var_26.records_imported is None
    var_26.__eq__(other=var_25)
    var_28 = "data-property-type"
    assert var_28 == "data-property-type"
    var_29 = -474
    assert var_29 == -474
    var_30 = csv_importer_.CsvImportResult
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_28,
        target_path=-1785.72,
        records_read=var_29,
        records_imported=None,
        records=var_30,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.source_path == "data-property-type"
    assert var_31.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_31.records_read == -474
    assert var_31.records_imported is None
    var_32 = lambda *args, **kwargs: False
    var_33 = -1
    assert var_33 == -1
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=var_32,
        records_read=var_32,
        records_imported=var_33,
        records=var_32,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert var_34.records_imported == -1
    var_34.__eq__(other=complex(1460.5485, 1802.0))
    var_36 = lambda *args, **kwargs: False
    var_37 = -1
    assert var_37 == -1
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=var_36,
        records_read=var_36,
        records_imported=var_37,
        records=var_36,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert var_38.records_imported == -1
    var_31.__eq__(other=var_25)


def test_33():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = var_2.__eq__(other=var_2)
    assert var_3 is True
    var_4 = "-dCEw~"
    assert var_4 == "-dCEw~"
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_4,
    )
    assert var_5 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = "data-property-type"
    assert var_10 == "data-property-type"
    var_11 = -474
    assert var_11 == -474
    var_12 = csv_importer_.CsvImportResult
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=-1785.72,
        records_read=var_11,
        records_imported=None,
        records=var_12,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == "data-property-type"
    assert var_13.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_13.records_read == -474
    assert var_13.records_imported is None
    var_14 = -3895
    assert var_14 == -3895
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_12,
        records_read=var_14,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert isinstance(var_15.source_path, csv_importer_.CsvImportResult)
    assert var_15.records_read == -3895
    assert var_15.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_15.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_16 = "#Y1"
    assert var_16 == "#Y1"
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_16,
        records_read=var_12,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "#Y1"
    assert var_17.target_path == "#Y1"
    assert var_17.records_imported == 850
    assert var_17.records is None
    var_18 = "data-property-type"
    assert var_18 == "data-property-type"
    var_19 = -474
    assert var_19 == -474
    var_20 = csv_importer_.CsvImportResult
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=-1785.72,
        records_read=var_19,
        records_imported=None,
        records=var_20,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.source_path == "data-property-type"
    assert var_21.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_21.records_read == -474
    assert var_21.records_imported is None
    var_22 = -3895
    assert var_22 == -3895
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=var_20,
        records_read=var_22,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert isinstance(var_23.source_path, csv_importer_.CsvImportResult)
    assert var_23.records_read == -3895
    assert var_23.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_23.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_24 = "<E--reliability"
    assert var_24 == "<E--reliability"
    var_25 = dict
    var_26 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_24,
        records_read="Gs$r",
        records_imported=var_25,
        records=[],
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_26.target_path == "<E--reliability"
    assert var_26.records_read == "Gs$r"
    assert var_26.records == []
    var_27 = lambda *args, **kwargs: False
    var_28 = -1
    assert var_28 == -1
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_27,
        records_read=var_27,
        records_imported=var_28,
        records=var_27,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.records_imported == -1
    var_30 = "data-property-type"
    assert var_30 == "data-property-type"
    var_31 = -474
    assert var_31 == -474
    var_32 = csv_importer_.CsvImportResult
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=-1785.72,
        records_read=var_31,
        records_imported=None,
        records=var_32,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.source_path == "data-property-type"
    assert var_33.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_33.records_read == -474
    assert var_33.records_imported is None
    var_34 = lambda *args, **kwargs: False
    var_35 = -1
    assert var_35 == -1
    var_36 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=var_34,
        records_read=var_34,
        records_imported=var_35,
        records=var_34,
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert var_36.records_imported == -1
    var_36.__eq__(other=complex(1460.5485, 1802.0))
    var_33.__eq__(other=var_34)
    var_39 = "data-property-type"
    assert var_39 == "data-property-type"
    var_40 = -474
    assert var_40 == -474
    var_41 = csv_importer_.CsvImportResult
    var_42 = csv_importer_.CsvImportResult(
        source_path=var_39,
        target_path=-1785.72,
        records_read=var_40,
        records_imported=None,
        records=var_41,
    )
    assert isinstance(var_42, csv_importer_.CsvImportResult)
    assert var_42.source_path == "data-property-type"
    assert var_42.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_42.records_read == -474
    assert var_42.records_imported is None
    var_42.__eq__(other=var_41)
    var_44 = "data-property-type"
    assert var_44 == "data-property-type"
    var_45 = -474
    assert var_45 == -474
    var_46 = csv_importer_.CsvImportResult
    var_47 = csv_importer_.CsvImportResult(
        source_path=var_44,
        target_path=-1785.72,
        records_read=var_45,
        records_imported=None,
        records=var_46,
    )
    assert isinstance(var_47, csv_importer_.CsvImportResult)
    assert var_47.source_path == "data-property-type"
    assert var_47.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_47.records_read == -474
    assert var_47.records_imported is None
    var_48 = lambda *args, **kwargs: False
    var_49 = -1
    assert var_49 == -1
    var_50 = csv_importer_.CsvImportResult(
        source_path=var_48,
        target_path=var_48,
        records_read=var_48,
        records_imported=var_49,
        records=var_48,
    )
    assert isinstance(var_50, csv_importer_.CsvImportResult)
    assert var_50.records_imported == -1
    var_50.__eq__(other=complex(1460.5485, 1802.0))
    var_47.__eq__(other=1000.0)


def test_34():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_12.__eq__(other=complex(1460.5485, 1802.0))
    var_14 = "data-property-type"
    assert var_14 == "data-property-type"
    var_15 = -474
    assert var_15 == -474
    var_16 = csv_importer_.CsvImportResult
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=-1785.72,
        records_read=var_15,
        records_imported=None,
        records=var_16,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "data-property-type"
    assert var_17.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_17.records_read == -474
    assert var_17.records_imported is None
    var_17.__eq__(other=var_16)
    var_19 = "data-property-type"
    assert var_19 == "data-property-type"
    var_20 = -474
    assert var_20 == -474
    var_21 = csv_importer_.CsvImportResult
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=-1785.72,
        records_read=var_20,
        records_imported=None,
        records=var_21,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.source_path == "data-property-type"
    assert var_22.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_22.records_read == -474
    assert var_22.records_imported is None
    var_17.__eq__(other=var_0)


def test_35():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_5.__eq__(other=None)


def test_36():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = -3895
    assert var_11 == -3895
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_9,
        records_read=var_11,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert isinstance(var_12.source_path, csv_importer_.CsvImportResult)
    assert var_12.records_read == -3895
    assert var_12.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_12.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_13 = "#Y1"
    assert var_13 == "#Y1"
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_9,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "#Y1"
    assert var_14.target_path == "#Y1"
    assert var_14.records_imported == 850
    assert var_14.records is None
    var_12.__eq__(other=None)
    var_16 = "-dCEw~"
    assert var_16 == "-dCEw~"
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_16,
        records_read=var_16,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_16,
    )
    assert var_17 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_18 = "data-property-type"
    assert var_18 == "data-property-type"
    var_19 = -474
    assert var_19 == -474
    var_20 = csv_importer_.CsvImportResult
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=-1785.72,
        records_read=var_19,
        records_imported=None,
        records=var_20,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.source_path == "data-property-type"
    assert var_21.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_21.records_read == -474
    assert var_21.records_imported is None
    var_22 = lambda *args, **kwargs: False
    var_23 = -1
    assert var_23 == -1
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=var_22,
        records_read=var_22,
        records_imported=var_23,
        records=var_22,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.records_imported == -1
    var_24.__eq__(other=complex(1460.5485, 1802.0))
    var_21.__eq__(other=var_22)
    var_27 = lambda *args, **kwargs: False
    var_28 = -1
    assert var_28 == -1
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_27,
        records_read=var_27,
        records_imported=var_28,
        records=var_27,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.records_imported == -1
    var_30 = var_29.__eq__(other=var_29)
    assert var_30 is True
    var_31 = "data-property-type"
    assert var_31 == "data-property-type"
    var_32 = -474
    assert var_32 == -474
    var_33 = csv_importer_.CsvImportResult
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=-1785.72,
        records_read=var_32,
        records_imported=None,
        records=var_33,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert var_34.source_path == "data-property-type"
    assert var_34.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_34.records_read == -474
    assert var_34.records_imported is None
    var_35 = -3895
    assert var_35 == -3895
    var_36 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=var_33,
        records_read=var_35,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert isinstance(var_36.source_path, csv_importer_.CsvImportResult)
    assert var_36.records_read == -3895
    assert var_36.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_36.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_37 = "#Y1"
    assert var_37 == "#Y1"
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_37,
        target_path=var_37,
        records_read=var_33,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert var_38.source_path == "#Y1"
    assert var_38.target_path == "#Y1"
    assert var_38.records_imported == 850
    assert var_38.records is None
    var_39 = "data-property-type"
    assert var_39 == "data-property-type"
    var_40 = -474
    assert var_40 == -474
    var_41 = csv_importer_.CsvImportResult
    var_42 = csv_importer_.CsvImportResult(
        source_path=var_39,
        target_path=-1785.72,
        records_read=var_40,
        records_imported=None,
        records=var_41,
    )
    assert isinstance(var_42, csv_importer_.CsvImportResult)
    assert var_42.source_path == "data-property-type"
    assert var_42.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_42.records_read == -474
    assert var_42.records_imported is None
    var_43 = -3895
    assert var_43 == -3895
    var_44 = csv_importer_.CsvImportResult(
        source_path=var_42,
        target_path=var_41,
        records_read=var_43,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_44, csv_importer_.CsvImportResult)
    assert isinstance(var_44.source_path, csv_importer_.CsvImportResult)
    assert var_44.records_read == -3895
    assert var_44.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_44.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_45 = lambda *args, **kwargs: False
    var_46 = -1
    assert var_46 == -1
    var_47 = csv_importer_.CsvImportResult(
        source_path=var_45,
        target_path=var_45,
        records_read=var_45,
        records_imported=var_46,
        records=var_45,
    )
    assert isinstance(var_47, csv_importer_.CsvImportResult)
    assert var_47.records_imported == -1
    var_48 = "data-property-type"
    assert var_48 == "data-property-type"
    var_49 = -474
    assert var_49 == -474
    var_50 = csv_importer_.CsvImportResult
    var_51 = csv_importer_.CsvImportResult(
        source_path=var_48,
        target_path=-1785.72,
        records_read=var_49,
        records_imported=None,
        records=var_50,
    )
    assert isinstance(var_51, csv_importer_.CsvImportResult)
    assert var_51.source_path == "data-property-type"
    assert var_51.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_51.records_read == -474
    assert var_51.records_imported is None
    var_51.__eq__(other=var_50)
    var_34.__eq__(other={"ldn,--now,\nAdded source '", '_"\x0cOi`', 0.5})


def test_37():
    var_0 = csv_importer_.format_imported_records_table(records=set())
    assert var_0 == "No property records found in CSV file."
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")


def test_38():
    var_0 = csv_importer_.format_imported_records_table(records=set())
    assert var_0 == "No property records found in CSV file."
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = "data-property-type"
    assert var_1 == "data-property-type"
    var_2 = -474
    assert var_2 == -474
    var_3 = csv_importer_.CsvImportResult
    var_4 = csv_importer_.CsvImportResult(
        source_path=var_1,
        target_path=-1785.72,
        records_read=var_2,
        records_imported=None,
        records=var_3,
    )
    assert isinstance(var_4, csv_importer_.CsvImportResult)
    assert var_4.source_path == "data-property-type"
    assert var_4.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_4.records_read == -474
    assert var_4.records_imported is None
    var_5 = -3895
    assert var_5 == -3895
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_3,
        records_read=var_5,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert isinstance(var_6.source_path, csv_importer_.CsvImportResult)
    assert var_6.records_read == -3895
    assert var_6.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_6.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_7 = "#Y1"
    assert var_7 == "#Y1"
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_7,
        records_read=var_3,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert var_8.source_path == "#Y1"
    assert var_8.target_path == "#Y1"
    assert var_8.records_imported == 850
    assert var_8.records is None
    var_9 = lambda *args, **kwargs: False
    var_10 = -1
    assert var_10 == -1
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_9,
        records_imported=var_10,
        records=var_9,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.records_imported == -1
    var_12 = var_11.__eq__(other=var_11)
    assert var_12 is True
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = -3895
    assert var_17 == -3895
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_15,
        records_read=var_17,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert isinstance(var_18.source_path, csv_importer_.CsvImportResult)
    assert var_18.records_read == -3895
    assert var_18.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_18.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_19 = lambda *args, **kwargs: False
    var_20 = -1
    assert var_20 == -1
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_19,
        records_read=var_19,
        records_imported=var_20,
        records=var_19,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.records_imported == -1
    var_22 = "<E--reliability"
    assert var_22 == "<E--reliability"
    var_23 = dict
    var_24 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_22,
        records_read="Gs$r",
        records_imported=var_23,
        records=[],
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_24.target_path == "<E--reliability"
    assert var_24.records_read == "Gs$r"
    assert var_24.records == []
    var_25 = "specs.Select an error-handling option (1-6): "
    assert var_25 == "specs.Select an error-handling option (1-6): "
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=var_10,
        records_read=var_14,
        records_imported=var_19,
        records=var_3,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == "specs.Select an error-handling option (1-6): "
    assert var_26.target_path == -1
    assert var_26.records_read == -474


def test_39():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = lambda *args, **kwargs: False
    var_8 = -1
    assert var_8 == -1
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_7,
        records_read=var_7,
        records_imported=var_8,
        records=var_7,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.records_imported == -1
    var_10 = var_9.__eq__(other=complex(1460.5485, 1802.0))
    var_11 = "-dCEw~"
    assert var_11 == "-dCEw~"
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_11,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_11,
    )
    assert var_12 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = -3895
    assert var_17 == -3895
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_15,
        records_read=var_17,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert isinstance(var_18.source_path, csv_importer_.CsvImportResult)
    assert var_18.records_read == -3895
    assert var_18.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_18.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_19 = "#Y1"
    assert var_19 == "#Y1"
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_19,
        records_read=var_15,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "#Y1"
    assert var_20.target_path == "#Y1"
    assert var_20.records_imported == 850
    assert var_20.records is None
    var_18.__eq__(other=None)
    var_22 = "data-property-type"
    assert var_22 == "data-property-type"
    var_23 = -474
    assert var_23 == -474
    var_24 = csv_importer_.CsvImportResult
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=-1785.72,
        records_read=var_23,
        records_imported=None,
        records=var_24,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.source_path == "data-property-type"
    assert var_25.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_25.records_read == -474
    assert var_25.records_imported is None
    var_26 = -3895
    assert var_26 == -3895
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=var_24,
        records_read=var_26,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert isinstance(var_27.source_path, csv_importer_.CsvImportResult)
    assert var_27.records_read == -3895
    assert var_27.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_27.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_28 = "#Y1"
    assert var_28 == "#Y1"
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_28,
        target_path=var_28,
        records_read=var_24,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.source_path == "#Y1"
    assert var_29.target_path == "#Y1"
    assert var_29.records_imported == 850
    assert var_29.records is None
    var_30 = csv_importer_.format_imported_records_table(records=set())
    assert var_30 == "No property records found in CSV file."
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_6,
        records_read=var_10,
        records_imported=var_4,
        records=None,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.source_path == -3895
    assert isinstance(var_31.target_path, csv_importer_.CsvImportResult)
    assert var_31.records_imported == -474
    assert var_31.records is None


def test_40():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_5.__eq__(other=None)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_3.__eq__(other=[])


def test_41():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "-dCEw~"
    assert var_6 == "-dCEw~"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_6,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_6,
    )
    assert var_7 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_8 = "<E--reliability"
    assert var_8 == "<E--reliability"
    var_9 = dict
    var_10 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_8,
        records_read="Gs$r",
        records_imported=var_9,
        records=[],
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_10.target_path == "<E--reliability"
    assert var_10.records_read == "Gs$r"
    assert var_10.records == []
    var_11 = lambda *args, **kwargs: False
    var_12 = -1
    assert var_12 == -1
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_11,
        records_imported=var_12,
        records=var_11,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.records_imported == -1
    var_14 = var_13.__eq__(other=var_13)
    assert var_14 is True
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_19 = lambda *args, **kwargs: False
    var_20 = -1
    assert var_20 == -1
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_19,
        records_read=var_19,
        records_imported=var_20,
        records=var_19,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.records_imported == -1
    var_21.__eq__(other=complex(1460.5485, 1802.0))
    var_23 = "data-property-type"
    assert var_23 == "data-property-type"
    var_24 = -474
    assert var_24 == -474
    var_25 = csv_importer_.CsvImportResult
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=-1785.72,
        records_read=var_24,
        records_imported=None,
        records=var_25,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == "data-property-type"
    assert var_26.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_26.records_read == -474
    assert var_26.records_imported is None
    var_26.__eq__(other=var_25)
    var_28 = csv_importer_.format_imported_records_table(records=[])
    assert var_28 == "No property records found in CSV file."


def test_42():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_5.__eq__(other=None)
    var_9 = lambda *args, **kwargs: False
    var_10 = -1
    assert var_10 == -1
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_9,
        records_imported=var_10,
        records=var_9,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.records_imported == -1
    var_12 = var_11.__eq__(other=var_11)
    assert var_12 is True
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = var_16.__eq__(other=var_15)
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_2,
        target_path=set(),
        records_read=var_17,
        records_imported=set(),
        records=set(),
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.target_path == set()
    assert var_18.records_imported == set()
    assert var_18.records == set()


def test_43():
    var_0 = lambda *args, **kwargs: "h'#u(J:l%:AXt`SS`r"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = csv_importer_.CsvImportResult(
        source_path={"aP84,-N#yANt"},
        target_path="W bedroom_count --type",
        records_read=var_0,
        records_imported=var_0,
        records=var_0,
    )
    assert isinstance(var_1, csv_importer_.CsvImportResult)
    assert var_1.source_path == {"aP84,-N#yANt"}
    assert var_1.target_path == "W bedroom_count --type"
    var_1.__eq__(other=var_0)


def test_44():
    var_0 = "-dCEw~"
    assert var_0 == "-dCEw~"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_0,
    )
    assert var_1 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_2 = "data-property-type"
    assert var_2 == "data-property-type"
    var_3 = -474
    assert var_3 == -474
    var_4 = csv_importer_.CsvImportResult
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_2,
        target_path=-1785.72,
        records_read=var_3,
        records_imported=None,
        records=var_4,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.source_path == "data-property-type"
    assert var_5.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_5.records_read == -474
    assert var_5.records_imported is None
    var_6 = -3895
    assert var_6 == -3895
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=var_4,
        records_read=var_6,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert isinstance(var_7.source_path, csv_importer_.CsvImportResult)
    assert var_7.records_read == -3895
    assert var_7.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_7.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = csv_importer_.format_imported_records_table(records=set())
    assert var_12 == "No property records found in CSV file."
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    var_16 = var_15.__eq__(other=var_15)
    assert var_16 is True
    var_17 = "data-property-type"
    assert var_17 == "data-property-type"
    var_18 = -474
    assert var_18 == -474
    var_19 = csv_importer_.CsvImportResult
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=-1785.72,
        records_read=var_18,
        records_imported=None,
        records=var_19,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "data-property-type"
    assert var_20.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_20.records_read == -474
    assert var_20.records_imported is None
    var_21 = -3895
    assert var_21 == -3895
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_19,
        records_read=var_21,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert isinstance(var_22.source_path, csv_importer_.CsvImportResult)
    assert var_22.records_read == -3895
    assert var_22.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_22.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_23 = "#Y1"
    assert var_23 == "#Y1"
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_23,
        records_read=var_19,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "#Y1"
    assert var_24.target_path == "#Y1"
    assert var_24.records_imported == 850
    assert var_24.records is None
    var_22.__eq__(other=None)
    var_26 = "data-property-type"
    assert var_26 == "data-property-type"
    var_27 = -474
    assert var_27 == -474
    var_28 = csv_importer_.CsvImportResult
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=-1785.72,
        records_read=var_27,
        records_imported=None,
        records=var_28,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.source_path == "data-property-type"
    assert var_29.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_29.records_read == -474
    assert var_29.records_imported is None
    var_29.__eq__(other=var_28)
    var_31 = "data-property-type"
    assert var_31 == "data-property-type"
    var_32 = -474
    assert var_32 == -474
    var_33 = csv_importer_.CsvImportResult
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=-1785.72,
        records_read=var_32,
        records_imported=None,
        records=var_33,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert var_34.source_path == "data-property-type"
    assert var_34.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_34.records_read == -474
    assert var_34.records_imported is None
    var_35 = -3895
    assert var_35 == -3895
    var_36 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=var_33,
        records_read=var_35,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert isinstance(var_36.source_path, csv_importer_.CsvImportResult)
    assert var_36.records_read == -3895
    assert var_36.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_36.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_37 = "#Y1"
    assert var_37 == "#Y1"
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_37,
        target_path=var_37,
        records_read=var_33,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert var_38.source_path == "#Y1"
    assert var_38.target_path == "#Y1"
    assert var_38.records_imported == 850
    assert var_38.records is None
    var_39 = lambda *args, **kwargs: False
    var_40 = -1
    assert var_40 == -1
    var_41 = csv_importer_.CsvImportResult(
        source_path=var_39,
        target_path=var_39,
        records_read=var_39,
        records_imported=var_40,
        records=var_39,
    )
    assert isinstance(var_41, csv_importer_.CsvImportResult)
    assert var_41.records_imported == -1
    var_42 = "data-property-type"
    assert var_42 == "data-property-type"
    var_43 = -474
    assert var_43 == -474
    var_44 = csv_importer_.CsvImportResult
    var_45 = csv_importer_.CsvImportResult(
        source_path=var_42,
        target_path=-1785.72,
        records_read=var_43,
        records_imported=None,
        records=var_44,
    )
    assert isinstance(var_45, csv_importer_.CsvImportResult)
    assert var_45.source_path == "data-property-type"
    assert var_45.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_45.records_read == -474
    assert var_45.records_imported is None
    var_46 = lambda *args, **kwargs: False
    var_47 = -1
    assert var_47 == -1
    var_48 = csv_importer_.CsvImportResult(
        source_path=var_46,
        target_path=var_46,
        records_read=var_46,
        records_imported=var_47,
        records=var_46,
    )
    assert isinstance(var_48, csv_importer_.CsvImportResult)
    assert var_48.records_imported == -1
    var_48.__eq__(other=complex(1460.5485, 1802.0))
    var_38.__eq__(other=var_42)


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = csv_importer_.format_imported_records_table
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    csv_importer_.format_imported_records_table(records=var_0)


def test_46():
    var_0 = 31
    assert var_0 == 31
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_0)


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = False
    assert var_0 is False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    csv_importer_.import_csv_file(file_path=-3826, persist=var_0)


def test_48():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=True)


@pytest.mark.xfail(strict=True)
def test_49():
    csv_importer_.check_required_columns(fieldnames={-690})


def test_50():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=set())


def test_51():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=complex(2145.6, 1036.4987))


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = -3895
    assert var_8 == -3895
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_6,
        records_read=var_8,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert isinstance(var_9.source_path, csv_importer_.CsvImportResult)
    assert var_9.records_read == -3895
    assert var_9.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_9.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    csv_importer_.import_csv_file(file_path=var_6)


def test_53():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames=False)


def test_54():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=True)


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = -3895
    assert var_8 == -3895
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_6,
        records_read=var_8,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert isinstance(var_9.source_path, csv_importer_.CsvImportResult)
    assert var_9.records_read == -3895
    assert var_9.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_9.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    csv_importer_.check_required_columns(fieldnames=var_2)


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = lambda *args, **kwargs: ", new="
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    csv_importer_.check_required_columns(fieldnames=var_0, required_columns=var_0)


def test_57():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=())


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    csv_importer_.check_required_columns(
        fieldnames=var_7,
        required_columns=b"b\xc1\xb3r\x08\xdd\xd2[\x85\xc8\xbdh\xb6\x9c}",
    )


def test_59():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames="4 C+\\t")


def test_60():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_2, optional_columns=var_0)


def test_61():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames=set())


def test_62():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=False, required_columns=var_0)


def test_63():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_3)


def test_64():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=-141.91, required_columns=[])


def test_65():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = -3895
    assert var_8 == -3895
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_6,
        records_read=var_8,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert isinstance(var_9.source_path, csv_importer_.CsvImportResult)
    assert var_9.records_read == -3895
    assert var_9.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_9.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path=var_8, optional_columns=[False, False]
        )


@pytest.mark.xfail(strict=True)
def test_66():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    csv_importer_.check_required_columns(fieldnames=var_3, required_columns=var_0)


@pytest.mark.xfail(strict=True)
def test_67():
    csv_importer_.format_imported_records_table(records=1758)


def test_68():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_3)


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = -3895
    assert var_8 == -3895
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_6,
        records_read=var_8,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert isinstance(var_9.source_path, csv_importer_.CsvImportResult)
    assert var_9.records_read == -3895
    assert var_9.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_9.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    csv_importer_.import_csv_file(file_path=var_7)


@pytest.mark.xfail(strict=True)
def test_70():
    var_0 = csv_importer_.read_properties_from_csv
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    csv_importer_.check_required_columns(fieldnames=var_0)


@pytest.mark.xfail(strict=True)
def test_71():
    csv_importer_.check_required_columns(
        fieldnames=(") already reached for '", 2, -1233.83)
    )


def test_72():
    var_0 = "EKzGuP3O0eci.Z7"
    assert var_0 == "EKzGuP3O0eci.Z7"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=set())


def test_73():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames=())


def test_74():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=50)


@pytest.mark.xfail(strict=True)
def test_75():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    csv_importer_.check_required_columns(fieldnames=var_0, required_columns=set())


def test_76():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=0, required_columns=2439.14)


def test_77():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_3, required_columns=var_0)


def test_78():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=("vlbNkHv", "xxdE'De CA"))


@pytest.mark.xfail(strict=True)
def test_79():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = lambda *args, **kwargs: False
    var_12 = -1
    assert var_12 == -1
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_11,
        records_imported=var_12,
        records=var_11,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.records_imported == -1
    var_13.__eq__(other=complex(1460.5485, 1802.0))
    csv_importer_.check_required_columns(fieldnames=var_1)


@pytest.mark.xfail(strict=True)
def test_80():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_12.__eq__(other=complex(1460.5485, 1802.0))
    csv_importer_.import_csv_file(file_path=var_10)


@pytest.mark.xfail(strict=True)
def test_81():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_12.__eq__(other=complex(1460.5485, 1802.0))
    csv_importer_.import_csv_file(
        file_path=var_2, target_csv_path=1764.49, persist=complex(3530.5, 1312.422)
    )


@pytest.mark.xfail(strict=True)
def test_82():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    csv_importer_.check_required_columns(fieldnames=var_1)


@pytest.mark.xfail(strict=True)
def test_83():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = lambda *args, **kwargs: False
    var_12 = -1
    assert var_12 == -1
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_11,
        records_imported=var_12,
        records=var_11,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.records_imported == -1
    var_13.__eq__(other=complex(1460.5485, 1802.0))
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_19 = -3895
    assert var_19 == -3895
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=var_17,
        records_read=var_19,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert isinstance(var_20.source_path, csv_importer_.CsvImportResult)
    assert var_20.records_read == -3895
    assert var_20.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_20.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_21 = "#Y1"
    assert var_21 == "#Y1"
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=var_21,
        records_read=var_17,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.source_path == "#Y1"
    assert var_22.target_path == "#Y1"
    assert var_22.records_imported == 850
    assert var_22.records is None
    var_23 = "data-property-type"
    assert var_23 == "data-property-type"
    var_24 = -474
    assert var_24 == -474
    var_25 = csv_importer_.CsvImportResult
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=-1785.72,
        records_read=var_24,
        records_imported=None,
        records=var_25,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == "data-property-type"
    assert var_26.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_26.records_read == -474
    assert var_26.records_imported is None
    var_27 = -3895
    assert var_27 == -3895
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=var_25,
        records_read=var_27,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert isinstance(var_28.source_path, csv_importer_.CsvImportResult)
    assert var_28.records_read == -3895
    assert var_28.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_28.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    csv_importer_.check_required_columns(fieldnames=var_17)


@pytest.mark.xfail(strict=True)
def test_84():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = lambda *args, **kwargs: False
    var_18 = -1
    assert var_18 == -1
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_17,
        records_imported=var_18,
        records=var_17,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.records_imported == -1
    var_19.__eq__(other=complex(1460.5485, 1802.0))
    var_21 = "data-property-type"
    assert var_21 == "data-property-type"
    var_22 = -474
    assert var_22 == -474
    var_23 = csv_importer_.CsvImportResult
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=-1785.72,
        records_read=var_22,
        records_imported=None,
        records=var_23,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "data-property-type"
    assert var_24.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_24.records_read == -474
    assert var_24.records_imported is None
    var_25 = -3895
    assert var_25 == -3895
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_23,
        records_read=var_25,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert isinstance(var_26.source_path, csv_importer_.CsvImportResult)
    assert var_26.records_read == -3895
    assert var_26.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_26.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_27 = "#Y1"
    assert var_27 == "#Y1"
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_27,
        records_read=var_23,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.source_path == "#Y1"
    assert var_28.target_path == "#Y1"
    assert var_28.records_imported == 850
    assert var_28.records is None
    csv_importer_.format_imported_records_table(records=var_24)


def test_85():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = -3895
    assert var_11 == -3895
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_9,
        records_read=var_11,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert isinstance(var_12.source_path, csv_importer_.CsvImportResult)
    assert var_12.records_read == -3895
    assert var_12.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_12.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_13 = "#Y1"
    assert var_13 == "#Y1"
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_9,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "#Y1"
    assert var_14.target_path == "#Y1"
    assert var_14.records_imported == 850
    assert var_14.records is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_14)


@pytest.mark.xfail(strict=True)
def test_86():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = -3895
    assert var_12 == -3895
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_10,
        records_read=var_12,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert isinstance(var_13.source_path, csv_importer_.CsvImportResult)
    assert var_13.records_read == -3895
    assert var_13.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_13.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    csv_importer_.format_imported_records_table(records=var_11)


@pytest.mark.xfail(strict=True)
def test_87():
    csv_importer_.check_required_columns(fieldnames=b"\x9bX}d")


def test_88():
    var_0 = "\n>gMzEK\t|$01J;M"
    assert var_0 == "\n>gMzEK\t|$01J;M"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -3603
    assert var_1 == -3603
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path="^1p4",
            required_columns=[],
            optional_columns=[
                -494,
                "Each stored failure record must be a JSON object.nAnother collection schedule named '",
            ],
        )


@pytest.mark.xfail(strict=True)
def test_89():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = lambda *args, **kwargs: False
    var_9 = -1
    assert var_9 == -1
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_8,
        records_imported=var_9,
        records=var_8,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.records_imported == -1
    var_10.__eq__(other=complex(1460.5485, 1802.0))
    var_12 = "data-property-type"
    assert var_12 == "data-property-type"
    var_13 = -474
    assert var_13 == -474
    var_14 = csv_importer_.CsvImportResult
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=-1785.72,
        records_read=var_13,
        records_imported=None,
        records=var_14,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "data-property-type"
    assert var_15.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_15.records_read == -474
    assert var_15.records_imported is None
    var_16 = -3895
    assert var_16 == -3895
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_14,
        records_read=var_16,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert isinstance(var_17.source_path, csv_importer_.CsvImportResult)
    assert var_17.records_read == -3895
    assert var_17.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_17.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_18 = "#Y1"
    assert var_18 == "#Y1"
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=var_18,
        records_read=var_14,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "#Y1"
    assert var_19.target_path == "#Y1"
    assert var_19.records_imported == 850
    assert var_19.records is None
    var_20 = "data-property-type"
    assert var_20 == "data-property-type"
    var_21 = -474
    assert var_21 == -474
    var_22 = csv_importer_.CsvImportResult
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=-1785.72,
        records_read=var_21,
        records_imported=None,
        records=var_22,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "data-property-type"
    assert var_23.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_23.records_read == -474
    assert var_23.records_imported is None
    var_24 = -3895
    assert var_24 == -3895
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_22,
        records_read=var_24,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert isinstance(var_25.source_path, csv_importer_.CsvImportResult)
    assert var_25.records_read == -3895
    assert var_25.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_25.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    csv_importer_.check_required_columns(fieldnames=var_22, required_columns=var_12)


@pytest.mark.xfail(strict=True)
def test_90():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = -3895
    assert var_10 == -3895
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_8,
        records_read=var_10,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert isinstance(var_11.source_path, csv_importer_.CsvImportResult)
    assert var_11.records_read == -3895
    assert var_11.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_11.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_12 = "#Y1"
    assert var_12 == "#Y1"
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_8,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == "#Y1"
    assert var_13.target_path == "#Y1"
    assert var_13.records_imported == 850
    assert var_13.records is None
    var_14 = "data-property-type"
    assert var_14 == "data-property-type"
    var_15 = -474
    assert var_15 == -474
    var_16 = csv_importer_.CsvImportResult
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=-1785.72,
        records_read=var_15,
        records_imported=None,
        records=var_16,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "data-property-type"
    assert var_17.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_17.records_read == -474
    assert var_17.records_imported is None
    var_18 = lambda *args, **kwargs: False
    var_19 = -1
    assert var_19 == -1
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=var_18,
        records_read=var_18,
        records_imported=var_19,
        records=var_18,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.records_imported == -1
    var_21 = var_20.__eq__(other=complex(1460.5485, 1802.0))
    var_22 = lambda *args, **kwargs: False
    var_23 = -1
    assert var_23 == -1
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=var_22,
        records_read=var_22,
        records_imported=var_23,
        records=var_22,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.records_imported == -1
    var_25 = "data-property-type"
    assert var_25 == "data-property-type"
    var_26 = -474
    assert var_26 == -474
    var_27 = csv_importer_.CsvImportResult
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=-1785.72,
        records_read=var_26,
        records_imported=None,
        records=var_27,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.source_path == "data-property-type"
    assert var_28.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_28.records_read == -474
    assert var_28.records_imported is None
    csv_importer_.check_required_columns(fieldnames=var_21)


def test_91():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = "data-property-type"
    assert var_12 == "data-property-type"
    var_13 = -474
    assert var_13 == -474
    var_14 = csv_importer_.CsvImportResult
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=-1785.72,
        records_read=var_13,
        records_imported=None,
        records=var_14,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "data-property-type"
    assert var_15.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_15.records_read == -474
    assert var_15.records_imported is None
    var_16 = lambda *args, **kwargs: False
    var_17 = -1
    assert var_17 == -1
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_16,
        records_read=var_16,
        records_imported=var_17,
        records=var_16,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.records_imported == -1
    var_18.__eq__(other=complex(1460.5485, 1802.0))
    var_20 = csv_importer_.CsvImportResult
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_20, required_columns=var_5)


@pytest.mark.xfail(strict=True)
def test_92():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = lambda *args, **kwargs: False
    var_9 = -1
    assert var_9 == -1
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_8,
        records_imported=var_9,
        records=var_8,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.records_imported == -1
    var_11 = "data-property-type"
    assert var_11 == "data-property-type"
    var_12 = -474
    assert var_12 == -474
    var_13 = csv_importer_.CsvImportResult
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=-1785.72,
        records_read=var_12,
        records_imported=None,
        records=var_13,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "data-property-type"
    assert var_14.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_14.records_read == -474
    assert var_14.records_imported is None
    var_15 = -3895
    assert var_15 == -3895
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_13,
        records_read=var_15,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert isinstance(var_16.source_path, csv_importer_.CsvImportResult)
    assert var_16.records_read == -3895
    assert var_16.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_16.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    csv_importer_.import_csv_file(
        file_path=True,
        target_csv_path=complex(-35.059, -1082.71),
        optional_columns=var_2,
    )


def test_93():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = -3895
    assert var_11 == -3895
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_9,
        records_read=var_11,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert isinstance(var_12.source_path, csv_importer_.CsvImportResult)
    assert var_12.records_read == -3895
    assert var_12.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_12.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path=None, required_columns=var_7, optional_columns=var_4
        )


@pytest.mark.xfail(strict=True)
def test_94():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_7 = var_6.__eq__(other=complex(1460.5485, 1802.0))
    csv_importer_.check_required_columns(fieldnames=var_7)


def test_95():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = ")CV-\x0b0niWW;%"
    assert var_6 == ")CV-\x0b0niWW;%"
    var_7 = -665
    assert var_7 == -665
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=False, required_columns=var_6)


def test_96():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames=var_0)


def test_97():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=False, required_columns=var_0)


@pytest.mark.xfail(strict=True)
def test_98():
    csv_importer_.format_imported_records_table(records=True)


def test_99():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames=var_0)


@pytest.mark.xfail(strict=True)
def test_100():
    csv_importer_.format_imported_records_table(records=complex(589.2, -1290.025418))


def test_101():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = -3895
    assert var_7 == -3895
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_5,
        records_read=var_7,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert isinstance(var_8.source_path, csv_importer_.CsvImportResult)
    assert var_8.records_read == -3895
    assert var_8.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_8.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_12.__eq__(other=var_11)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_10)


def test_102():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = -3895
    assert var_8 == -3895
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_6,
        records_read=var_8,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert isinstance(var_9.source_path, csv_importer_.CsvImportResult)
    assert var_9.records_read == -3895
    assert var_9.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_9.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_16.__eq__(other=var_15)
    var_18 = "data-property-type"
    assert var_18 == "data-property-type"
    var_19 = -474
    assert var_19 == -474
    var_20 = csv_importer_.CsvImportResult
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=-1785.72,
        records_read=var_19,
        records_imported=None,
        records=var_20,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.source_path == "data-property-type"
    assert var_21.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_21.records_read == -474
    assert var_21.records_imported is None
    var_22 = -3895
    assert var_22 == -3895
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=var_20,
        records_read=var_22,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert isinstance(var_23.source_path, csv_importer_.CsvImportResult)
    assert var_23.records_read == -3895
    assert var_23.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_23.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_24 = "#Y1"
    assert var_24 == "#Y1"
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_24,
        records_read=var_20,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.source_path == "#Y1"
    assert var_25.target_path == "#Y1"
    assert var_25.records_imported == 850
    assert var_25.records is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(
            file_path="shared roomsNo property records found in CSV file.sinternal_area"
        )


def test_103():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "Disable duplicate property filtering during collection."
    assert var_8 == "Disable duplicate property filtering during collection."
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_0)


def test_104():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = -3895
    assert var_12 == -3895
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_10,
        records_read=var_12,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert isinstance(var_13.source_path, csv_importer_.CsvImportResult)
    assert var_13.records_read == -3895
    assert var_13.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_13.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_14 = "#Y1"
    assert var_14 == "#Y1"
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_14,
        records_read=var_10,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "#Y1"
    assert var_15.target_path == "#Y1"
    assert var_15.records_imported == 850
    assert var_15.records is None
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = "data-property-type"
    assert var_20 == "data-property-type"
    var_21 = -474
    assert var_21 == -474
    var_22 = csv_importer_.CsvImportResult
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=-1785.72,
        records_read=var_21,
        records_imported=None,
        records=var_22,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "data-property-type"
    assert var_23.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_23.records_read == -474
    assert var_23.records_imported is None
    var_24 = lambda *args, **kwargs: False
    var_25 = -1
    assert var_25 == -1
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_24,
        records_read=var_24,
        records_imported=var_25,
        records=var_24,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.records_imported == -1
    var_26.__eq__(other=complex(1460.5485, 1802.0))
    var_23.__eq__(other=var_24)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=-2641.02)


def test_105():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_3.__eq__(other=var_2)
    var_5 = "data-property-type"
    assert var_5 == "data-property-type"
    var_6 = -474
    assert var_6 == -474
    var_7 = csv_importer_.CsvImportResult
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=-1785.72,
        records_read=var_6,
        records_imported=None,
        records=var_7,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert var_8.source_path == "data-property-type"
    assert var_8.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_8.records_read == -474
    assert var_8.records_imported is None
    var_9 = -3895
    assert var_9 == -3895
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_7,
        records_read=var_9,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert isinstance(var_10.source_path, csv_importer_.CsvImportResult)
    assert var_10.records_read == -3895
    assert var_10.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_10.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_11 = "data-property-type"
    assert var_11 == "data-property-type"
    var_12 = -474
    assert var_12 == -474
    var_13 = csv_importer_.CsvImportResult
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=-1785.72,
        records_read=var_12,
        records_imported=None,
        records=var_13,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "data-property-type"
    assert var_14.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_14.records_read == -474
    assert var_14.records_imported is None
    var_15 = lambda *args, **kwargs: False
    var_16 = -1
    assert var_16 == -1
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_15,
        records_read=var_15,
        records_imported=var_16,
        records=var_15,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.records_imported == -1
    var_17.__eq__(other=complex(1460.5485, 1802.0))
    var_19 = "data-property-type"
    assert var_19 == "data-property-type"
    var_20 = -474
    assert var_20 == -474
    var_21 = csv_importer_.CsvImportResult
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=-1785.72,
        records_read=var_20,
        records_imported=None,
        records=var_21,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.source_path == "data-property-type"
    assert var_22.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_22.records_read == -474
    assert var_22.records_imported is None
    var_23 = "data-property-type"
    assert var_23 == "data-property-type"
    var_24 = -474
    assert var_24 == -474
    var_25 = csv_importer_.CsvImportResult
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=-1785.72,
        records_read=var_24,
        records_imported=None,
        records=var_25,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == "data-property-type"
    assert var_26.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_26.records_read == -474
    assert var_26.records_imported is None
    var_27 = lambda *args, **kwargs: False
    var_28 = -1
    assert var_28 == -1
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_27,
        records_read=var_27,
        records_imported=var_28,
        records=var_27,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.records_imported == -1
    var_29.__eq__(other=complex(1460.5485, 1802.0))
    var_26.__eq__(other=var_27)
    var_32 = "data-property-type"
    assert var_32 == "data-property-type"
    var_33 = -474
    assert var_33 == -474
    var_34 = csv_importer_.CsvImportResult
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=-1785.72,
        records_read=var_33,
        records_imported=None,
        records=var_34,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert var_35.source_path == "data-property-type"
    assert var_35.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_35.records_read == -474
    assert var_35.records_imported is None
    var_36 = -3895
    assert var_36 == -3895
    var_37 = csv_importer_.CsvImportResult(
        source_path=var_35,
        target_path=var_34,
        records_read=var_36,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_37, csv_importer_.CsvImportResult)
    assert isinstance(var_37.source_path, csv_importer_.CsvImportResult)
    assert var_37.records_read == -3895
    assert var_37.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_37.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_38 = "#Y1"
    assert var_38 == "#Y1"
    var_39 = csv_importer_.CsvImportResult(
        source_path=var_38,
        target_path=var_38,
        records_read=var_34,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_39, csv_importer_.CsvImportResult)
    assert var_39.source_path == "#Y1"
    assert var_39.target_path == "#Y1"
    assert var_39.records_imported == 850
    assert var_39.records is None
    var_40 = lambda *args, **kwargs: False
    var_41 = -1
    assert var_41 == -1
    var_42 = csv_importer_.CsvImportResult(
        source_path=var_40,
        target_path=var_40,
        records_read=var_40,
        records_imported=var_41,
        records=var_40,
    )
    assert isinstance(var_42, csv_importer_.CsvImportResult)
    assert var_42.records_imported == -1
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path=complex(1872.873363, 1991.96), optional_columns=1.0
        )


def test_106():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = -3895
    assert var_7 == -3895
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_5,
        records_read=var_7,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert isinstance(var_8.source_path, csv_importer_.CsvImportResult)
    assert var_8.records_read == -3895
    assert var_8.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_8.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_9 = "#Y1"
    assert var_9 == "#Y1"
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_5,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "#Y1"
    assert var_10.target_path == "#Y1"
    assert var_10.records_imported == 850
    assert var_10.records is None
    var_11 = "data-property-type"
    assert var_11 == "data-property-type"
    var_12 = -474
    assert var_12 == -474
    var_13 = csv_importer_.CsvImportResult
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=-1785.72,
        records_read=var_12,
        records_imported=None,
        records=var_13,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "data-property-type"
    assert var_14.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_14.records_read == -474
    assert var_14.records_imported is None
    var_14.__eq__(other=var_13)
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = "data-property-type"
    assert var_20 == "data-property-type"
    var_21 = -474
    assert var_21 == -474
    var_22 = csv_importer_.CsvImportResult
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=-1785.72,
        records_read=var_21,
        records_imported=None,
        records=var_22,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "data-property-type"
    assert var_23.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_23.records_read == -474
    assert var_23.records_imported is None
    var_24 = lambda *args, **kwargs: False
    var_25 = -1
    assert var_25 == -1
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_24,
        records_read=var_24,
        records_imported=var_25,
        records=var_24,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.records_imported == -1
    var_26.__eq__(other=complex(1460.5485, 1802.0))
    var_23.__eq__(other=var_24)
    var_29 = "data-property-type"
    assert var_29 == "data-property-type"
    var_30 = -474
    assert var_30 == -474
    var_31 = csv_importer_.CsvImportResult
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=-1785.72,
        records_read=var_30,
        records_imported=None,
        records=var_31,
    )
    assert isinstance(var_32, csv_importer_.CsvImportResult)
    assert var_32.source_path == "data-property-type"
    assert var_32.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_32.records_read == -474
    assert var_32.records_imported is None
    var_33 = -3895
    assert var_33 == -3895
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=var_31,
        records_read=var_33,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert isinstance(var_34.source_path, csv_importer_.CsvImportResult)
    assert var_34.records_read == -3895
    assert var_34.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_34.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_35 = "data-property-type"
    assert var_35 == "data-property-type"
    var_36 = -474
    assert var_36 == -474
    var_37 = csv_importer_.CsvImportResult
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_35,
        target_path=-1785.72,
        records_read=var_36,
        records_imported=None,
        records=var_37,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert var_38.source_path == "data-property-type"
    assert var_38.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_38.records_read == -474
    assert var_38.records_imported is None
    var_39 = lambda *args, **kwargs: False
    var_40 = -1
    assert var_40 == -1
    var_41 = csv_importer_.CsvImportResult(
        source_path=var_39,
        target_path=var_39,
        records_read=var_39,
        records_imported=var_40,
        records=var_39,
    )
    assert isinstance(var_41, csv_importer_.CsvImportResult)
    assert var_41.records_imported == -1
    var_41.__eq__(other=complex(1460.5485, 1802.0))
    var_43 = "<E--reliability"
    assert var_43 == "<E--reliability"
    var_44 = dict
    var_45 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_43,
        records_read="Gs$r",
        records_imported=var_44,
        records=[],
    )
    assert isinstance(var_45, csv_importer_.CsvImportResult)
    assert var_45.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_45.target_path == "<E--reliability"
    assert var_45.records_read == "Gs$r"
    assert var_45.records == []
    var_38.__eq__(other=(-3975.78, False, True))


def test_107():
    var_0 = "sE]:o(u4&WvF"
    assert var_0 == "sE]:o(u4&WvF"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = 413
    assert var_1 == 413
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=False)


def test_108():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_3.__eq__(other=var_2)
    var_5 = "data-property-type"
    assert var_5 == "data-property-type"
    var_6 = -474
    assert var_6 == -474
    var_7 = csv_importer_.CsvImportResult
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=-1785.72,
        records_read=var_6,
        records_imported=None,
        records=var_7,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert var_8.source_path == "data-property-type"
    assert var_8.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_8.records_read == -474
    assert var_8.records_imported is None
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    var_15.__eq__(other=complex(1460.5485, 1802.0))
    var_17 = "data-property-type"
    assert var_17 == "data-property-type"
    var_18 = -474
    assert var_18 == -474
    var_19 = csv_importer_.CsvImportResult
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=-1785.72,
        records_read=var_18,
        records_imported=None,
        records=var_19,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "data-property-type"
    assert var_20.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_20.records_read == -474
    assert var_20.records_imported is None
    var_21 = lambda *args, **kwargs: False
    var_22 = -1
    assert var_22 == -1
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=var_21,
        records_read=var_21,
        records_imported=var_22,
        records=var_21,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.records_imported == -1
    var_23.__eq__(other=complex(1460.5485, 1802.0))
    var_20.__eq__(other=var_21)
    var_26 = "<E--reliability"
    assert var_26 == "<E--reliability"
    var_27 = dict
    var_28 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_26,
        records_read="Gs$r",
        records_imported=var_27,
        records=[],
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_28.target_path == "<E--reliability"
    assert var_28.records_read == "Gs$r"
    assert var_28.records == []
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=-2011)


def test_109():
    var_0 = "'. Valid options:  Total Failures     : "
    assert var_0 == "'. Valid options:  Total Failures     : "
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = float
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_1)


@pytest.mark.xfail(strict=True)
def test_110():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = lambda *args, **kwargs: False
    var_12 = -1
    assert var_12 == -1
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_11,
        records_imported=var_12,
        records=var_11,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.records_imported == -1
    var_13.__eq__(other=complex(1460.5485, 1802.0))
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_18.__eq__(other=var_17)
    var_20 = "data-property-type"
    assert var_20 == "data-property-type"
    var_21 = -474
    assert var_21 == -474
    var_22 = csv_importer_.CsvImportResult
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=-1785.72,
        records_read=var_21,
        records_imported=None,
        records=var_22,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "data-property-type"
    assert var_23.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_23.records_read == -474
    assert var_23.records_imported is None
    var_24 = -3895
    assert var_24 == -3895
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_22,
        records_read=var_24,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert isinstance(var_25.source_path, csv_importer_.CsvImportResult)
    assert var_25.records_read == -3895
    assert var_25.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_25.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_26 = lambda *args, **kwargs: False
    var_27 = -1
    assert var_27 == -1
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=var_26,
        records_read=var_26,
        records_imported=var_27,
        records=var_26,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.records_imported == -1
    csv_importer_.import_csv_file(file_path=-315.31)


def test_111():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=">I'[iWb\r~x8f")


def test_112():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = -3895
    assert var_7 == -3895
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_5,
        records_read=var_7,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert isinstance(var_8.source_path, csv_importer_.CsvImportResult)
    assert var_8.records_read == -3895
    assert var_8.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_8.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_9 = lambda *args, **kwargs: False
    var_10 = -1
    assert var_10 == -1
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_9,
        records_imported=var_10,
        records=var_9,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.records_imported == -1
    var_12 = "data-property-type"
    assert var_12 == "data-property-type"
    var_13 = -474
    assert var_13 == -474
    var_14 = csv_importer_.CsvImportResult
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=-1785.72,
        records_read=var_13,
        records_imported=None,
        records=var_14,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "data-property-type"
    assert var_15.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_15.records_read == -474
    assert var_15.records_imported is None
    var_16 = -3895
    assert var_16 == -3895
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_14,
        records_read=var_16,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert isinstance(var_17.source_path, csv_importer_.CsvImportResult)
    assert var_17.records_read == -3895
    assert var_17.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_17.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_18 = "#Y1"
    assert var_18 == "#Y1"
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=var_18,
        records_read=var_14,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "#Y1"
    assert var_19.target_path == "#Y1"
    assert var_19.records_imported == 850
    assert var_19.records is None
    var_20 = "data-property-type"
    assert var_20 == "data-property-type"
    var_21 = -474
    assert var_21 == -474
    var_22 = csv_importer_.CsvImportResult
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=-1785.72,
        records_read=var_21,
        records_imported=None,
        records=var_22,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "data-property-type"
    assert var_23.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_23.records_read == -474
    assert var_23.records_imported is None
    var_24 = lambda *args, **kwargs: False
    var_25 = -1
    assert var_25 == -1
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_24,
        records_read=var_24,
        records_imported=var_25,
        records=var_24,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.records_imported == -1
    var_26.__eq__(other=complex(1460.5485, 1802.0))
    var_23.__eq__(other=var_24)
    var_29 = "data-property-type"
    assert var_29 == "data-property-type"
    var_30 = -474
    assert var_30 == -474
    var_31 = csv_importer_.CsvImportResult
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=-1785.72,
        records_read=var_30,
        records_imported=None,
        records=var_31,
    )
    assert isinstance(var_32, csv_importer_.CsvImportResult)
    assert var_32.source_path == "data-property-type"
    assert var_32.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_32.records_read == -474
    assert var_32.records_imported is None
    var_32.__eq__(other=var_31)
    var_19.__eq__(other=2555.61)


def test_113():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=1799.25)


def test_114():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_12.__eq__(other=complex(1460.5485, 1802.0))
    var_14 = "data-property-type"
    assert var_14 == "data-property-type"
    var_15 = -474
    assert var_15 == -474
    var_16 = csv_importer_.CsvImportResult
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=-1785.72,
        records_read=var_15,
        records_imported=None,
        records=var_16,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "data-property-type"
    assert var_17.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_17.records_read == -474
    assert var_17.records_imported is None
    var_18 = -3895
    assert var_18 == -3895
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_16,
        records_read=var_18,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert isinstance(var_19.source_path, csv_importer_.CsvImportResult)
    assert var_19.records_read == -3895
    assert var_19.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_19.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_20 = "#Y1"
    assert var_20 == "#Y1"
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_20,
        records_read=var_16,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.source_path == "#Y1"
    assert var_21.target_path == "#Y1"
    assert var_21.records_imported == 850
    assert var_21.records is None
    var_22 = "floorsize"
    assert var_22 == "floorsize"
    var_23 = 1868
    assert var_23 == 1868
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path=var_16, optional_columns={False}
        )


@pytest.mark.xfail(strict=True)
def test_115():
    csv_importer_.check_required_columns(fieldnames=-2655.68)


@pytest.mark.xfail(strict=True)
def test_116():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = -3895
    assert var_7 == -3895
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_5,
        records_read=var_7,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert isinstance(var_8.source_path, csv_importer_.CsvImportResult)
    assert var_8.records_read == -3895
    assert var_8.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_8.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_12.__eq__(other=var_11)
    var_14 = lambda *args, **kwargs: False
    var_15 = -1
    assert var_15 == -1
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_14,
        records_read=var_14,
        records_imported=var_15,
        records=var_14,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.records_imported == -1
    var_17 = "data-property-type"
    assert var_17 == "data-property-type"
    var_18 = -474
    assert var_18 == -474
    var_19 = csv_importer_.CsvImportResult
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=-1785.72,
        records_read=var_18,
        records_imported=None,
        records=var_19,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "data-property-type"
    assert var_20.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_20.records_read == -474
    assert var_20.records_imported is None
    var_21 = lambda *args, **kwargs: False
    var_22 = -1
    assert var_22 == -1
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=var_21,
        records_read=var_21,
        records_imported=var_22,
        records=var_21,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.records_imported == -1
    var_23.__eq__(other=complex(1460.5485, 1802.0))
    var_20.__eq__(other=var_21)
    var_26 = "data-property-type"
    assert var_26 == "data-property-type"
    var_27 = -474
    assert var_27 == -474
    var_28 = csv_importer_.CsvImportResult
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=-1785.72,
        records_read=var_27,
        records_imported=None,
        records=var_28,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.source_path == "data-property-type"
    assert var_29.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_29.records_read == -474
    assert var_29.records_imported is None
    var_30 = "data-property-type"
    assert var_30 == "data-property-type"
    var_31 = -474
    assert var_31 == -474
    var_32 = csv_importer_.CsvImportResult
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=-1785.72,
        records_read=var_31,
        records_imported=None,
        records=var_32,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.source_path == "data-property-type"
    assert var_33.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_33.records_read == -474
    assert var_33.records_imported is None
    var_34 = -3895
    assert var_34 == -3895
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_33,
        target_path=var_32,
        records_read=var_34,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert isinstance(var_35.source_path, csv_importer_.CsvImportResult)
    assert var_35.records_read == -3895
    assert var_35.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_35.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_36 = "#Y1"
    assert var_36 == "#Y1"
    var_37 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=var_36,
        records_read=var_32,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_37, csv_importer_.CsvImportResult)
    assert var_37.source_path == "#Y1"
    assert var_37.target_path == "#Y1"
    assert var_37.records_imported == 850
    assert var_37.records is None
    csv_importer_.check_required_columns(fieldnames=var_21)


@pytest.mark.xfail(strict=True)
def test_117():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    csv_importer_.check_required_columns(fieldnames=var_5)


@pytest.mark.xfail(strict=True)
def test_118():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = lambda *args, **kwargs: False
    var_13 = -1
    assert var_13 == -1
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_12,
        records_imported=var_13,
        records=var_12,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.records_imported == -1
    var_14.__eq__(other=complex(1460.5485, 1802.0))
    var_11.__eq__(other=var_12)
    var_17 = "<E--reliability"
    assert var_17 == "<E--reliability"
    var_18 = dict
    var_19 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_17,
        records_read="Gs$r",
        records_imported=var_18,
        records=[],
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_19.target_path == "<E--reliability"
    assert var_19.records_read == "Gs$r"
    assert var_19.records == []
    var_20 = "data-property-type"
    assert var_20 == "data-property-type"
    var_21 = -474
    assert var_21 == -474
    var_22 = csv_importer_.CsvImportResult
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=-1785.72,
        records_read=var_21,
        records_imported=None,
        records=var_22,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "data-property-type"
    assert var_23.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_23.records_read == -474
    assert var_23.records_imported is None
    var_24 = -3895
    assert var_24 == -3895
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_22,
        records_read=var_24,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert isinstance(var_25.source_path, csv_importer_.CsvImportResult)
    assert var_25.records_read == -3895
    assert var_25.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_25.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_26 = lambda *args, **kwargs: False
    var_27 = -1
    assert var_27 == -1
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=var_26,
        records_read=var_26,
        records_imported=var_27,
        records=var_26,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.records_imported == -1
    var_29 = "data-property-type"
    assert var_29 == "data-property-type"
    var_30 = -474
    assert var_30 == -474
    var_31 = csv_importer_.CsvImportResult
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=-1785.72,
        records_read=var_30,
        records_imported=None,
        records=var_31,
    )
    assert isinstance(var_32, csv_importer_.CsvImportResult)
    assert var_32.source_path == "data-property-type"
    assert var_32.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_32.records_read == -474
    assert var_32.records_imported is None
    var_33 = -3895
    assert var_33 == -3895
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=var_31,
        records_read=var_33,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert isinstance(var_34.source_path, csv_importer_.CsvImportResult)
    assert var_34.records_read == -3895
    assert var_34.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_34.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_35 = "#Y1"
    assert var_35 == "#Y1"
    var_36 = csv_importer_.CsvImportResult(
        source_path=var_35,
        target_path=var_35,
        records_read=var_31,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert var_36.source_path == "#Y1"
    assert var_36.target_path == "#Y1"
    assert var_36.records_imported == 850
    assert var_36.records is None
    csv_importer_.check_required_columns(fieldnames=-1574.6, required_columns=var_21)


def test_119():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "<E--reliability"
    assert var_8 == "<E--reliability"
    var_9 = dict
    var_10 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_8,
        records_read="Gs$r",
        records_imported=var_9,
        records=[],
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_10.target_path == "<E--reliability"
    assert var_10.records_read == "Gs$r"
    assert var_10.records == []
    var_11 = lambda *args, **kwargs: False
    var_12 = -1
    assert var_12 == -1
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_11,
        records_imported=var_12,
        records=var_11,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.records_imported == -1
    var_14 = "data-property-type"
    assert var_14 == "data-property-type"
    var_15 = -474
    assert var_15 == -474
    var_16 = csv_importer_.CsvImportResult
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=-1785.72,
        records_read=var_15,
        records_imported=None,
        records=var_16,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "data-property-type"
    assert var_17.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_17.records_read == -474
    assert var_17.records_imported is None
    var_17.__eq__(other=var_16)
    var_19 = "data-property-type"
    assert var_19 == "data-property-type"
    var_20 = -474
    assert var_20 == -474
    var_21 = csv_importer_.CsvImportResult
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=-1785.72,
        records_read=var_20,
        records_imported=None,
        records=var_21,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.source_path == "data-property-type"
    assert var_22.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_22.records_read == -474
    assert var_22.records_imported is None
    var_23 = lambda *args, **kwargs: False
    var_24 = -1
    assert var_24 == -1
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_23,
        records_read=var_23,
        records_imported=var_24,
        records=var_23,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.records_imported == -1
    var_25.__eq__(other=complex(1460.5485, 1802.0))
    var_27 = "data-property-type"
    assert var_27 == "data-property-type"
    var_28 = -474
    assert var_28 == -474
    var_29 = csv_importer_.CsvImportResult
    var_30 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=-1785.72,
        records_read=var_28,
        records_imported=None,
        records=var_29,
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.source_path == "data-property-type"
    assert var_30.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_30.records_read == -474
    assert var_30.records_imported is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_21)


def test_120():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = lambda *args, **kwargs: False
    var_13 = -1
    assert var_13 == -1
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_12,
        records_imported=var_13,
        records=var_12,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.records_imported == -1
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_19 = lambda *args, **kwargs: False
    var_20 = -1
    assert var_20 == -1
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_19,
        records_read=var_19,
        records_imported=var_20,
        records=var_19,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.records_imported == -1
    var_21.__eq__(other=complex(1460.5485, 1802.0))
    var_18.__eq__(other=var_19)
    var_24 = "data-property-type"
    assert var_24 == "data-property-type"
    var_25 = -474
    assert var_25 == -474
    var_26 = csv_importer_.CsvImportResult
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=-1785.72,
        records_read=var_25,
        records_imported=None,
        records=var_26,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.source_path == "data-property-type"
    assert var_27.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_27.records_read == -474
    assert var_27.records_imported is None
    var_28 = -3895
    assert var_28 == -3895
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_26,
        records_read=var_28,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert isinstance(var_29.source_path, csv_importer_.CsvImportResult)
    assert var_29.records_read == -3895
    assert var_29.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_29.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_18.__eq__(other=var_12)


def test_121():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = lambda *args, **kwargs: False
    var_8 = -1
    assert var_8 == -1
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_7,
        records_read=var_7,
        records_imported=var_8,
        records=var_7,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.records_imported == -1
    var_9.__eq__(other=complex(1460.5485, 1802.0))
    var_6.__eq__(other=var_7)
    var_12 = "data-property-type"
    assert var_12 == "data-property-type"
    var_13 = -474
    assert var_13 == -474
    var_14 = csv_importer_.CsvImportResult
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=-1785.72,
        records_read=var_13,
        records_imported=None,
        records=var_14,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "data-property-type"
    assert var_15.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_15.records_read == -474
    assert var_15.records_imported is None
    var_15.__eq__(other=var_14)
    var_17 = lambda *args, **kwargs: False
    var_18 = -1
    assert var_18 == -1
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_17,
        records_imported=var_18,
        records=var_17,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.records_imported == -1
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_17)


def test_122():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_6, required_columns=var_6)


def test_123():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    var_15.__eq__(other=complex(1460.5485, 1802.0))
    var_17 = "data-property-type"
    assert var_17 == "data-property-type"
    var_18 = -474
    assert var_18 == -474
    var_19 = csv_importer_.CsvImportResult
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=-1785.72,
        records_read=var_18,
        records_imported=None,
        records=var_19,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "data-property-type"
    assert var_20.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_20.records_read == -474
    assert var_20.records_imported is None
    var_21 = -3895
    assert var_21 == -3895
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_19,
        records_read=var_21,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert isinstance(var_22.source_path, csv_importer_.CsvImportResult)
    assert var_22.records_read == -3895
    assert var_22.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_22.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_23 = "#Y1"
    assert var_23 == "#Y1"
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_23,
        records_read=var_19,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "#Y1"
    assert var_24.target_path == "#Y1"
    assert var_24.records_imported == 850
    assert var_24.records is None
    var_25 = "data-property-type"
    assert var_25 == "data-property-type"
    var_26 = -474
    assert var_26 == -474
    var_27 = csv_importer_.CsvImportResult
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=-1785.72,
        records_read=var_26,
        records_imported=None,
        records=var_27,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.source_path == "data-property-type"
    assert var_28.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_28.records_read == -474
    assert var_28.records_imported is None
    var_29 = "data-property-type"
    assert var_29 == "data-property-type"
    var_30 = -474
    assert var_30 == -474
    var_31 = csv_importer_.CsvImportResult
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=-1785.72,
        records_read=var_30,
        records_imported=None,
        records=var_31,
    )
    assert isinstance(var_32, csv_importer_.CsvImportResult)
    assert var_32.source_path == "data-property-type"
    assert var_32.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_32.records_read == -474
    assert var_32.records_imported is None
    var_33 = -3895
    assert var_33 == -3895
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=var_31,
        records_read=var_33,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert isinstance(var_34.source_path, csv_importer_.CsvImportResult)
    assert var_34.records_read == -3895
    assert var_34.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_34.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_35 = "data-property-type"
    assert var_35 == "data-property-type"
    var_36 = -474
    assert var_36 == -474
    var_37 = csv_importer_.CsvImportResult
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_35,
        target_path=-1785.72,
        records_read=var_36,
        records_imported=None,
        records=var_37,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert var_38.source_path == "data-property-type"
    assert var_38.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_38.records_read == -474
    assert var_38.records_imported is None
    var_38.__eq__(other=var_37)
    var_40 = "<E--reliability"
    assert var_40 == "<E--reliability"
    var_41 = dict
    var_42 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_40,
        records_read="Gs$r",
        records_imported=var_41,
        records=[],
    )
    assert isinstance(var_42, csv_importer_.CsvImportResult)
    assert var_42.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_42.target_path == "<E--reliability"
    assert var_42.records_read == "Gs$r"
    assert var_42.records == []
    var_43 = lambda *args, **kwargs: False
    var_44 = -1
    assert var_44 == -1
    var_45 = csv_importer_.CsvImportResult(
        source_path=var_43,
        target_path=var_43,
        records_read=var_43,
        records_imported=var_44,
        records=var_43,
    )
    assert isinstance(var_45, csv_importer_.CsvImportResult)
    assert var_45.records_imported == -1
    var_46 = "cost"
    assert var_46 == "cost"
    var_47 = 0
    assert var_47 == 0
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=False)


@pytest.mark.xfail(strict=True)
def test_124():
    var_0 = True
    assert var_0 is True
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    csv_importer_.check_required_columns(fieldnames=var_0)


def test_125():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = -3895
    assert var_10 == -3895
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_8,
        records_read=var_10,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert isinstance(var_11.source_path, csv_importer_.CsvImportResult)
    assert var_11.records_read == -3895
    assert var_11.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_11.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_12 = "#Y1"
    assert var_12 == "#Y1"
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_8,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == "#Y1"
    assert var_13.target_path == "#Y1"
    assert var_13.records_imported == 850
    assert var_13.records is None
    var_14 = "data-property-type"
    assert var_14 == "data-property-type"
    var_15 = -474
    assert var_15 == -474
    var_16 = csv_importer_.CsvImportResult
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=-1785.72,
        records_read=var_15,
        records_imported=None,
        records=var_16,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "data-property-type"
    assert var_17.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_17.records_read == -474
    assert var_17.records_imported is None
    var_18 = lambda *args, **kwargs: False
    var_19 = -1
    assert var_19 == -1
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=var_18,
        records_read=var_18,
        records_imported=var_19,
        records=var_18,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.records_imported == -1
    var_21 = "<E--reliability"
    assert var_21 == "<E--reliability"
    var_22 = dict
    var_23 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_21,
        records_read="Gs$r",
        records_imported=var_22,
        records=[],
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_23.target_path == "<E--reliability"
    assert var_23.records_read == "Gs$r"
    assert var_23.records == []
    var_24 = "data-property-type"
    assert var_24 == "data-property-type"
    var_25 = -474
    assert var_25 == -474
    var_26 = csv_importer_.CsvImportResult
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=-1785.72,
        records_read=var_25,
        records_imported=None,
        records=var_26,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.source_path == "data-property-type"
    assert var_27.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_27.records_read == -474
    assert var_27.records_imported is None
    var_27.__eq__(other=var_26)
    var_29 = "data-property-type"
    assert var_29 == "data-property-type"
    var_30 = -474
    assert var_30 == -474
    var_31 = csv_importer_.CsvImportResult
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=-1785.72,
        records_read=var_30,
        records_imported=None,
        records=var_31,
    )
    assert isinstance(var_32, csv_importer_.CsvImportResult)
    assert var_32.source_path == "data-property-type"
    assert var_32.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_32.records_read == -474
    assert var_32.records_imported is None
    var_33 = lambda *args, **kwargs: False
    var_34 = -1
    assert var_34 == -1
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_33,
        target_path=var_33,
        records_read=var_33,
        records_imported=var_34,
        records=var_33,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert var_35.records_imported == -1
    var_35.__eq__(other=complex(1460.5485, 1802.0))
    var_37 = lambda *args, **kwargs: -1460
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=False, optional_columns=var_37)


@pytest.mark.xfail(strict=True)
def test_126():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = -3895
    assert var_12 == -3895
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_10,
        records_read=var_12,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert isinstance(var_13.source_path, csv_importer_.CsvImportResult)
    assert var_13.records_read == -3895
    assert var_13.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_13.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_14 = "data-property-type"
    assert var_14 == "data-property-type"
    var_15 = -474
    assert var_15 == -474
    var_16 = csv_importer_.CsvImportResult
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=-1785.72,
        records_read=var_15,
        records_imported=None,
        records=var_16,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "data-property-type"
    assert var_17.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_17.records_read == -474
    assert var_17.records_imported is None
    var_18 = -3895
    assert var_18 == -3895
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_16,
        records_read=var_18,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert isinstance(var_19.source_path, csv_importer_.CsvImportResult)
    assert var_19.records_read == -3895
    assert var_19.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_19.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_20 = "#Y1"
    assert var_20 == "#Y1"
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_20,
        records_read=var_16,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.source_path == "#Y1"
    assert var_21.target_path == "#Y1"
    assert var_21.records_imported == 850
    assert var_21.records is None
    var_22 = lambda *args, **kwargs: False
    var_23 = -1
    assert var_23 == -1
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=var_22,
        records_read=var_22,
        records_imported=var_23,
        records=var_22,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.records_imported == -1
    var_25 = "data-property-type"
    assert var_25 == "data-property-type"
    var_26 = -474
    assert var_26 == -474
    var_27 = csv_importer_.CsvImportResult
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=-1785.72,
        records_read=var_26,
        records_imported=None,
        records=var_27,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.source_path == "data-property-type"
    assert var_28.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_28.records_read == -474
    assert var_28.records_imported is None
    var_28.__eq__(other=var_27)
    csv_importer_.import_csv_file(
        file_path=(-1531, -1337),
        target_csv_path="kB.L2Z1pXD",
        persist=var_5,
        required_columns=var_8,
        optional_columns=var_4,
    )


def test_127():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = -3895
    assert var_12 == -3895
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_10,
        records_read=var_12,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert isinstance(var_13.source_path, csv_importer_.CsvImportResult)
    assert var_13.records_read == -3895
    assert var_13.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_13.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_14 = "#Y1"
    assert var_14 == "#Y1"
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_14,
        records_read=var_10,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "#Y1"
    assert var_15.target_path == "#Y1"
    assert var_15.records_imported == 850
    assert var_15.records is None
    var_16 = "<E--reliability"
    assert var_16 == "<E--reliability"
    var_17 = dict
    var_18 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_16,
        records_read="Gs$r",
        records_imported=var_17,
        records=[],
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_18.target_path == "<E--reliability"
    assert var_18.records_read == "Gs$r"
    assert var_18.records == []
    var_19 = "data-property-type"
    assert var_19 == "data-property-type"
    var_20 = -474
    assert var_20 == -474
    var_21 = csv_importer_.CsvImportResult
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=-1785.72,
        records_read=var_20,
        records_imported=None,
        records=var_21,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.source_path == "data-property-type"
    assert var_22.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_22.records_read == -474
    assert var_22.records_imported is None
    var_23 = lambda *args, **kwargs: False
    var_24 = -1
    assert var_24 == -1
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_23,
        records_read=var_23,
        records_imported=var_24,
        records=var_23,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.records_imported == -1
    var_26 = "data-property-type"
    assert var_26 == "data-property-type"
    var_27 = -474
    assert var_27 == -474
    var_28 = csv_importer_.CsvImportResult
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=-1785.72,
        records_read=var_27,
        records_imported=None,
        records=var_28,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.source_path == "data-property-type"
    assert var_29.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_29.records_read == -474
    assert var_29.records_imported is None
    var_30 = lambda *args, **kwargs: False
    var_31 = -1
    assert var_31 == -1
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=var_30,
        records_read=var_30,
        records_imported=var_31,
        records=var_30,
    )
    assert isinstance(var_32, csv_importer_.CsvImportResult)
    assert var_32.records_imported == -1
    var_32.__eq__(other=complex(1460.5485, 1802.0))
    var_29.__eq__(other=var_30)
    var_35 = "data-property-type"
    assert var_35 == "data-property-type"
    var_36 = -474
    assert var_36 == -474
    var_37 = csv_importer_.CsvImportResult
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_35,
        target_path=-1785.72,
        records_read=var_36,
        records_imported=None,
        records=var_37,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert var_38.source_path == "data-property-type"
    assert var_38.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_38.records_read == -474
    assert var_38.records_imported is None
    var_39 = -3895
    assert var_39 == -3895
    var_40 = csv_importer_.CsvImportResult(
        source_path=var_38,
        target_path=var_37,
        records_read=var_39,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_40, csv_importer_.CsvImportResult)
    assert isinstance(var_40.source_path, csv_importer_.CsvImportResult)
    assert var_40.records_read == -3895
    assert var_40.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_40.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=None)


def test_128():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path=True,
            required_columns={
                "Next Scheduled Run": "acZD$l\n2%jW}]0Y@_",
                "Optional retry attempt cap override.": 1678.62,
            },
        )


@pytest.mark.xfail(strict=True)
def test_129():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = lambda *args, **kwargs: False
    var_13 = -1
    assert var_13 == -1
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_12,
        records_imported=var_13,
        records=var_12,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.records_imported == -1
    var_14.__eq__(other=complex(1460.5485, 1802.0))
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = lambda *args, **kwargs: False
    var_21 = -1
    assert var_21 == -1
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_20,
        records_read=var_20,
        records_imported=var_21,
        records=var_20,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.records_imported == -1
    var_22.__eq__(other=complex(1460.5485, 1802.0))
    var_19.__eq__(other=var_20)
    var_25 = "<E--reliability"
    assert var_25 == "<E--reliability"
    var_26 = dict
    var_27 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_25,
        records_read="Gs$r",
        records_imported=var_26,
        records=[],
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_27.target_path == "<E--reliability"
    assert var_27.records_read == "Gs$r"
    assert var_27.records == []
    var_28 = "data-property-type"
    assert var_28 == "data-property-type"
    var_29 = -474
    assert var_29 == -474
    var_30 = csv_importer_.CsvImportResult
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_28,
        target_path=-1785.72,
        records_read=var_29,
        records_imported=None,
        records=var_30,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.source_path == "data-property-type"
    assert var_31.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_31.records_read == -474
    assert var_31.records_imported is None
    var_32 = -3895
    assert var_32 == -3895
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=var_30,
        records_read=var_32,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert isinstance(var_33.source_path, csv_importer_.CsvImportResult)
    assert var_33.records_read == -3895
    assert var_33.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_33.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_34 = lambda *args, **kwargs: False
    var_35 = -1
    assert var_35 == -1
    var_36 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=var_34,
        records_read=var_34,
        records_imported=var_35,
        records=var_34,
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert var_36.records_imported == -1
    var_37 = "data-property-type"
    assert var_37 == "data-property-type"
    var_38 = -474
    assert var_38 == -474
    var_39 = csv_importer_.CsvImportResult
    var_40 = csv_importer_.CsvImportResult(
        source_path=var_37,
        target_path=-1785.72,
        records_read=var_38,
        records_imported=None,
        records=var_39,
    )
    assert isinstance(var_40, csv_importer_.CsvImportResult)
    assert var_40.source_path == "data-property-type"
    assert var_40.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_40.records_read == -474
    assert var_40.records_imported is None
    var_40.__eq__(other=var_39)
    csv_importer_.check_required_columns(fieldnames=-1805.66)


@pytest.mark.xfail(strict=True)
def test_130():
    csv_importer_.import_csv_file(file_path=True, target_csv_path=86400)


def test_131():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_12.__eq__(other=var_11)
    var_14 = "data-property-type"
    assert var_14 == "data-property-type"
    var_15 = -474
    assert var_15 == -474
    var_16 = csv_importer_.CsvImportResult
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=-1785.72,
        records_read=var_15,
        records_imported=None,
        records=var_16,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "data-property-type"
    assert var_17.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_17.records_read == -474
    assert var_17.records_imported is None
    var_18 = lambda *args, **kwargs: False
    var_19 = -1
    assert var_19 == -1
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=var_18,
        records_read=var_18,
        records_imported=var_19,
        records=var_18,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.records_imported == -1
    var_21 = "data-property-type"
    assert var_21 == "data-property-type"
    var_22 = -474
    assert var_22 == -474
    var_23 = csv_importer_.CsvImportResult
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=-1785.72,
        records_read=var_22,
        records_imported=None,
        records=var_23,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "data-property-type"
    assert var_24.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_24.records_read == -474
    assert var_24.records_imported is None
    var_25 = -3895
    assert var_25 == -3895
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_23,
        records_read=var_25,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert isinstance(var_26.source_path, csv_importer_.CsvImportResult)
    assert var_26.records_read == -3895
    assert var_26.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_26.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_27 = "data-property-type"
    assert var_27 == "data-property-type"
    var_28 = -474
    assert var_28 == -474
    var_29 = csv_importer_.CsvImportResult
    var_30 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=-1785.72,
        records_read=var_28,
        records_imported=None,
        records=var_29,
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.source_path == "data-property-type"
    assert var_30.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_30.records_read == -474
    assert var_30.records_imported is None
    var_31 = lambda *args, **kwargs: False
    var_32 = -1
    assert var_32 == -1
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=var_31,
        records_read=var_31,
        records_imported=var_32,
        records=var_31,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.records_imported == -1
    var_33.__eq__(other=complex(1460.5485, 1802.0))
    var_35 = "data-property-type"
    assert var_35 == "data-property-type"
    var_36 = -474
    assert var_36 == -474
    var_37 = csv_importer_.CsvImportResult
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_35,
        target_path=-1785.72,
        records_read=var_36,
        records_imported=None,
        records=var_37,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert var_38.source_path == "data-property-type"
    assert var_38.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_38.records_read == -474
    assert var_38.records_imported is None
    var_39 = -3895
    assert var_39 == -3895
    var_40 = csv_importer_.CsvImportResult(
        source_path=var_38,
        target_path=var_37,
        records_read=var_39,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_40, csv_importer_.CsvImportResult)
    assert isinstance(var_40.source_path, csv_importer_.CsvImportResult)
    assert var_40.records_read == -3895
    assert var_40.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_40.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_41 = "#Y1"
    assert var_41 == "#Y1"
    var_42 = csv_importer_.CsvImportResult(
        source_path=var_41,
        target_path=var_41,
        records_read=var_37,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_42, csv_importer_.CsvImportResult)
    assert var_42.source_path == "#Y1"
    assert var_42.target_path == "#Y1"
    assert var_42.records_imported == 850
    assert var_42.records is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_20)


@pytest.mark.xfail(strict=True)
def test_132():
    csv_importer_.import_csv_file(file_path=())


def test_133():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=())


@pytest.mark.xfail(strict=True)
def test_134():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "-dCEw~"
    assert var_8 == "-dCEw~"
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_8,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_8,
    )
    assert var_9 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_10 = "<E--reliability"
    assert var_10 == "<E--reliability"
    var_11 = dict
    var_12 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_10,
        records_read="Gs$r",
        records_imported=var_11,
        records=[],
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_12.target_path == "<E--reliability"
    assert var_12.records_read == "Gs$r"
    assert var_12.records == []
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    csv_importer_.format_imported_records_table(records=var_7)


@pytest.mark.xfail(strict=True)
def test_135():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "<E--reliability"
    assert var_3 == "<E--reliability"
    var_4 = dict
    var_5 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_3,
        records_read="Gs$r",
        records_imported=var_4,
        records=[],
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_5.target_path == "<E--reliability"
    assert var_5.records_read == "Gs$r"
    assert var_5.records == []
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_12.__eq__(other=complex(1460.5485, 1802.0))
    csv_importer_.import_csv_file(file_path={}, persist=var_11)


def test_136():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=-2599)


def test_137():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_3.__eq__(other=var_2)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_2)


@pytest.mark.xfail(strict=True)
def test_138():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = -3895
    assert var_10 == -3895
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_8,
        records_read=var_10,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert isinstance(var_11.source_path, csv_importer_.CsvImportResult)
    assert var_11.records_read == -3895
    assert var_11.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_11.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_12 = "#Y1"
    assert var_12 == "#Y1"
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_8,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == "#Y1"
    assert var_13.target_path == "#Y1"
    assert var_13.records_imported == 850
    assert var_13.records is None
    var_14 = "data-property-type"
    assert var_14 == "data-property-type"
    var_15 = -474
    assert var_15 == -474
    var_16 = csv_importer_.CsvImportResult
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=-1785.72,
        records_read=var_15,
        records_imported=None,
        records=var_16,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "data-property-type"
    assert var_17.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_17.records_read == -474
    assert var_17.records_imported is None
    var_17.__eq__(other=var_16)
    var_19 = "<E--reliability"
    assert var_19 == "<E--reliability"
    var_20 = dict
    var_21 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_19,
        records_read="Gs$r",
        records_imported=var_20,
        records=[],
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_21.target_path == "<E--reliability"
    assert var_21.records_read == "Gs$r"
    assert var_21.records == []
    var_22 = "data-property-type"
    assert var_22 == "data-property-type"
    var_23 = -474
    assert var_23 == -474
    var_24 = csv_importer_.CsvImportResult
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=-1785.72,
        records_read=var_23,
        records_imported=None,
        records=var_24,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.source_path == "data-property-type"
    assert var_25.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_25.records_read == -474
    assert var_25.records_imported is None
    var_26 = lambda *args, **kwargs: False
    var_27 = -1
    assert var_27 == -1
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=var_26,
        records_read=var_26,
        records_imported=var_27,
        records=var_26,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.records_imported == -1
    var_28.__eq__(other=complex(1460.5485, 1802.0))
    var_30 = "data-property-type"
    assert var_30 == "data-property-type"
    var_31 = -474
    assert var_31 == -474
    var_32 = csv_importer_.CsvImportResult
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=-1785.72,
        records_read=var_31,
        records_imported=None,
        records=var_32,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.source_path == "data-property-type"
    assert var_33.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_33.records_read == -474
    assert var_33.records_imported is None
    var_34 = lambda *args, **kwargs: "shared room?source_id?terraced house"
    csv_importer_.import_csv_file(file_path=var_34, persist=var_5)


def test_139():
    var_0 = "-dCEw~"
    assert var_0 == "-dCEw~"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_0,
    )
    assert var_1 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_2 = "data-property-type"
    assert var_2 == "data-property-type"
    var_3 = -474
    assert var_3 == -474
    var_4 = csv_importer_.CsvImportResult
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_2,
        target_path=-1785.72,
        records_read=var_3,
        records_imported=None,
        records=var_4,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.source_path == "data-property-type"
    assert var_5.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_5.records_read == -474
    assert var_5.records_imported is None
    var_6 = -3895
    assert var_6 == -3895
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=var_4,
        records_read=var_6,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert isinstance(var_7.source_path, csv_importer_.CsvImportResult)
    assert var_7.records_read == -3895
    assert var_7.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_7.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = lambda *args, **kwargs: False
    var_13 = -1
    assert var_13 == -1
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_12,
        records_imported=var_13,
        records=var_12,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.records_imported == -1
    var_14.__eq__(other=complex(1460.5485, 1802.0))
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = -3895
    assert var_20 == -3895
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_18,
        records_read=var_20,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert isinstance(var_21.source_path, csv_importer_.CsvImportResult)
    assert var_21.records_read == -3895
    assert var_21.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_21.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_22 = "#Y1"
    assert var_22 == "#Y1"
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=var_22,
        records_read=var_18,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "#Y1"
    assert var_23.target_path == "#Y1"
    assert var_23.records_imported == 850
    assert var_23.records is None
    var_24 = "<E--reliability"
    assert var_24 == "<E--reliability"
    var_25 = dict
    var_26 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_24,
        records_read="Gs$r",
        records_imported=var_25,
        records=[],
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_26.target_path == "<E--reliability"
    assert var_26.records_read == "Gs$r"
    assert var_26.records == []
    var_27 = "data-property-type"
    assert var_27 == "data-property-type"
    var_28 = -474
    assert var_28 == -474
    var_29 = csv_importer_.CsvImportResult
    var_30 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=-1785.72,
        records_read=var_28,
        records_imported=None,
        records=var_29,
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.source_path == "data-property-type"
    assert var_30.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_30.records_read == -474
    assert var_30.records_imported is None
    var_30.__eq__(other=var_29)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_26, required_columns=set())


def test_140():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = lambda *args, **kwargs: False
    var_13 = -1
    assert var_13 == -1
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_12,
        records_imported=var_13,
        records=var_12,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.records_imported == -1
    var_14.__eq__(other=complex(1460.5485, 1802.0))
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = -3895
    assert var_20 == -3895
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_18,
        records_read=var_20,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert isinstance(var_21.source_path, csv_importer_.CsvImportResult)
    assert var_21.records_read == -3895
    assert var_21.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_21.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_22 = "data-property-type"
    assert var_22 == "data-property-type"
    var_23 = -474
    assert var_23 == -474
    var_24 = csv_importer_.CsvImportResult
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=-1785.72,
        records_read=var_23,
        records_imported=None,
        records=var_24,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.source_path == "data-property-type"
    assert var_25.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_25.records_read == -474
    assert var_25.records_imported is None
    var_26 = lambda *args, **kwargs: False
    var_27 = -1
    assert var_27 == -1
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=var_26,
        records_read=var_26,
        records_imported=var_27,
        records=var_26,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.records_imported == -1
    var_28.__eq__(other=complex(1460.5485, 1802.0))
    var_25.__eq__(other=var_26)
    var_31 = "data-property-type"
    assert var_31 == "data-property-type"
    var_32 = -474
    assert var_32 == -474
    var_33 = csv_importer_.CsvImportResult
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=-1785.72,
        records_read=var_32,
        records_imported=None,
        records=var_33,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert var_34.source_path == "data-property-type"
    assert var_34.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_34.records_read == -474
    assert var_34.records_imported is None
    var_35 = "data-property-type"
    assert var_35 == "data-property-type"
    var_36 = -474
    assert var_36 == -474
    var_37 = csv_importer_.CsvImportResult
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_35,
        target_path=-1785.72,
        records_read=var_36,
        records_imported=None,
        records=var_37,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert var_38.source_path == "data-property-type"
    assert var_38.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_38.records_read == -474
    assert var_38.records_imported is None
    var_38.__eq__(other=var_37)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_12, required_columns=var_8)


@pytest.mark.xfail(strict=True)
def test_141():
    var_0 = lambda *args, **kwargs: [True, 2340.73, "E7IpYxql>"]
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    csv_importer_.import_csv_file(file_path=var_0, required_columns=var_0)


@pytest.mark.xfail(strict=True)
def test_142():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = -3895
    assert var_10 == -3895
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_8,
        records_read=var_10,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert isinstance(var_11.source_path, csv_importer_.CsvImportResult)
    assert var_11.records_read == -3895
    assert var_11.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_11.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_12 = "#Y1"
    assert var_12 == "#Y1"
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_8,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == "#Y1"
    assert var_13.target_path == "#Y1"
    assert var_13.records_imported == 850
    assert var_13.records is None
    var_14 = complex
    csv_importer_.import_csv_file(
        file_path=var_14, target_csv_path=True, persist=(-1409.37, "  Occurred: ")
    )


def test_143():
    var_0 = csv_importer_.CsvImportResult
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_0)


@pytest.mark.xfail(strict=True)
def test_144():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    csv_importer_.import_csv_file(file_path=var_3, target_csv_path=var_5)


@pytest.mark.xfail(strict=True)
def test_145():
    var_0 = csv_importer_.format_imported_records_table
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    csv_importer_.check_required_columns(fieldnames=var_0)


def test_146():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_5.__eq__(other=["once", 2])


def test_147():
    var_0 = "-dCEw~"
    assert var_0 == "-dCEw~"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_0,
    )
    assert var_1 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_2 = "data-property-type"
    assert var_2 == "data-property-type"
    var_3 = -474
    assert var_3 == -474
    var_4 = csv_importer_.CsvImportResult
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_2,
        target_path=-1785.72,
        records_read=var_3,
        records_imported=None,
        records=var_4,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.source_path == "data-property-type"
    assert var_5.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_5.records_read == -474
    assert var_5.records_imported is None
    var_5.__eq__(other=var_4)
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = -3895
    assert var_11 == -3895
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_9,
        records_read=var_11,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert isinstance(var_12.source_path, csv_importer_.CsvImportResult)
    assert var_12.records_read == -3895
    assert var_12.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_12.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = lambda *args, **kwargs: False
    var_18 = -1
    assert var_18 == -1
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_17,
        records_imported=var_18,
        records=var_17,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.records_imported == -1
    var_19.__eq__(other=complex(1460.5485, 1802.0))
    var_21 = "data-property-type"
    assert var_21 == "data-property-type"
    var_22 = -474
    assert var_22 == -474
    var_23 = csv_importer_.CsvImportResult
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=-1785.72,
        records_read=var_22,
        records_imported=None,
        records=var_23,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "data-property-type"
    assert var_24.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_24.records_read == -474
    assert var_24.records_imported is None
    var_25 = -3895
    assert var_25 == -3895
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_23,
        records_read=var_25,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert isinstance(var_26.source_path, csv_importer_.CsvImportResult)
    assert var_26.records_read == -3895
    assert var_26.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_26.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_27 = "#Y1"
    assert var_27 == "#Y1"
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_27,
        records_read=var_23,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.source_path == "#Y1"
    assert var_28.target_path == "#Y1"
    assert var_28.records_imported == 850
    assert var_28.records is None
    var_29 = "<E--reliability"
    assert var_29 == "<E--reliability"
    var_30 = dict
    var_31 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_29,
        records_read="Gs$r",
        records_imported=var_30,
        records=[],
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_31.target_path == "<E--reliability"
    assert var_31.records_read == "Gs$r"
    assert var_31.records == []
    var_32 = lambda *args, **kwargs: False
    var_33 = -1
    assert var_33 == -1
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=var_32,
        records_read=var_32,
        records_imported=var_33,
        records=var_32,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert var_34.records_imported == -1
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_23)


@pytest.mark.xfail(strict=True)
def test_148():
    var_0 = "-dCEw~"
    assert var_0 == "-dCEw~"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_0,
    )
    assert var_1 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_2 = "data-property-type"
    assert var_2 == "data-property-type"
    var_3 = -474
    assert var_3 == -474
    var_4 = csv_importer_.CsvImportResult
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_2,
        target_path=-1785.72,
        records_read=var_3,
        records_imported=None,
        records=var_4,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.source_path == "data-property-type"
    assert var_5.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_5.records_read == -474
    assert var_5.records_imported is None
    var_6 = -3895
    assert var_6 == -3895
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=var_4,
        records_read=var_6,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert isinstance(var_7.source_path, csv_importer_.CsvImportResult)
    assert var_7.records_read == -3895
    assert var_7.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_7.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = lambda *args, **kwargs: False
    var_13 = -1
    assert var_13 == -1
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_12,
        records_imported=var_13,
        records=var_12,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.records_imported == -1
    var_14.__eq__(other=complex(1460.5485, 1802.0))
    var_11.__eq__(other=var_12)
    var_17 = "data-property-type"
    assert var_17 == "data-property-type"
    var_18 = -474
    assert var_18 == -474
    var_19 = csv_importer_.CsvImportResult
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=-1785.72,
        records_read=var_18,
        records_imported=None,
        records=var_19,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "data-property-type"
    assert var_20.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_20.records_read == -474
    assert var_20.records_imported is None
    var_20.__eq__(other=var_19)
    csv_importer_.check_required_columns(
        fieldnames=[True, 2485.46, "3|"], required_columns=var_13
    )


def test_149():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    var_15.__eq__(other=complex(1460.5485, 1802.0))
    var_17 = "data-property-type"
    assert var_17 == "data-property-type"
    var_18 = -474
    assert var_18 == -474
    var_19 = csv_importer_.CsvImportResult
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=-1785.72,
        records_read=var_18,
        records_imported=None,
        records=var_19,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "data-property-type"
    assert var_20.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_20.records_read == -474
    assert var_20.records_imported is None
    var_21 = -3895
    assert var_21 == -3895
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_19,
        records_read=var_21,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert isinstance(var_22.source_path, csv_importer_.CsvImportResult)
    assert var_22.records_read == -3895
    assert var_22.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_22.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_23 = "#Y1"
    assert var_23 == "#Y1"
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_23,
        records_read=var_19,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "#Y1"
    assert var_24.target_path == "#Y1"
    assert var_24.records_imported == 850
    assert var_24.records is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path="': file is not valid UTF-8 text."
        )


@pytest.mark.xfail(strict=True)
def test_150():
    var_0 = "-dCEw~"
    assert var_0 == "-dCEw~"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_0,
    )
    assert var_1 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_2 = "data-property-type"
    assert var_2 == "data-property-type"
    var_3 = -474
    assert var_3 == -474
    var_4 = csv_importer_.CsvImportResult
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_2,
        target_path=-1785.72,
        records_read=var_3,
        records_imported=None,
        records=var_4,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.source_path == "data-property-type"
    assert var_5.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_5.records_read == -474
    assert var_5.records_imported is None
    var_6 = -3895
    assert var_6 == -3895
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=var_4,
        records_read=var_6,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert isinstance(var_7.source_path, csv_importer_.CsvImportResult)
    assert var_7.records_read == -3895
    assert var_7.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_7.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_8 = "#Y1"
    assert var_8 == "#Y1"
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_4,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "#Y1"
    assert var_9.target_path == "#Y1"
    assert var_9.records_imported == 850
    assert var_9.records is None
    var_10 = "data-property-type"
    assert var_10 == "data-property-type"
    var_11 = -474
    assert var_11 == -474
    var_12 = csv_importer_.CsvImportResult
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=-1785.72,
        records_read=var_11,
        records_imported=None,
        records=var_12,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == "data-property-type"
    assert var_13.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_13.records_read == -474
    assert var_13.records_imported is None
    csv_importer_.check_required_columns(fieldnames=var_11, required_columns=var_2)


@pytest.mark.xfail(strict=True)
def test_151():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = lambda *args, **kwargs: False
    var_8 = -1
    assert var_8 == -1
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_7,
        records_read=var_7,
        records_imported=var_8,
        records=var_7,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.records_imported == -1
    var_9.__eq__(other=complex(1460.5485, 1802.0))
    var_11 = "-dCEw~"
    assert var_11 == "-dCEw~"
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_11,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_11,
    )
    assert var_12 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_16.__eq__(other=var_15)
    var_18 = "data-property-type"
    assert var_18 == "data-property-type"
    var_19 = -474
    assert var_19 == -474
    var_20 = csv_importer_.CsvImportResult
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=-1785.72,
        records_read=var_19,
        records_imported=None,
        records=var_20,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.source_path == "data-property-type"
    assert var_21.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_21.records_read == -474
    assert var_21.records_imported is None
    var_22 = lambda *args, **kwargs: False
    var_23 = -1
    assert var_23 == -1
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=var_22,
        records_read=var_22,
        records_imported=var_23,
        records=var_22,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.records_imported == -1
    var_24.__eq__(other=complex(1460.5485, 1802.0))
    var_21.__eq__(other=var_22)
    var_27 = "<E--reliability"
    assert var_27 == "<E--reliability"
    var_28 = dict
    var_29 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_27,
        records_read="Gs$r",
        records_imported=var_28,
        records=[],
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_29.target_path == "<E--reliability"
    assert var_29.records_read == "Gs$r"
    assert var_29.records == []
    var_30 = lambda *args, **kwargs: False
    var_31 = -1
    assert var_31 == -1
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=var_30,
        records_read=var_30,
        records_imported=var_31,
        records=var_30,
    )
    assert isinstance(var_32, csv_importer_.CsvImportResult)
    assert var_32.records_imported == -1
    var_33 = var_32.__eq__(other=var_32)
    assert var_33 is True
    csv_importer_.import_csv_file(file_path=var_15, required_columns=var_0)


def test_152():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=True)


def test_153():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path=complex(885.1, -439.216), optional_columns=var_2
        )


@pytest.mark.xfail(strict=True)
def test_154():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_11.__eq__(other=var_10)
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = lambda *args, **kwargs: False
    var_18 = -1
    assert var_18 == -1
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_17,
        records_imported=var_18,
        records=var_17,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.records_imported == -1
    var_19.__eq__(other=complex(1460.5485, 1802.0))
    var_16.__eq__(other=var_17)
    var_22 = "data-property-type"
    assert var_22 == "data-property-type"
    var_23 = -474
    assert var_23 == -474
    var_24 = csv_importer_.CsvImportResult
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=-1785.72,
        records_read=var_23,
        records_imported=None,
        records=var_24,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.source_path == "data-property-type"
    assert var_25.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_25.records_read == -474
    assert var_25.records_imported is None
    var_26 = lambda *args, **kwargs: False
    var_27 = -1
    assert var_27 == -1
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=var_26,
        records_read=var_26,
        records_imported=var_27,
        records=var_26,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.records_imported == -1
    var_29 = "data-property-type"
    assert var_29 == "data-property-type"
    var_30 = -474
    assert var_30 == -474
    var_31 = csv_importer_.CsvImportResult
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=-1785.72,
        records_read=var_30,
        records_imported=None,
        records=var_31,
    )
    assert isinstance(var_32, csv_importer_.CsvImportResult)
    assert var_32.source_path == "data-property-type"
    assert var_32.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_32.records_read == -474
    assert var_32.records_imported is None
    var_33 = -3895
    assert var_33 == -3895
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=var_31,
        records_read=var_33,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert isinstance(var_34.source_path, csv_importer_.CsvImportResult)
    assert var_34.records_read == -3895
    assert var_34.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_34.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_35 = lambda *args, **kwargs: False
    var_36 = -1
    assert var_36 == -1
    var_37 = csv_importer_.CsvImportResult(
        source_path=var_35,
        target_path=var_35,
        records_read=var_35,
        records_imported=var_36,
        records=var_35,
    )
    assert isinstance(var_37, csv_importer_.CsvImportResult)
    assert var_37.records_imported == -1
    var_38 = var_37.__eq__(other=var_37)
    assert var_38 is True
    var_39 = "data-property-type"
    assert var_39 == "data-property-type"
    var_40 = -474
    assert var_40 == -474
    var_41 = csv_importer_.CsvImportResult
    var_42 = csv_importer_.CsvImportResult(
        source_path=var_39,
        target_path=-1785.72,
        records_read=var_40,
        records_imported=None,
        records=var_41,
    )
    assert isinstance(var_42, csv_importer_.CsvImportResult)
    assert var_42.source_path == "data-property-type"
    assert var_42.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_42.records_read == -474
    assert var_42.records_imported is None
    var_43 = -3895
    assert var_43 == -3895
    var_44 = csv_importer_.CsvImportResult(
        source_path=var_42,
        target_path=var_41,
        records_read=var_43,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_44, csv_importer_.CsvImportResult)
    assert isinstance(var_44.source_path, csv_importer_.CsvImportResult)
    assert var_44.records_read == -3895
    assert var_44.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_44.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_45 = "#Y1"
    assert var_45 == "#Y1"
    var_46 = csv_importer_.CsvImportResult(
        source_path=var_45,
        target_path=var_45,
        records_read=var_41,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_46, csv_importer_.CsvImportResult)
    assert var_46.source_path == "#Y1"
    assert var_46.target_path == "#Y1"
    assert var_46.records_imported == 850
    assert var_46.records is None
    var_47 = "-dCEw~"
    assert var_47 == "-dCEw~"
    var_48 = csv_importer_.CsvImportResult(
        source_path=var_47,
        target_path=var_47,
        records_read=var_47,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_47,
    )
    assert var_48 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_49 = "<E--reliability"
    assert var_49 == "<E--reliability"
    var_50 = dict
    var_51 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_49,
        records_read="Gs$r",
        records_imported=var_50,
        records=[],
    )
    assert isinstance(var_51, csv_importer_.CsvImportResult)
    assert var_51.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_51.target_path == "<E--reliability"
    assert var_51.records_read == "Gs$r"
    assert var_51.records == []
    csv_importer_.format_imported_records_table(records=var_41)


def test_155():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_11.__eq__(other=var_10)
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = -3895
    assert var_17 == -3895
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_15,
        records_read=var_17,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert isinstance(var_18.source_path, csv_importer_.CsvImportResult)
    assert var_18.records_read == -3895
    assert var_18.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_18.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_19 = "data-property-type"
    assert var_19 == "data-property-type"
    var_20 = -474
    assert var_20 == -474
    var_21 = csv_importer_.CsvImportResult
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=-1785.72,
        records_read=var_20,
        records_imported=None,
        records=var_21,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.source_path == "data-property-type"
    assert var_22.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_22.records_read == -474
    assert var_22.records_imported is None
    var_23 = "data-property-type"
    assert var_23 == "data-property-type"
    var_24 = -474
    assert var_24 == -474
    var_25 = csv_importer_.CsvImportResult
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=-1785.72,
        records_read=var_24,
        records_imported=None,
        records=var_25,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == "data-property-type"
    assert var_26.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_26.records_read == -474
    assert var_26.records_imported is None
    var_27 = lambda *args, **kwargs: False
    var_28 = -1
    assert var_28 == -1
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_27,
        records_read=var_27,
        records_imported=var_28,
        records=var_27,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.records_imported == -1
    var_29.__eq__(other=complex(1460.5485, 1802.0))
    var_26.__eq__(other=var_27)
    var_32 = "-dCEw~"
    assert var_32 == "-dCEw~"
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=var_32,
        records_read=var_32,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_32,
    )
    assert var_33 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_34 = "<E--reliability"
    assert var_34 == "<E--reliability"
    var_35 = dict
    var_36 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_34,
        records_read="Gs$r",
        records_imported=var_35,
        records=[],
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert var_36.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_36.target_path == "<E--reliability"
    assert var_36.records_read == "Gs$r"
    assert var_36.records == []
    var_37 = lambda *args, **kwargs: False
    var_38 = -1
    assert var_38 == -1
    var_39 = csv_importer_.CsvImportResult(
        source_path=var_37,
        target_path=var_37,
        records_read=var_37,
        records_imported=var_38,
        records=var_37,
    )
    assert isinstance(var_39, csv_importer_.CsvImportResult)
    assert var_39.records_imported == -1
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_15)


@pytest.mark.xfail(strict=True)
def test_156():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = lambda *args, **kwargs: False
    var_8 = -1
    assert var_8 == -1
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_7,
        records_read=var_7,
        records_imported=var_8,
        records=var_7,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.records_imported == -1
    var_9.__eq__(other=complex(1460.5485, 1802.0))
    var_6.__eq__(other=var_7)
    var_12 = "data-property-type"
    assert var_12 == "data-property-type"
    var_13 = -474
    assert var_13 == -474
    var_14 = csv_importer_.CsvImportResult
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=-1785.72,
        records_read=var_13,
        records_imported=None,
        records=var_14,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "data-property-type"
    assert var_15.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_15.records_read == -474
    assert var_15.records_imported is None
    var_16 = -3895
    assert var_16 == -3895
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_14,
        records_read=var_16,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert isinstance(var_17.source_path, csv_importer_.CsvImportResult)
    assert var_17.records_read == -3895
    assert var_17.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_17.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_18 = lambda *args, **kwargs: False
    var_19 = -1
    assert var_19 == -1
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=var_18,
        records_read=var_18,
        records_imported=var_19,
        records=var_18,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.records_imported == -1
    csv_importer_.format_imported_records_table(records=var_4)


def test_157():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "<E--reliability"
    assert var_3 == "<E--reliability"
    var_4 = dict
    var_5 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_3,
        records_read="Gs$r",
        records_imported=var_4,
        records=[],
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_5.target_path == "<E--reliability"
    assert var_5.records_read == "Gs$r"
    assert var_5.records == []
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = -3895
    assert var_10 == -3895
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_8,
        records_read=var_10,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert isinstance(var_11.source_path, csv_importer_.CsvImportResult)
    assert var_11.records_read == -3895
    assert var_11.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_11.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_12 = ""
    assert var_12 == ""
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=None)


def test_158():
    var_0 = "-dCEw~"
    assert var_0 == "-dCEw~"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_0,
    )
    assert var_1 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_2 = lambda *args, **kwargs: False
    var_3 = -1
    assert var_3 == -1
    var_4 = csv_importer_.CsvImportResult(
        source_path=var_2,
        target_path=var_2,
        records_read=var_2,
        records_imported=var_3,
        records=var_2,
    )
    assert isinstance(var_4, csv_importer_.CsvImportResult)
    assert var_4.records_imported == -1
    var_5 = "data-property-type"
    assert var_5 == "data-property-type"
    var_6 = -474
    assert var_6 == -474
    var_7 = csv_importer_.CsvImportResult
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=-1785.72,
        records_read=var_6,
        records_imported=None,
        records=var_7,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert var_8.source_path == "data-property-type"
    assert var_8.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_8.records_read == -474
    assert var_8.records_imported is None
    var_9 = -3895
    assert var_9 == -3895
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_7,
        records_read=var_9,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert isinstance(var_10.source_path, csv_importer_.CsvImportResult)
    assert var_10.records_read == -3895
    assert var_10.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_10.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_11 = "#Y1"
    assert var_11 == "#Y1"
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_7,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "#Y1"
    assert var_12.target_path == "#Y1"
    assert var_12.records_imported == 850
    assert var_12.records is None
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = lambda *args, **kwargs: False
    var_18 = -1
    assert var_18 == -1
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_17,
        records_imported=var_18,
        records=var_17,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.records_imported == -1
    var_19.__eq__(other=complex(1460.5485, 1802.0))
    var_21 = "data-property-type"
    assert var_21 == "data-property-type"
    var_22 = -474
    assert var_22 == -474
    var_23 = csv_importer_.CsvImportResult
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=-1785.72,
        records_read=var_22,
        records_imported=None,
        records=var_23,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "data-property-type"
    assert var_24.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_24.records_read == -474
    assert var_24.records_imported is None
    var_24.__eq__(other=var_23)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_15)


@pytest.mark.xfail(strict=True)
def test_159():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    var_15.__eq__(other=complex(1460.5485, 1802.0))
    var_17 = "-dCEw~"
    assert var_17 == "-dCEw~"
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_17,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_17,
    )
    assert var_18 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_19 = "data-property-type"
    assert var_19 == "data-property-type"
    var_20 = -474
    assert var_20 == -474
    var_21 = csv_importer_.CsvImportResult
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=-1785.72,
        records_read=var_20,
        records_imported=None,
        records=var_21,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.source_path == "data-property-type"
    assert var_22.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_22.records_read == -474
    assert var_22.records_imported is None
    var_22.__eq__(other=var_21)
    var_24 = "data-property-type"
    assert var_24 == "data-property-type"
    var_25 = -474
    assert var_25 == -474
    var_26 = csv_importer_.CsvImportResult
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=-1785.72,
        records_read=var_25,
        records_imported=None,
        records=var_26,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.source_path == "data-property-type"
    assert var_27.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_27.records_read == -474
    assert var_27.records_imported is None
    var_28 = lambda *args, **kwargs: False
    var_29 = -1
    assert var_29 == -1
    var_30 = csv_importer_.CsvImportResult(
        source_path=var_28,
        target_path=var_28,
        records_read=var_28,
        records_imported=var_29,
        records=var_28,
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.records_imported == -1
    var_31 = "data-property-type"
    assert var_31 == "data-property-type"
    var_32 = -474
    assert var_32 == -474
    var_33 = csv_importer_.CsvImportResult
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=-1785.72,
        records_read=var_32,
        records_imported=None,
        records=var_33,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert var_34.source_path == "data-property-type"
    assert var_34.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_34.records_read == -474
    assert var_34.records_imported is None
    var_35 = -3895
    assert var_35 == -3895
    var_36 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=var_33,
        records_read=var_35,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert isinstance(var_36.source_path, csv_importer_.CsvImportResult)
    assert var_36.records_read == -3895
    assert var_36.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_36.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_37 = "data-property-type"
    assert var_37 == "data-property-type"
    var_38 = -474
    assert var_38 == -474
    var_39 = csv_importer_.CsvImportResult
    var_40 = csv_importer_.CsvImportResult(
        source_path=var_37,
        target_path=-1785.72,
        records_read=var_38,
        records_imported=None,
        records=var_39,
    )
    assert isinstance(var_40, csv_importer_.CsvImportResult)
    assert var_40.source_path == "data-property-type"
    assert var_40.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_40.records_read == -474
    assert var_40.records_imported is None
    var_41 = -3895
    assert var_41 == -3895
    var_42 = csv_importer_.CsvImportResult(
        source_path=var_40,
        target_path=var_39,
        records_read=var_41,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_42, csv_importer_.CsvImportResult)
    assert isinstance(var_42.source_path, csv_importer_.CsvImportResult)
    assert var_42.records_read == -3895
    assert var_42.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_42.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_43 = "#Y1"
    assert var_43 == "#Y1"
    var_44 = csv_importer_.CsvImportResult(
        source_path=var_43,
        target_path=var_43,
        records_read=var_39,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_44, csv_importer_.CsvImportResult)
    assert var_44.source_path == "#Y1"
    assert var_44.target_path == "#Y1"
    assert var_44.records_imported == 850
    assert var_44.records is None
    var_45 = lambda *args, **kwargs: False
    var_46 = -1
    assert var_46 == -1
    var_47 = csv_importer_.CsvImportResult(
        source_path=var_45,
        target_path=var_45,
        records_read=var_45,
        records_imported=var_46,
        records=var_45,
    )
    assert isinstance(var_47, csv_importer_.CsvImportResult)
    assert var_47.records_imported == -1
    var_48 = var_47.__eq__(other=var_47)
    assert var_48 is True
    var_49 = "<E--reliability"
    assert var_49 == "<E--reliability"
    var_50 = dict
    var_51 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_49,
        records_read="Gs$r",
        records_imported=var_50,
        records=[],
    )
    assert isinstance(var_51, csv_importer_.CsvImportResult)
    assert var_51.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_51.target_path == "<E--reliability"
    assert var_51.records_read == "Gs$r"
    assert var_51.records == []
    csv_importer_.check_required_columns(fieldnames=var_45)


def test_160():
    var_0 = bool
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_0)


@pytest.mark.xfail(strict=True)
def test_161():
    var_0 = True
    assert var_0 is True
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    csv_importer_.import_csv_file(
        file_path=[], target_csv_path=[1000.0, 0.0], persist=var_0
    )


def test_162():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = lambda *args, **kwargs: False
    var_8 = -1
    assert var_8 == -1
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_7,
        records_read=var_7,
        records_imported=var_8,
        records=var_7,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.records_imported == -1
    var_9.__eq__(other=complex(1460.5485, 1802.0))
    var_11 = "data-property-type"
    assert var_11 == "data-property-type"
    var_12 = -474
    assert var_12 == -474
    var_13 = csv_importer_.CsvImportResult
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=-1785.72,
        records_read=var_12,
        records_imported=None,
        records=var_13,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "data-property-type"
    assert var_14.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_14.records_read == -474
    assert var_14.records_imported is None
    var_14.__eq__(other=var_13)
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = -3895
    assert var_20 == -3895
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_18,
        records_read=var_20,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert isinstance(var_21.source_path, csv_importer_.CsvImportResult)
    assert var_21.records_read == -3895
    assert var_21.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_21.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_22 = "#Y1"
    assert var_22 == "#Y1"
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=var_22,
        records_read=var_18,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "#Y1"
    assert var_23.target_path == "#Y1"
    assert var_23.records_imported == 850
    assert var_23.records is None
    var_24 = lambda *args, **kwargs: False
    var_25 = -1
    assert var_25 == -1
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_24,
        records_read=var_24,
        records_imported=var_25,
        records=var_24,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.records_imported == -1
    var_27 = var_26.__eq__(other=var_26)
    assert var_27 is True
    var_28 = "<E--reliability"
    assert var_28 == "<E--reliability"
    var_29 = dict
    var_30 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_28,
        records_read="Gs$r",
        records_imported=var_29,
        records=[],
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_30.target_path == "<E--reliability"
    assert var_30.records_read == "Gs$r"
    assert var_30.records == []
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_24)


def test_163():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = -3895
    assert var_7 == -3895
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_5,
        records_read=var_7,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert isinstance(var_8.source_path, csv_importer_.CsvImportResult)
    assert var_8.records_read == -3895
    assert var_8.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_8.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_9 = "-dCEw~"
    assert var_9 == "-dCEw~"
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_9,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_9,
    )
    assert var_10 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_11 = "data-property-type"
    assert var_11 == "data-property-type"
    var_12 = -474
    assert var_12 == -474
    var_13 = csv_importer_.CsvImportResult
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=-1785.72,
        records_read=var_12,
        records_imported=None,
        records=var_13,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "data-property-type"
    assert var_14.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_14.records_read == -474
    assert var_14.records_imported is None
    var_15 = -3895
    assert var_15 == -3895
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_13,
        records_read=var_15,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert isinstance(var_16.source_path, csv_importer_.CsvImportResult)
    assert var_16.records_read == -3895
    assert var_16.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_16.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_17 = "#Y1"
    assert var_17 == "#Y1"
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_13,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "#Y1"
    assert var_18.target_path == "#Y1"
    assert var_18.records_imported == 850
    assert var_18.records is None
    var_19 = lambda *args, **kwargs: False
    var_20 = -1
    assert var_20 == -1
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_19,
        records_read=var_19,
        records_imported=var_20,
        records=var_19,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.records_imported == -1
    var_22 = var_21.__eq__(other=var_21)
    assert var_22 is True
    var_23 = "data-property-type"
    assert var_23 == "data-property-type"
    var_24 = -474
    assert var_24 == -474
    var_25 = csv_importer_.CsvImportResult
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=-1785.72,
        records_read=var_24,
        records_imported=None,
        records=var_25,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == "data-property-type"
    assert var_26.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_26.records_read == -474
    assert var_26.records_imported is None
    var_27 = "data-property-type"
    assert var_27 == "data-property-type"
    var_28 = -474
    assert var_28 == -474
    var_29 = csv_importer_.CsvImportResult
    var_30 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=-1785.72,
        records_read=var_28,
        records_imported=None,
        records=var_29,
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.source_path == "data-property-type"
    assert var_30.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_30.records_read == -474
    assert var_30.records_imported is None
    var_30.__eq__(other=var_29)
    var_32 = lambda *args, **kwargs: False
    var_33 = -1
    assert var_33 == -1
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=var_32,
        records_read=var_32,
        records_imported=var_33,
        records=var_32,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert var_34.records_imported == -1
    var_35 = "data-property-type"
    assert var_35 == "data-property-type"
    var_36 = -474
    assert var_36 == -474
    var_37 = csv_importer_.CsvImportResult
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_35,
        target_path=-1785.72,
        records_read=var_36,
        records_imported=None,
        records=var_37,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert var_38.source_path == "data-property-type"
    assert var_38.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_38.records_read == -474
    assert var_38.records_imported is None
    var_39 = lambda *args, **kwargs: False
    var_40 = -1
    assert var_40 == -1
    var_41 = csv_importer_.CsvImportResult(
        source_path=var_39,
        target_path=var_39,
        records_read=var_39,
        records_imported=var_40,
        records=var_39,
    )
    assert isinstance(var_41, csv_importer_.CsvImportResult)
    assert var_41.records_imported == -1
    var_41.__eq__(other=complex(1460.5485, 1802.0))
    var_43 = "data-property-type"
    assert var_43 == "data-property-type"
    var_44 = -474
    assert var_44 == -474
    var_45 = csv_importer_.CsvImportResult
    var_46 = csv_importer_.CsvImportResult(
        source_path=var_43,
        target_path=-1785.72,
        records_read=var_44,
        records_imported=None,
        records=var_45,
    )
    assert isinstance(var_46, csv_importer_.CsvImportResult)
    assert var_46.source_path == "data-property-type"
    assert var_46.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_46.records_read == -474
    assert var_46.records_imported is None
    var_47 = lambda *args, **kwargs: False
    var_48 = -1
    assert var_48 == -1
    var_49 = csv_importer_.CsvImportResult(
        source_path=var_47,
        target_path=var_47,
        records_read=var_47,
        records_imported=var_48,
        records=var_47,
    )
    assert isinstance(var_49, csv_importer_.CsvImportResult)
    assert var_49.records_imported == -1
    var_49.__eq__(other=complex(1460.5485, 1802.0))
    var_46.__eq__(other=var_47)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path={0.5, ")-&\ne%P\x0c", "e.PJ{"})


@pytest.mark.xfail(strict=True)
def test_164():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = "<E--reliability"
    assert var_9 == "<E--reliability"
    var_10 = dict
    var_11 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_9,
        records_read="Gs$r",
        records_imported=var_10,
        records=[],
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_11.target_path == "<E--reliability"
    assert var_11.records_read == "Gs$r"
    assert var_11.records == []
    var_12 = "data-property-type"
    assert var_12 == "data-property-type"
    var_13 = -474
    assert var_13 == -474
    var_14 = csv_importer_.CsvImportResult
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=-1785.72,
        records_read=var_13,
        records_imported=None,
        records=var_14,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "data-property-type"
    assert var_15.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_15.records_read == -474
    assert var_15.records_imported is None
    var_16 = -3895
    assert var_16 == -3895
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_14,
        records_read=var_16,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert isinstance(var_17.source_path, csv_importer_.CsvImportResult)
    assert var_17.records_read == -3895
    assert var_17.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_17.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_18 = "#Y1"
    assert var_18 == "#Y1"
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=var_18,
        records_read=var_14,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "#Y1"
    assert var_19.target_path == "#Y1"
    assert var_19.records_imported == 850
    assert var_19.records is None
    var_20 = lambda *args, **kwargs: False
    var_21 = -1
    assert var_21 == -1
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_20,
        records_read=var_20,
        records_imported=var_21,
        records=var_20,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.records_imported == -1
    var_23 = var_22.__eq__(other=var_22)
    assert var_23 is True
    var_24 = "data-property-type"
    assert var_24 == "data-property-type"
    var_25 = -474
    assert var_25 == -474
    var_26 = csv_importer_.CsvImportResult
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=-1785.72,
        records_read=var_25,
        records_imported=None,
        records=var_26,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.source_path == "data-property-type"
    assert var_27.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_27.records_read == -474
    assert var_27.records_imported is None
    var_28 = -3895
    assert var_28 == -3895
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_26,
        records_read=var_28,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert isinstance(var_29.source_path, csv_importer_.CsvImportResult)
    assert var_29.records_read == -3895
    assert var_29.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_29.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_30 = "data-property-type"
    assert var_30 == "data-property-type"
    var_31 = -474
    assert var_31 == -474
    var_32 = csv_importer_.CsvImportResult
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=-1785.72,
        records_read=var_31,
        records_imported=None,
        records=var_32,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.source_path == "data-property-type"
    assert var_33.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_33.records_read == -474
    assert var_33.records_imported is None
    var_34 = "data-property-type"
    assert var_34 == "data-property-type"
    var_35 = -474
    assert var_35 == -474
    var_36 = csv_importer_.CsvImportResult
    var_37 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=-1785.72,
        records_read=var_35,
        records_imported=None,
        records=var_36,
    )
    assert isinstance(var_37, csv_importer_.CsvImportResult)
    assert var_37.source_path == "data-property-type"
    assert var_37.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_37.records_read == -474
    assert var_37.records_imported is None
    var_37.__eq__(other=var_36)
    var_39 = "data-property-type"
    assert var_39 == "data-property-type"
    var_40 = -474
    assert var_40 == -474
    var_41 = csv_importer_.CsvImportResult
    var_42 = csv_importer_.CsvImportResult(
        source_path=var_39,
        target_path=-1785.72,
        records_read=var_40,
        records_imported=None,
        records=var_41,
    )
    assert isinstance(var_42, csv_importer_.CsvImportResult)
    assert var_42.source_path == "data-property-type"
    assert var_42.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_42.records_read == -474
    assert var_42.records_imported is None
    var_43 = lambda *args, **kwargs: False
    var_44 = -1
    assert var_44 == -1
    var_45 = csv_importer_.CsvImportResult(
        source_path=var_43,
        target_path=var_43,
        records_read=var_43,
        records_imported=var_44,
        records=var_43,
    )
    assert isinstance(var_45, csv_importer_.CsvImportResult)
    assert var_45.records_imported == -1
    var_45.__eq__(other=complex(1460.5485, 1802.0))
    var_47 = lambda *args, **kwargs: False
    var_48 = -1
    assert var_48 == -1
    var_49 = csv_importer_.CsvImportResult(
        source_path=var_47,
        target_path=var_47,
        records_read=var_47,
        records_imported=var_48,
        records=var_47,
    )
    assert isinstance(var_49, csv_importer_.CsvImportResult)
    assert var_49.records_imported == -1
    csv_importer_.check_required_columns(fieldnames=var_32)


@pytest.mark.xfail(strict=True)
def test_165():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    var_15.__eq__(other=complex(1460.5485, 1802.0))
    var_17 = "data-property-type"
    assert var_17 == "data-property-type"
    var_18 = -474
    assert var_18 == -474
    var_19 = csv_importer_.CsvImportResult
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=-1785.72,
        records_read=var_18,
        records_imported=None,
        records=var_19,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "data-property-type"
    assert var_20.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_20.records_read == -474
    assert var_20.records_imported is None
    var_21 = -3895
    assert var_21 == -3895
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_19,
        records_read=var_21,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert isinstance(var_22.source_path, csv_importer_.CsvImportResult)
    assert var_22.records_read == -3895
    assert var_22.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_22.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_23 = "data-property-type"
    assert var_23 == "data-property-type"
    var_24 = -474
    assert var_24 == -474
    var_25 = csv_importer_.CsvImportResult
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=-1785.72,
        records_read=var_24,
        records_imported=None,
        records=var_25,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == "data-property-type"
    assert var_26.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_26.records_read == -474
    assert var_26.records_imported is None
    var_26.__eq__(other=var_25)
    csv_importer_.import_csv_file(file_path=var_20, persist=var_17)


def test_166():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames="1s_")


@pytest.mark.xfail(strict=True)
def test_167():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = -3895
    assert var_8 == -3895
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_6,
        records_read=var_8,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert isinstance(var_9.source_path, csv_importer_.CsvImportResult)
    assert var_9.records_read == -3895
    assert var_9.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_9.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_10 = "<E--reliability"
    assert var_10 == "<E--reliability"
    var_11 = dict
    var_12 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_10,
        records_read="Gs$r",
        records_imported=var_11,
        records=[],
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_12.target_path == "<E--reliability"
    assert var_12.records_read == "Gs$r"
    assert var_12.records == []
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    var_16 = var_15.__eq__(other=var_15)
    assert var_16 is True
    csv_importer_.import_csv_file(file_path=var_7, optional_columns=var_4)


@pytest.mark.xfail(strict=True)
def test_168():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = lambda *args, **kwargs: False
    var_4 = -1
    assert var_4 == -1
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_3,
        records_read=var_3,
        records_imported=var_4,
        records=var_3,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.records_imported == -1
    var_6 = var_5.__eq__(other=var_5)
    assert var_6 is True
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = -3895
    assert var_11 == -3895
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_9,
        records_read=var_11,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert isinstance(var_12.source_path, csv_importer_.CsvImportResult)
    assert var_12.records_read == -3895
    assert var_12.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_12.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_13 = "#Y1"
    assert var_13 == "#Y1"
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_9,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "#Y1"
    assert var_14.target_path == "#Y1"
    assert var_14.records_imported == 850
    assert var_14.records is None
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_19 = lambda *args, **kwargs: False
    var_20 = -1
    assert var_20 == -1
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_19,
        records_read=var_19,
        records_imported=var_20,
        records=var_19,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.records_imported == -1
    var_21.__eq__(other=complex(1460.5485, 1802.0))
    var_18.__eq__(other=var_19)
    var_24 = "data-property-type"
    assert var_24 == "data-property-type"
    var_25 = -474
    assert var_25 == -474
    var_26 = csv_importer_.CsvImportResult
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=-1785.72,
        records_read=var_25,
        records_imported=None,
        records=var_26,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.source_path == "data-property-type"
    assert var_27.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_27.records_read == -474
    assert var_27.records_imported is None
    var_27.__eq__(other=var_26)
    var_29 = lambda *args, **kwargs: False
    var_30 = -1
    assert var_30 == -1
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=var_29,
        records_read=var_29,
        records_imported=var_30,
        records=var_29,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.records_imported == -1
    var_32 = "data-property-type"
    assert var_32 == "data-property-type"
    var_33 = -474
    assert var_33 == -474
    var_34 = csv_importer_.CsvImportResult
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=-1785.72,
        records_read=var_33,
        records_imported=None,
        records=var_34,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert var_35.source_path == "data-property-type"
    assert var_35.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_35.records_read == -474
    assert var_35.records_imported is None
    var_36 = "data-property-type"
    assert var_36 == "data-property-type"
    var_37 = -474
    assert var_37 == -474
    var_38 = csv_importer_.CsvImportResult
    var_39 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=-1785.72,
        records_read=var_37,
        records_imported=None,
        records=var_38,
    )
    assert isinstance(var_39, csv_importer_.CsvImportResult)
    assert var_39.source_path == "data-property-type"
    assert var_39.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_39.records_read == -474
    assert var_39.records_imported is None
    var_40 = -3895
    assert var_40 == -3895
    var_41 = csv_importer_.CsvImportResult(
        source_path=var_39,
        target_path=var_38,
        records_read=var_40,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_41, csv_importer_.CsvImportResult)
    assert isinstance(var_41.source_path, csv_importer_.CsvImportResult)
    assert var_41.records_read == -3895
    assert var_41.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_41.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_42 = "data-property-type"
    assert var_42 == "data-property-type"
    var_43 = -474
    assert var_43 == -474
    var_44 = csv_importer_.CsvImportResult
    var_45 = csv_importer_.CsvImportResult(
        source_path=var_42,
        target_path=-1785.72,
        records_read=var_43,
        records_imported=None,
        records=var_44,
    )
    assert isinstance(var_45, csv_importer_.CsvImportResult)
    assert var_45.source_path == "data-property-type"
    assert var_45.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_45.records_read == -474
    assert var_45.records_imported is None
    var_46 = lambda *args, **kwargs: False
    var_47 = -1
    assert var_47 == -1
    var_48 = csv_importer_.CsvImportResult(
        source_path=var_46,
        target_path=var_46,
        records_read=var_46,
        records_imported=var_47,
        records=var_46,
    )
    assert isinstance(var_48, csv_importer_.CsvImportResult)
    assert var_48.records_imported == -1
    var_48.__eq__(other=complex(1460.5485, 1802.0))
    csv_importer_.format_imported_records_table(records=var_9)


def test_169():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = lambda *args, **kwargs: False
    var_21 = -1
    assert var_21 == -1
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_20,
        records_read=var_20,
        records_imported=var_21,
        records=var_20,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.records_imported == -1
    var_22.__eq__(other=complex(1460.5485, 1802.0))
    var_24 = lambda *args, **kwargs: False
    var_25 = -1
    assert var_25 == -1
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_24,
        records_read=var_24,
        records_imported=var_25,
        records=var_24,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.records_imported == -1
    var_27 = var_26.__eq__(other=var_26)
    assert var_27 is True
    var_28 = "<E--reliability"
    assert var_28 == "<E--reliability"
    var_29 = dict
    var_30 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_28,
        records_read="Gs$r",
        records_imported=var_29,
        records=[],
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_30.target_path == "<E--reliability"
    assert var_30.records_read == "Gs$r"
    assert var_30.records == []
    var_31 = "-dCEw~"
    assert var_31 == "-dCEw~"
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=var_31,
        records_read=var_31,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_31,
    )
    assert var_32 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_33 = "data-property-type"
    assert var_33 == "data-property-type"
    var_34 = -474
    assert var_34 == -474
    var_35 = csv_importer_.CsvImportResult
    var_36 = csv_importer_.CsvImportResult(
        source_path=var_33,
        target_path=-1785.72,
        records_read=var_34,
        records_imported=None,
        records=var_35,
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert var_36.source_path == "data-property-type"
    assert var_36.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_36.records_read == -474
    assert var_36.records_imported is None
    var_36.__eq__(other=var_35)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_2, optional_columns=True)


def test_170():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = -3895
    assert var_11 == -3895
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_9,
        records_read=var_11,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert isinstance(var_12.source_path, csv_importer_.CsvImportResult)
    assert var_12.records_read == -3895
    assert var_12.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_12.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = lambda *args, **kwargs: False
    var_18 = -1
    assert var_18 == -1
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_17,
        records_imported=var_18,
        records=var_17,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.records_imported == -1
    var_19.__eq__(other=complex(1460.5485, 1802.0))
    var_16.__eq__(other=var_17)
    var_22 = "-dCEw~"
    assert var_22 == "-dCEw~"
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=var_22,
        records_read=var_22,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_22,
    )
    assert var_23 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_24 = lambda *args, **kwargs: False
    var_25 = -1
    assert var_25 == -1
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_24,
        records_read=var_24,
        records_imported=var_25,
        records=var_24,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.records_imported == -1
    var_27 = var_26.__eq__(other=var_26)
    assert var_27 is True
    var_28 = "data-property-type"
    assert var_28 == "data-property-type"
    var_29 = -474
    assert var_29 == -474
    var_30 = csv_importer_.CsvImportResult
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_28,
        target_path=-1785.72,
        records_read=var_29,
        records_imported=None,
        records=var_30,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.source_path == "data-property-type"
    assert var_31.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_31.records_read == -474
    assert var_31.records_imported is None
    var_31.__eq__(other=var_30)
    var_33 = "data-property-type"
    assert var_33 == "data-property-type"
    var_34 = -474
    assert var_34 == -474
    var_35 = csv_importer_.CsvImportResult
    var_36 = csv_importer_.CsvImportResult(
        source_path=var_33,
        target_path=-1785.72,
        records_read=var_34,
        records_imported=None,
        records=var_35,
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert var_36.source_path == "data-property-type"
    assert var_36.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_36.records_read == -474
    assert var_36.records_imported is None
    var_37 = -3895
    assert var_37 == -3895
    var_38 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=var_35,
        records_read=var_37,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_38, csv_importer_.CsvImportResult)
    assert isinstance(var_38.source_path, csv_importer_.CsvImportResult)
    assert var_38.records_read == -3895
    assert var_38.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_38.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_39 = "#Y1"
    assert var_39 == "#Y1"
    var_40 = csv_importer_.CsvImportResult(
        source_path=var_39,
        target_path=var_39,
        records_read=var_35,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_40, csv_importer_.CsvImportResult)
    assert var_40.source_path == "#Y1"
    assert var_40.target_path == "#Y1"
    assert var_40.records_imported == 850
    assert var_40.records is None
    var_41 = "data-property-type"
    assert var_41 == "data-property-type"
    var_42 = -474
    assert var_42 == -474
    var_43 = csv_importer_.CsvImportResult
    var_44 = csv_importer_.CsvImportResult(
        source_path=var_41,
        target_path=-1785.72,
        records_read=var_42,
        records_imported=None,
        records=var_43,
    )
    assert isinstance(var_44, csv_importer_.CsvImportResult)
    assert var_44.source_path == "data-property-type"
    assert var_44.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_44.records_read == -474
    assert var_44.records_imported is None
    var_45 = lambda *args, **kwargs: False
    var_46 = -1
    assert var_46 == -1
    var_47 = csv_importer_.CsvImportResult(
        source_path=var_45,
        target_path=var_45,
        records_read=var_45,
        records_imported=var_46,
        records=var_45,
    )
    assert isinstance(var_47, csv_importer_.CsvImportResult)
    assert var_47.records_imported == -1
    var_47.__eq__(other=complex(1460.5485, 1802.0))
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(
            fieldnames="Expected a RetryOutcome instance.,Collection time (e.g. '09:30' or '9:30 AM')."
        )


def test_171():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = -3895
    assert var_7 == -3895
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_5,
        records_read=var_7,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert isinstance(var_8.source_path, csv_importer_.CsvImportResult)
    assert var_8.records_read == -3895
    assert var_8.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_8.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_9 = "#Y1"
    assert var_9 == "#Y1"
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_5,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "#Y1"
    assert var_10.target_path == "#Y1"
    assert var_10.records_imported == 850
    assert var_10.records is None
    var_11 = "data-property-type"
    assert var_11 == "data-property-type"
    var_12 = -474
    assert var_12 == -474
    var_13 = csv_importer_.CsvImportResult
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=-1785.72,
        records_read=var_12,
        records_imported=None,
        records=var_13,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "data-property-type"
    assert var_14.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_14.records_read == -474
    assert var_14.records_imported is None
    var_14.__eq__(other=var_13)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path={'lSC"%u\tY*\x0b', False})


def test_172():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "-dCEw~"
    assert var_8 == "-dCEw~"
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_8,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_8,
    )
    assert var_9 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_13 = "<E--reliability"
    assert var_13 == "<E--reliability"
    var_14 = dict
    var_15 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_13,
        records_read="Gs$r",
        records_imported=var_14,
        records=[],
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_15.target_path == "<E--reliability"
    assert var_15.records_read == "Gs$r"
    assert var_15.records == []
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_19.__eq__(other=var_18)
    var_21 = "data-property-type"
    assert var_21 == "data-property-type"
    var_22 = -474
    assert var_22 == -474
    var_23 = csv_importer_.CsvImportResult
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=-1785.72,
        records_read=var_22,
        records_imported=None,
        records=var_23,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "data-property-type"
    assert var_24.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_24.records_read == -474
    assert var_24.records_imported is None
    var_25 = lambda *args, **kwargs: False
    var_26 = -1
    assert var_26 == -1
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=var_25,
        records_read=var_25,
        records_imported=var_26,
        records=var_25,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.records_imported == -1
    var_28 = var_27.__eq__(other=var_27)
    assert var_28 is True
    var_27.__eq__(other=complex(1317.5090718, 3840.973598))


def test_173():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "-dCEw~"
    assert var_3 == "-dCEw~"
    var_4 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_3,
        records_read=var_3,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_3,
    )
    assert var_4 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_5 = "data-property-type"
    assert var_5 == "data-property-type"
    var_6 = -474
    assert var_6 == -474
    var_7 = csv_importer_.CsvImportResult
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=-1785.72,
        records_read=var_6,
        records_imported=None,
        records=var_7,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert var_8.source_path == "data-property-type"
    assert var_8.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_8.records_read == -474
    assert var_8.records_imported is None
    var_9 = lambda *args, **kwargs: False
    var_10 = -1
    assert var_10 == -1
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_9,
        records_imported=var_10,
        records=var_9,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.records_imported == -1
    var_11.__eq__(other=complex(1460.5485, 1802.0))
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = -3895
    assert var_17 == -3895
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_15,
        records_read=var_17,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert isinstance(var_18.source_path, csv_importer_.CsvImportResult)
    assert var_18.records_read == -3895
    assert var_18.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_18.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_19 = "data-property-type"
    assert var_19 == "data-property-type"
    var_20 = -474
    assert var_20 == -474
    var_21 = csv_importer_.CsvImportResult
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=-1785.72,
        records_read=var_20,
        records_imported=None,
        records=var_21,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.source_path == "data-property-type"
    assert var_22.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_22.records_read == -474
    assert var_22.records_imported is None
    var_23 = lambda *args, **kwargs: False
    var_24 = -1
    assert var_24 == -1
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_23,
        records_read=var_23,
        records_imported=var_24,
        records=var_23,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.records_imported == -1
    var_26 = "data-property-type"
    assert var_26 == "data-property-type"
    var_27 = -474
    assert var_27 == -474
    var_28 = csv_importer_.CsvImportResult
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=-1785.72,
        records_read=var_27,
        records_imported=None,
        records=var_28,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.source_path == "data-property-type"
    assert var_29.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_29.records_read == -474
    assert var_29.records_imported is None
    var_30 = -3895
    assert var_30 == -3895
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=var_28,
        records_read=var_30,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert isinstance(var_31.source_path, csv_importer_.CsvImportResult)
    assert var_31.records_read == -3895
    assert var_31.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_31.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_32 = "#Y1"
    assert var_32 == "#Y1"
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_32,
        target_path=var_32,
        records_read=var_28,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.source_path == "#Y1"
    assert var_33.target_path == "#Y1"
    assert var_33.records_imported == 850
    assert var_33.records is None
    var_34 = "data-property-type"
    assert var_34 == "data-property-type"
    var_35 = -474
    assert var_35 == -474
    var_36 = csv_importer_.CsvImportResult
    var_37 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=-1785.72,
        records_read=var_35,
        records_imported=None,
        records=var_36,
    )
    assert isinstance(var_37, csv_importer_.CsvImportResult)
    assert var_37.source_path == "data-property-type"
    assert var_37.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_37.records_read == -474
    assert var_37.records_imported is None
    var_38 = lambda *args, **kwargs: False
    var_39 = -1
    assert var_39 == -1
    var_40 = csv_importer_.CsvImportResult(
        source_path=var_38,
        target_path=var_38,
        records_read=var_38,
        records_imported=var_39,
        records=var_38,
    )
    assert isinstance(var_40, csv_importer_.CsvImportResult)
    assert var_40.records_imported == -1
    var_40.__eq__(other=complex(1460.5485, 1802.0))
    var_37.__eq__(other=var_38)
    var_43 = lambda *args, **kwargs: False
    var_44 = -1
    assert var_44 == -1
    var_45 = csv_importer_.CsvImportResult(
        source_path=var_43,
        target_path=var_43,
        records_read=var_43,
        records_imported=var_44,
        records=var_43,
    )
    assert isinstance(var_45, csv_importer_.CsvImportResult)
    assert var_45.records_imported == -1
    var_46 = var_45.__eq__(other=var_45)
    assert var_46 is True
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_17)


def test_174():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path={}, required_columns=1)


def test_175():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = -3895
    assert var_8 == -3895
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_6,
        records_read=var_8,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert isinstance(var_9.source_path, csv_importer_.CsvImportResult)
    assert var_9.records_read == -3895
    assert var_9.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_9.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_10 = "#Y1"
    assert var_10 == "#Y1"
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_6,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "#Y1"
    assert var_11.target_path == "#Y1"
    assert var_11.records_imported == 850
    assert var_11.records is None
    var_12 = lambda *args, **kwargs: False
    var_13 = -1
    assert var_13 == -1
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_12,
        records_imported=var_13,
        records=var_12,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.records_imported == -1
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_19 = var_18.__eq__(other=var_17)
    var_20 = "data-property-type"
    assert var_20 == "data-property-type"
    var_21 = -474
    assert var_21 == -474
    var_22 = csv_importer_.CsvImportResult
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=-1785.72,
        records_read=var_21,
        records_imported=None,
        records=var_22,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "data-property-type"
    assert var_23.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_23.records_read == -474
    assert var_23.records_imported is None
    var_24 = lambda *args, **kwargs: False
    var_25 = -1
    assert var_25 == -1
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_24,
        records_read=var_24,
        records_imported=var_25,
        records=var_24,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.records_imported == -1
    var_26.__eq__(other=complex(1460.5485, 1802.0))
    var_28 = "data-property-type"
    assert var_28 == "data-property-type"
    var_29 = -474
    assert var_29 == -474
    var_30 = csv_importer_.CsvImportResult
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_28,
        target_path=-1785.72,
        records_read=var_29,
        records_imported=None,
        records=var_30,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.source_path == "data-property-type"
    assert var_31.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_31.records_read == -474
    assert var_31.records_imported is None
    var_32 = -3895
    assert var_32 == -3895
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=var_30,
        records_read=var_32,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert isinstance(var_33.source_path, csv_importer_.CsvImportResult)
    assert var_33.records_read == -3895
    assert var_33.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_33.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_34 = "<E--reliability"
    assert var_34 == "<E--reliability"
    var_35 = dict
    var_36 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_34,
        records_read="Gs$r",
        records_imported=var_35,
        records=[],
    )
    assert isinstance(var_36, csv_importer_.CsvImportResult)
    assert var_36.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_36.target_path == "<E--reliability"
    assert var_36.records_read == "Gs$r"
    assert var_36.records == []
    var_37 = lambda *args, **kwargs: False
    var_38 = -1
    assert var_38 == -1
    var_39 = csv_importer_.CsvImportResult(
        source_path=var_37,
        target_path=var_37,
        records_read=var_37,
        records_imported=var_38,
        records=var_37,
    )
    assert isinstance(var_39, csv_importer_.CsvImportResult)
    assert var_39.records_imported == -1
    var_40 = var_39.__eq__(other=var_39)
    assert var_40 is True
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_19)


@pytest.mark.xfail(strict=True)
def test_176():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = -3895
    assert var_10 == -3895
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_8,
        records_read=var_10,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert isinstance(var_11.source_path, csv_importer_.CsvImportResult)
    assert var_11.records_read == -3895
    assert var_11.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_11.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_12 = "#Y1"
    assert var_12 == "#Y1"
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_8,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == "#Y1"
    assert var_13.target_path == "#Y1"
    assert var_13.records_imported == 850
    assert var_13.records is None
    var_14 = "-dCEw~"
    assert var_14 == "-dCEw~"
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_14,
        records_read=var_14,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_14,
    )
    assert var_15 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    csv_importer_.check_required_columns(fieldnames=var_2)


def test_177():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = "-dCEw~"
    assert var_9 == "-dCEw~"
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_9,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_9,
    )
    assert var_10 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_2)


@pytest.mark.xfail(strict=True)
def test_178():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = "data-property-type"
    assert var_4 == "data-property-type"
    var_5 = -474
    assert var_5 == -474
    var_6 = csv_importer_.CsvImportResult
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=-1785.72,
        records_read=var_5,
        records_imported=None,
        records=var_6,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "data-property-type"
    assert var_7.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_7.records_read == -474
    assert var_7.records_imported is None
    var_8 = lambda *args, **kwargs: False
    var_9 = -1
    assert var_9 == -1
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_8,
        records_imported=var_9,
        records=var_8,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.records_imported == -1
    var_10.__eq__(other=complex(1460.5485, 1802.0))
    var_7.__eq__(other=var_8)
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = -3895
    assert var_20 == -3895
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_18,
        records_read=var_20,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert isinstance(var_21.source_path, csv_importer_.CsvImportResult)
    assert var_21.records_read == -3895
    assert var_21.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_21.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_22 = "#Y1"
    assert var_22 == "#Y1"
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=var_22,
        records_read=var_18,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "#Y1"
    assert var_23.target_path == "#Y1"
    assert var_23.records_imported == 850
    assert var_23.records is None
    csv_importer_.check_required_columns(fieldnames=var_1)


def test_179():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "-dCEw~"
    assert var_8 == "-dCEw~"
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_8,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_8,
    )
    assert var_9 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = lambda *args, **kwargs: False
    var_18 = -1
    assert var_18 == -1
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_17,
        records_imported=var_18,
        records=var_17,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.records_imported == -1
    var_20 = var_19.__eq__(other=var_19)
    assert var_20 is True
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=b"\x00<")


@pytest.mark.xfail(strict=True)
def test_180():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_3.__eq__(other=var_2)
    var_5 = "data-property-type"
    assert var_5 == "data-property-type"
    var_6 = -474
    assert var_6 == -474
    var_7 = csv_importer_.CsvImportResult
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=-1785.72,
        records_read=var_6,
        records_imported=None,
        records=var_7,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert var_8.source_path == "data-property-type"
    assert var_8.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_8.records_read == -474
    assert var_8.records_imported is None
    var_9 = -3895
    assert var_9 == -3895
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_7,
        records_read=var_9,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert isinstance(var_10.source_path, csv_importer_.CsvImportResult)
    assert var_10.records_read == -3895
    assert var_10.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_10.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_11 = "data-property-type"
    assert var_11 == "data-property-type"
    var_12 = -474
    assert var_12 == -474
    var_13 = csv_importer_.CsvImportResult
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=-1785.72,
        records_read=var_12,
        records_imported=None,
        records=var_13,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "data-property-type"
    assert var_14.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_14.records_read == -474
    assert var_14.records_imported is None
    var_15 = lambda *args, **kwargs: False
    var_16 = -1
    assert var_16 == -1
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_15,
        records_read=var_15,
        records_imported=var_16,
        records=var_15,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.records_imported == -1
    var_17.__eq__(other=complex(1460.5485, 1802.0))
    var_14.__eq__(other=var_15)
    var_20 = "data-property-type"
    assert var_20 == "data-property-type"
    var_21 = -474
    assert var_21 == -474
    var_22 = csv_importer_.CsvImportResult
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=-1785.72,
        records_read=var_21,
        records_imported=None,
        records=var_22,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == "data-property-type"
    assert var_23.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_23.records_read == -474
    assert var_23.records_imported is None
    var_24 = -3895
    assert var_24 == -3895
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_22,
        records_read=var_24,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert isinstance(var_25.source_path, csv_importer_.CsvImportResult)
    assert var_25.records_read == -3895
    assert var_25.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_25.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_26 = "#Y1"
    assert var_26 == "#Y1"
    var_27 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=var_26,
        records_read=var_22,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_27, csv_importer_.CsvImportResult)
    assert var_27.source_path == "#Y1"
    assert var_27.target_path == "#Y1"
    assert var_27.records_imported == 850
    assert var_27.records is None
    var_28 = "<E--reliability"
    assert var_28 == "<E--reliability"
    var_29 = dict
    var_30 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_28,
        records_read="Gs$r",
        records_imported=var_29,
        records=[],
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_30.target_path == "<E--reliability"
    assert var_30.records_read == "Gs$r"
    assert var_30.records == []
    var_31 = "-dCEw~"
    assert var_31 == "-dCEw~"
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=var_31,
        records_read=var_31,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_31,
    )
    assert var_32 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_33 = lambda *args, **kwargs: False
    var_34 = -1
    assert var_34 == -1
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_33,
        target_path=var_33,
        records_read=var_33,
        records_imported=var_34,
        records=var_33,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert var_35.records_imported == -1
    var_36 = var_35.__eq__(other=var_35)
    assert var_36 is True
    csv_importer_.format_imported_records_table(records=var_15)


def test_181():
    csv_importer_.validate_csv_upload
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=None)


def test_182():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = -3895
    assert var_7 == -3895
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_5,
        records_read=var_7,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert isinstance(var_8.source_path, csv_importer_.CsvImportResult)
    assert var_8.records_read == -3895
    assert var_8.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_8.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_9 = "#Y1"
    assert var_9 == "#Y1"
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_5,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "#Y1"
    assert var_10.target_path == "#Y1"
    assert var_10.records_imported == 850
    assert var_10.records is None
    var_8.__eq__(other=None)
    var_12 = "data-property-type"
    assert var_12 == "data-property-type"
    var_13 = -474
    assert var_13 == -474
    var_14 = csv_importer_.CsvImportResult
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=-1785.72,
        records_read=var_13,
        records_imported=None,
        records=var_14,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "data-property-type"
    assert var_15.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_15.records_read == -474
    assert var_15.records_imported is None
    var_16 = -3895
    assert var_16 == -3895
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_14,
        records_read=var_16,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert isinstance(var_17.source_path, csv_importer_.CsvImportResult)
    assert var_17.records_read == -3895
    assert var_17.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_17.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_18 = "data-property-type"
    assert var_18 == "data-property-type"
    var_19 = -474
    assert var_19 == -474
    var_20 = csv_importer_.CsvImportResult
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=-1785.72,
        records_read=var_19,
        records_imported=None,
        records=var_20,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.source_path == "data-property-type"
    assert var_21.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_21.records_read == -474
    assert var_21.records_imported is None
    var_22 = -3895
    assert var_22 == -3895
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=var_20,
        records_read=var_22,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert isinstance(var_23.source_path, csv_importer_.CsvImportResult)
    assert var_23.records_read == -3895
    assert var_23.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_23.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_24 = "#Y1"
    assert var_24 == "#Y1"
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_24,
        records_read=var_20,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_25, csv_importer_.CsvImportResult)
    assert var_25.source_path == "#Y1"
    assert var_25.target_path == "#Y1"
    assert var_25.records_imported == 850
    assert var_25.records is None
    var_26 = lambda *args, **kwargs: False
    var_27 = -1
    assert var_27 == -1
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=var_26,
        records_read=var_26,
        records_imported=var_27,
        records=var_26,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.records_imported == -1
    var_29 = "-dCEw~"
    assert var_29 == "-dCEw~"
    var_30 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=var_29,
        records_read=var_29,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_29,
    )
    assert var_30 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_31 = "data-property-type"
    assert var_31 == "data-property-type"
    var_32 = -474
    assert var_32 == -474
    var_33 = csv_importer_.CsvImportResult
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=-1785.72,
        records_read=var_32,
        records_imported=None,
        records=var_33,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert var_34.source_path == "data-property-type"
    assert var_34.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_34.records_read == -474
    assert var_34.records_imported is None
    var_34.__eq__(other=var_33)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_26)


def test_183():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_3.__eq__(other=var_2)
    var_5 = "<E--reliability"
    assert var_5 == "<E--reliability"
    var_6 = dict
    var_7 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_5,
        records_read="Gs$r",
        records_imported=var_6,
        records=[],
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_7.target_path == "<E--reliability"
    assert var_7.records_read == "Gs$r"
    assert var_7.records == []
    var_3.__eq__(other=-1310)


@pytest.mark.xfail(strict=True)
def test_184():
    csv_importer_.import_csv_file(
        file_path="leeds4  - Bedrooms Found   : ", optional_columns=False
    )


def test_185():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = lambda *args, **kwargs: False
    var_7 = -1
    assert var_7 == -1
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_6,
        records_imported=var_7,
        records=var_6,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert var_8.records_imported == -1
    var_9 = var_8.__eq__(other=var_8)
    assert var_9 is True
    var_10 = "data-property-type"
    assert var_10 == "data-property-type"
    var_11 = -474
    assert var_11 == -474
    var_12 = csv_importer_.CsvImportResult
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=-1785.72,
        records_read=var_11,
        records_imported=None,
        records=var_12,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == "data-property-type"
    assert var_13.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_13.records_read == -474
    assert var_13.records_imported is None
    var_14 = lambda *args, **kwargs: False
    var_15 = -1
    assert var_15 == -1
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_14,
        records_read=var_14,
        records_imported=var_15,
        records=var_14,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.records_imported == -1
    var_16.__eq__(other=complex(1460.5485, 1802.0))
    var_18 = "data-property-type"
    assert var_18 == "data-property-type"
    var_19 = -474
    assert var_19 == -474
    var_20 = csv_importer_.CsvImportResult
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=-1785.72,
        records_read=var_19,
        records_imported=None,
        records=var_20,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.source_path == "data-property-type"
    assert var_21.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_21.records_read == -474
    assert var_21.records_imported is None
    var_21.__eq__(other=var_20)
    var_23 = "data-property-type"
    assert var_23 == "data-property-type"
    var_24 = -474
    assert var_24 == -474
    var_25 = csv_importer_.CsvImportResult
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=-1785.72,
        records_read=var_24,
        records_imported=None,
        records=var_25,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == "data-property-type"
    assert var_26.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_26.records_read == -474
    assert var_26.records_imported is None
    var_27 = "<E--reliability"
    assert var_27 == "<E--reliability"
    var_28 = dict
    var_29 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_27,
        records_read="Gs$r",
        records_imported=var_28,
        records=[],
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_29.target_path == "<E--reliability"
    assert var_29.records_read == "Gs$r"
    assert var_29.records == []
    var_30 = "data-property-type"
    assert var_30 == "data-property-type"
    var_31 = -474
    assert var_31 == -474
    var_32 = csv_importer_.CsvImportResult
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=-1785.72,
        records_read=var_31,
        records_imported=None,
        records=var_32,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.source_path == "data-property-type"
    assert var_33.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_33.records_read == -474
    assert var_33.records_imported is None
    var_34 = -3895
    assert var_34 == -3895
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_33,
        target_path=var_32,
        records_read=var_34,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert isinstance(var_35.source_path, csv_importer_.CsvImportResult)
    assert var_35.records_read == -3895
    assert var_35.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_35.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_36 = "#Y1"
    assert var_36 == "#Y1"
    var_37 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=var_36,
        records_read=var_32,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_37, csv_importer_.CsvImportResult)
    assert var_37.source_path == "#Y1"
    assert var_37.target_path == "#Y1"
    assert var_37.records_imported == 850
    assert var_37.records is None
    var_38 = "-dCEw~"
    assert var_38 == "-dCEw~"
    var_39 = csv_importer_.CsvImportResult(
        source_path=var_38,
        target_path=var_38,
        records_read=var_38,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_38,
    )
    assert var_39 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_40 = "data-property-type"
    assert var_40 == "data-property-type"
    var_41 = -474
    assert var_41 == -474
    var_42 = csv_importer_.CsvImportResult
    var_43 = csv_importer_.CsvImportResult(
        source_path=var_40,
        target_path=-1785.72,
        records_read=var_41,
        records_imported=None,
        records=var_42,
    )
    assert isinstance(var_43, csv_importer_.CsvImportResult)
    assert var_43.source_path == "data-property-type"
    assert var_43.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_43.records_read == -474
    assert var_43.records_imported is None
    var_44 = lambda *args, **kwargs: False
    var_45 = -1
    assert var_45 == -1
    var_46 = csv_importer_.CsvImportResult(
        source_path=var_44,
        target_path=var_44,
        records_read=var_44,
        records_imported=var_45,
        records=var_44,
    )
    assert isinstance(var_46, csv_importer_.CsvImportResult)
    assert var_46.records_imported == -1
    var_46.__eq__(other=complex(1460.5485, 1802.0))
    var_43.__eq__(other=var_44)
    var_49 = lambda *args, **kwargs: False
    var_50 = -1
    assert var_50 == -1
    var_51 = csv_importer_.CsvImportResult(
        source_path=var_49,
        target_path=var_49,
        records_read=var_49,
        records_imported=var_50,
        records=var_49,
    )
    assert isinstance(var_51, csv_importer_.CsvImportResult)
    assert var_51.records_imported == -1
    var_29.__eq__(other=var_20)


def test_186():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_3.__eq__(other=var_2)
    var_5 = "-dCEw~"
    assert var_5 == "-dCEw~"
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=var_5,
        records_read=var_5,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_5,
    )
    assert var_6 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_7 = lambda *args, **kwargs: False
    var_8 = -1
    assert var_8 == -1
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_7,
        records_read=var_7,
        records_imported=var_8,
        records=var_7,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.records_imported == -1
    var_10 = var_9.__eq__(other=var_9)
    assert var_10 is True
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=var_2)


@pytest.mark.xfail(strict=True)
def test_187():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_3.__eq__(other=var_4)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = -3895
    assert var_13 == -3895
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_11,
        records_read=var_13,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert isinstance(var_14.source_path, csv_importer_.CsvImportResult)
    assert var_14.records_read == -3895
    assert var_14.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_14.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_15 = "#Y1"
    assert var_15 == "#Y1"
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_15,
        records_read=var_11,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "#Y1"
    assert var_16.target_path == "#Y1"
    assert var_16.records_imported == 850
    assert var_16.records is None
    var_17 = "<E--reliability"
    assert var_17 == "<E--reliability"
    var_18 = dict
    var_19 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_17,
        records_read="Gs$r",
        records_imported=var_18,
        records=[],
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_19.target_path == "<E--reliability"
    assert var_19.records_read == "Gs$r"
    assert var_19.records == []
    var_20 = "-dCEw~"
    assert var_20 == "-dCEw~"
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_20,
        records_read=var_20,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_20,
    )
    assert var_21 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_22 = lambda *args, **kwargs: False
    var_23 = -1
    assert var_23 == -1
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_22,
        target_path=var_22,
        records_read=var_22,
        records_imported=var_23,
        records=var_22,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.records_imported == -1
    var_25 = csv_importer_.format_imported_records_table(records=set())
    assert var_25 == "No property records found in CSV file."
    var_26 = lambda *args, **kwargs: False
    var_27 = -1
    assert var_27 == -1
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_26,
        target_path=var_26,
        records_read=var_26,
        records_imported=var_27,
        records=var_26,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.records_imported == -1
    var_29 = var_28.__eq__(other=var_28)
    assert var_29 is True
    var_30 = "data-property-type"
    assert var_30 == "data-property-type"
    var_31 = -474
    assert var_31 == -474
    var_32 = csv_importer_.CsvImportResult
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=-1785.72,
        records_read=var_31,
        records_imported=None,
        records=var_32,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.source_path == "data-property-type"
    assert var_33.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_33.records_read == -474
    assert var_33.records_imported is None
    var_34 = -3895
    assert var_34 == -3895
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_33,
        target_path=var_32,
        records_read=var_34,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert isinstance(var_35.source_path, csv_importer_.CsvImportResult)
    assert var_35.records_read == -3895
    assert var_35.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_35.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_36 = "data-property-type"
    assert var_36 == "data-property-type"
    var_37 = -474
    assert var_37 == -474
    var_38 = csv_importer_.CsvImportResult
    var_39 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=-1785.72,
        records_read=var_37,
        records_imported=None,
        records=var_38,
    )
    assert isinstance(var_39, csv_importer_.CsvImportResult)
    assert var_39.source_path == "data-property-type"
    assert var_39.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_39.records_read == -474
    assert var_39.records_imported is None
    var_40 = "data-property-type"
    assert var_40 == "data-property-type"
    var_41 = -474
    assert var_41 == -474
    var_42 = csv_importer_.CsvImportResult
    var_43 = csv_importer_.CsvImportResult(
        source_path=var_40,
        target_path=-1785.72,
        records_read=var_41,
        records_imported=None,
        records=var_42,
    )
    assert isinstance(var_43, csv_importer_.CsvImportResult)
    assert var_43.source_path == "data-property-type"
    assert var_43.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_43.records_read == -474
    assert var_43.records_imported is None
    var_44 = -3895
    assert var_44 == -3895
    var_45 = csv_importer_.CsvImportResult(
        source_path=var_43,
        target_path=var_42,
        records_read=var_44,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_45, csv_importer_.CsvImportResult)
    assert isinstance(var_45.source_path, csv_importer_.CsvImportResult)
    assert var_45.records_read == -3895
    assert var_45.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_45.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_46 = "#Y1"
    assert var_46 == "#Y1"
    var_47 = csv_importer_.CsvImportResult(
        source_path=var_46,
        target_path=var_46,
        records_read=var_42,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_47, csv_importer_.CsvImportResult)
    assert var_47.source_path == "#Y1"
    assert var_47.target_path == "#Y1"
    assert var_47.records_imported == 850
    assert var_47.records is None
    var_45.__eq__(other=None)
    csv_importer_.import_csv_file(file_path=True, required_columns=var_26)


@pytest.mark.xfail(strict=True)
def test_188():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_6.__eq__(other=var_5)
    var_8 = csv_importer_.format_imported_records_table(records=set())
    assert var_8 == "No property records found in CSV file."
    var_9 = lambda *args, **kwargs: False
    var_10 = -1
    assert var_10 == -1
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=var_9,
        records_read=var_9,
        records_imported=var_10,
        records=var_9,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.records_imported == -1
    var_12 = var_11.__eq__(other=var_11)
    assert var_12 is True
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = lambda *args, **kwargs: False
    var_18 = -1
    assert var_18 == -1
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_17,
        records_imported=var_18,
        records=var_17,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.records_imported == -1
    var_19.__eq__(other=complex(1460.5485, 1802.0))
    var_21 = "-dCEw~"
    assert var_21 == "-dCEw~"
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=var_21,
        records_read=var_21,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_21,
    )
    assert var_22 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_23 = "data-property-type"
    assert var_23 == "data-property-type"
    var_24 = -474
    assert var_24 == -474
    var_25 = csv_importer_.CsvImportResult
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=-1785.72,
        records_read=var_24,
        records_imported=None,
        records=var_25,
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == "data-property-type"
    assert var_26.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_26.records_read == -474
    assert var_26.records_imported is None
    var_27 = "data-property-type"
    assert var_27 == "data-property-type"
    var_28 = -474
    assert var_28 == -474
    var_29 = csv_importer_.CsvImportResult
    var_30 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=-1785.72,
        records_read=var_28,
        records_imported=None,
        records=var_29,
    )
    assert isinstance(var_30, csv_importer_.CsvImportResult)
    assert var_30.source_path == "data-property-type"
    assert var_30.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_30.records_read == -474
    assert var_30.records_imported is None
    var_31 = -3895
    assert var_31 == -3895
    var_32 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=var_29,
        records_read=var_31,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_32, csv_importer_.CsvImportResult)
    assert isinstance(var_32.source_path, csv_importer_.CsvImportResult)
    assert var_32.records_read == -3895
    assert var_32.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_32.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_33 = "#Y1"
    assert var_33 == "#Y1"
    var_34 = csv_importer_.CsvImportResult(
        source_path=var_33,
        target_path=var_33,
        records_read=var_29,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_34, csv_importer_.CsvImportResult)
    assert var_34.source_path == "#Y1"
    assert var_34.target_path == "#Y1"
    assert var_34.records_imported == 850
    assert var_34.records is None
    var_32.__eq__(other=None)
    var_36 = "data-property-type"
    assert var_36 == "data-property-type"
    var_37 = -474
    assert var_37 == -474
    var_38 = csv_importer_.CsvImportResult
    var_39 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=-1785.72,
        records_read=var_37,
        records_imported=None,
        records=var_38,
    )
    assert isinstance(var_39, csv_importer_.CsvImportResult)
    assert var_39.source_path == "data-property-type"
    assert var_39.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_39.records_read == -474
    assert var_39.records_imported is None
    var_40 = -3895
    assert var_40 == -3895
    var_41 = csv_importer_.CsvImportResult(
        source_path=var_39,
        target_path=var_38,
        records_read=var_40,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_41, csv_importer_.CsvImportResult)
    assert isinstance(var_41.source_path, csv_importer_.CsvImportResult)
    assert var_41.records_read == -3895
    assert var_41.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_41.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_42 = "#Y1"
    assert var_42 == "#Y1"
    var_43 = csv_importer_.CsvImportResult(
        source_path=var_42,
        target_path=var_42,
        records_read=var_38,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_43, csv_importer_.CsvImportResult)
    assert var_43.source_path == "#Y1"
    assert var_43.target_path == "#Y1"
    assert var_43.records_imported == 850
    assert var_43.records is None
    csv_importer_.check_required_columns(fieldnames=344)


def test_189():
    var_0 = csv_importer_.format_imported_records_table(records=set())
    assert var_0 == "No property records found in CSV file."
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = "data-property-type"
    assert var_1 == "data-property-type"
    var_2 = -474
    assert var_2 == -474
    var_3 = csv_importer_.CsvImportResult
    var_4 = csv_importer_.CsvImportResult(
        source_path=var_1,
        target_path=-1785.72,
        records_read=var_2,
        records_imported=None,
        records=var_3,
    )
    assert isinstance(var_4, csv_importer_.CsvImportResult)
    assert var_4.source_path == "data-property-type"
    assert var_4.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_4.records_read == -474
    assert var_4.records_imported is None
    var_5 = -3895
    assert var_5 == -3895
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_3,
        records_read=var_5,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert isinstance(var_6.source_path, csv_importer_.CsvImportResult)
    assert var_6.records_read == -3895
    assert var_6.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_6.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_7 = "data-property-type"
    assert var_7 == "data-property-type"
    var_8 = -474
    assert var_8 == -474
    var_9 = csv_importer_.CsvImportResult
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=-1785.72,
        records_read=var_8,
        records_imported=None,
        records=var_9,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.source_path == "data-property-type"
    assert var_10.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_10.records_read == -474
    assert var_10.records_imported is None
    var_11 = -3895
    assert var_11 == -3895
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_9,
        records_read=var_11,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert isinstance(var_12.source_path, csv_importer_.CsvImportResult)
    assert var_12.records_read == -3895
    assert var_12.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_12.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_13 = "#Y1"
    assert var_13 == "#Y1"
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_9,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "#Y1"
    assert var_14.target_path == "#Y1"
    assert var_14.records_imported == 850
    assert var_14.records is None
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_19 = lambda *args, **kwargs: False
    var_20 = -1
    assert var_20 == -1
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_19,
        target_path=var_19,
        records_read=var_19,
        records_imported=var_20,
        records=var_19,
    )
    assert isinstance(var_21, csv_importer_.CsvImportResult)
    assert var_21.records_imported == -1
    var_21.__eq__(other=complex(1460.5485, 1802.0))
    var_18.__eq__(other=var_19)
    var_24 = "-dCEw~"
    assert var_24 == "-dCEw~"
    var_25 = csv_importer_.CsvImportResult(
        source_path=var_24,
        target_path=var_24,
        records_read=var_24,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_24,
    )
    assert var_25 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path=1674.63, optional_columns=var_15
        )


def test_190():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "data-property-type"
    assert var_6 == "data-property-type"
    var_7 = -474
    assert var_7 == -474
    var_8 = csv_importer_.CsvImportResult
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=-1785.72,
        records_read=var_7,
        records_imported=None,
        records=var_8,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "data-property-type"
    assert var_9.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_9.records_read == -474
    assert var_9.records_imported is None
    var_10 = "-dCEw~"
    assert var_10 == "-dCEw~"
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_10,
    )
    assert var_11 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_12 = "data-property-type"
    assert var_12 == "data-property-type"
    var_13 = -474
    assert var_13 == -474
    var_14 = csv_importer_.CsvImportResult
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=-1785.72,
        records_read=var_13,
        records_imported=None,
        records=var_14,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "data-property-type"
    assert var_15.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_15.records_read == -474
    assert var_15.records_imported is None
    var_16 = -3895
    assert var_16 == -3895
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_14,
        records_read=var_16,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert isinstance(var_17.source_path, csv_importer_.CsvImportResult)
    assert var_17.records_read == -3895
    assert var_17.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_17.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_18 = "#Y1"
    assert var_18 == "#Y1"
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_18,
        target_path=var_18,
        records_read=var_14,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "#Y1"
    assert var_19.target_path == "#Y1"
    assert var_19.records_imported == 850
    assert var_19.records is None
    var_20 = csv_importer_.format_imported_records_table(records=set())
    assert var_20 == "No property records found in CSV file."
    var_21 = "data-property-type"
    assert var_21 == "data-property-type"
    var_22 = -474
    assert var_22 == -474
    var_23 = csv_importer_.CsvImportResult
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=-1785.72,
        records_read=var_22,
        records_imported=None,
        records=var_23,
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == "data-property-type"
    assert var_24.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_24.records_read == -474
    assert var_24.records_imported is None
    var_24.__eq__(other=var_23)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_24)


def test_191():
    var_0 = "Collection Time      :  monday"
    assert var_0 == "Collection Time      :  monday"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = 1902
    assert var_1 == 1902
    var_2 = 4
    assert var_2 == 4
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path=complex(-2121.1718333, 1275.10818),
            optional_columns={
                1000.0,
                2,
                "--frequency.\n    Return raw collected property records for downstream data processing.\n    Loads from Data/properties.csv and optionally merges active reliable CSV sources.\n    ",
            },
        )


@pytest.mark.xfail(strict=True)
def test_192():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "-dCEw~"
    assert var_8 == "-dCEw~"
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_8,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_8,
    )
    assert var_9 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_10 = "data-property-type"
    assert var_10 == "data-property-type"
    var_11 = -474
    assert var_11 == -474
    var_12 = csv_importer_.CsvImportResult
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=-1785.72,
        records_read=var_11,
        records_imported=None,
        records=var_12,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert var_13.source_path == "data-property-type"
    assert var_13.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_13.records_read == -474
    assert var_13.records_imported is None
    var_14 = -3895
    assert var_14 == -3895
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_12,
        records_read=var_14,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert isinstance(var_15.source_path, csv_importer_.CsvImportResult)
    assert var_15.records_read == -3895
    assert var_15.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_15.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_16 = "#Y1"
    assert var_16 == "#Y1"
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_16,
        records_read=var_12,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "#Y1"
    assert var_17.target_path == "#Y1"
    assert var_17.records_imported == 850
    assert var_17.records is None
    var_15.__eq__(other=None)
    csv_importer_.check_required_columns(fieldnames=-935)


@pytest.mark.xfail(strict=True)
def test_193():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_5.__eq__(other=None)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = -3895
    assert var_13 == -3895
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_11,
        records_read=var_13,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert isinstance(var_14.source_path, csv_importer_.CsvImportResult)
    assert var_14.records_read == -3895
    assert var_14.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_14.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_15 = "data-property-type"
    assert var_15 == "data-property-type"
    var_16 = -474
    assert var_16 == -474
    var_17 = csv_importer_.CsvImportResult
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=-1785.72,
        records_read=var_16,
        records_imported=None,
        records=var_17,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.source_path == "data-property-type"
    assert var_18.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_18.records_read == -474
    assert var_18.records_imported is None
    var_18.__eq__(other=var_17)
    var_20 = "-dCEw~"
    assert var_20 == "-dCEw~"
    var_21 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_20,
        records_read=var_20,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_20,
    )
    assert var_21 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_22 = "<E--reliability"
    assert var_22 == "<E--reliability"
    var_23 = dict
    var_24 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_22,
        records_read="Gs$r",
        records_imported=var_23,
        records=[],
    )
    assert isinstance(var_24, csv_importer_.CsvImportResult)
    assert var_24.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_24.target_path == "<E--reliability"
    assert var_24.records_read == "Gs$r"
    assert var_24.records == []
    csv_importer_.check_required_columns(fieldnames=3, required_columns=99999)


def test_194():
    var_0 = "<E--reliability"
    assert var_0 == "<E--reliability"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = dict
    var_2 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_0,
        records_read="Gs$r",
        records_imported=var_1,
        records=[],
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_2.target_path == "<E--reliability"
    assert var_2.records_read == "Gs$r"
    assert var_2.records == []
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = lambda *args, **kwargs: False
    var_8 = -1
    assert var_8 == -1
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_7,
        target_path=var_7,
        records_read=var_7,
        records_imported=var_8,
        records=var_7,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.records_imported == -1
    var_10 = var_9.__eq__(other=var_9)
    assert var_10 is True
    var_11 = "data-property-type"
    assert var_11 == "data-property-type"
    var_12 = -474
    assert var_12 == -474
    var_13 = csv_importer_.CsvImportResult
    var_14 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=-1785.72,
        records_read=var_12,
        records_imported=None,
        records=var_13,
    )
    assert isinstance(var_14, csv_importer_.CsvImportResult)
    assert var_14.source_path == "data-property-type"
    assert var_14.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_14.records_read == -474
    assert var_14.records_imported is None
    var_15 = lambda *args, **kwargs: False
    var_16 = -1
    assert var_16 == -1
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_15,
        target_path=var_15,
        records_read=var_15,
        records_imported=var_16,
        records=var_15,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.records_imported == -1
    var_17.__eq__(other=complex(1460.5485, 1802.0))
    var_14.__eq__(other=var_15)
    var_20 = ":pERZ)P!|BQm\\%m:p,"
    assert var_20 == ":pERZ)P!|BQm\\%m:p,"
    var_21 = -1026
    assert var_21 == -1026
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path={"?8[|", "*"}, optional_columns=None
        )


def test_195():
    var_0 = csv_importer_.format_imported_records_table(records=set())
    assert var_0 == "No property records found in CSV file."
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=b"\xf0\xff\xbd\xd2Fz")


def test_196():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = lambda *args, **kwargs: False
    var_9 = -1
    assert var_9 == -1
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_8,
        records_imported=var_9,
        records=var_8,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert var_10.records_imported == -1
    var_11 = var_10.__eq__(other=var_10)
    assert var_11 is True
    var_12 = "data-property-type"
    assert var_12 == "data-property-type"
    var_13 = -474
    assert var_13 == -474
    var_14 = csv_importer_.CsvImportResult
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=-1785.72,
        records_read=var_13,
        records_imported=None,
        records=var_14,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "data-property-type"
    assert var_15.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_15.records_read == -474
    assert var_15.records_imported is None
    var_16 = lambda *args, **kwargs: False
    var_17 = -1
    assert var_17 == -1
    var_18 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=var_16,
        records_read=var_16,
        records_imported=var_17,
        records=var_16,
    )
    assert isinstance(var_18, csv_importer_.CsvImportResult)
    assert var_18.records_imported == -1
    var_18.__eq__(other=complex(1460.5485, 1802.0))
    var_20 = "<E--reliability"
    assert var_20 == "<E--reliability"
    var_21 = dict
    var_22 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_20,
        records_read="Gs$r",
        records_imported=var_21,
        records=[],
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_22.target_path == "<E--reliability"
    assert var_22.records_read == "Gs$r"
    assert var_22.records == []
    var_23 = "-dCEw~"
    assert var_23 == "-dCEw~"
    var_24 = csv_importer_.CsvImportResult(
        source_path=var_23,
        target_path=var_23,
        records_read=var_23,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_23,
    )
    assert var_24 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_25 = "data-property-type"
    assert var_25 == "data-property-type"
    var_26 = -474
    assert var_26 == -474
    var_27 = csv_importer_.CsvImportResult
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=-1785.72,
        records_read=var_26,
        records_imported=None,
        records=var_27,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.source_path == "data-property-type"
    assert var_28.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_28.records_read == -474
    assert var_28.records_imported is None
    var_29 = lambda *args, **kwargs: False
    var_30 = -1
    assert var_30 == -1
    var_31 = csv_importer_.CsvImportResult(
        source_path=var_29,
        target_path=var_29,
        records_read=var_29,
        records_imported=var_30,
        records=var_29,
    )
    assert isinstance(var_31, csv_importer_.CsvImportResult)
    assert var_31.records_imported == -1
    var_31.__eq__(other=complex(1460.5485, 1802.0))
    var_28.__eq__(other=var_29)
    var_34 = "data-property-type"
    assert var_34 == "data-property-type"
    var_35 = -474
    assert var_35 == -474
    var_36 = csv_importer_.CsvImportResult
    var_37 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=-1785.72,
        records_read=var_35,
        records_imported=None,
        records=var_36,
    )
    assert isinstance(var_37, csv_importer_.CsvImportResult)
    assert var_37.source_path == "data-property-type"
    assert var_37.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_37.records_read == -474
    assert var_37.records_imported is None
    var_38 = -3895
    assert var_38 == -3895
    var_39 = csv_importer_.CsvImportResult(
        source_path=var_37,
        target_path=var_36,
        records_read=var_38,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_39, csv_importer_.CsvImportResult)
    assert isinstance(var_39.source_path, csv_importer_.CsvImportResult)
    assert var_39.records_read == -3895
    assert var_39.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_39.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_40 = "#Y1"
    assert var_40 == "#Y1"
    var_41 = csv_importer_.CsvImportResult(
        source_path=var_40,
        target_path=var_40,
        records_read=var_36,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_41, csv_importer_.CsvImportResult)
    assert var_41.source_path == "#Y1"
    assert var_41.target_path == "#Y1"
    assert var_41.records_imported == 850
    assert var_41.records is None
    var_39.__eq__(other=None)
    var_43 = "data-property-type"
    assert var_43 == "data-property-type"
    var_44 = -474
    assert var_44 == -474
    var_45 = csv_importer_.CsvImportResult
    var_46 = csv_importer_.CsvImportResult(
        source_path=var_43,
        target_path=-1785.72,
        records_read=var_44,
        records_imported=None,
        records=var_45,
    )
    assert isinstance(var_46, csv_importer_.CsvImportResult)
    assert var_46.source_path == "data-property-type"
    assert var_46.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_46.records_read == -474
    assert var_46.records_imported is None
    var_47 = -3895
    assert var_47 == -3895
    var_48 = csv_importer_.CsvImportResult(
        source_path=var_46,
        target_path=var_45,
        records_read=var_47,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_48, csv_importer_.CsvImportResult)
    assert isinstance(var_48.source_path, csv_importer_.CsvImportResult)
    assert var_48.records_read == -3895
    assert var_48.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_48.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_49 = csv_importer_.format_imported_records_table(records=set())
    assert var_49 == "No property records found in CSV file."
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_11)


@pytest.mark.xfail(strict=True)
def test_197():
    var_0 = csv_importer_.format_imported_records_table(records=set())
    assert var_0 == "No property records found in CSV file."
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = "data-property-type"
    assert var_1 == "data-property-type"
    var_2 = -474
    assert var_2 == -474
    var_3 = csv_importer_.CsvImportResult
    var_4 = csv_importer_.CsvImportResult(
        source_path=var_1,
        target_path=-1785.72,
        records_read=var_2,
        records_imported=None,
        records=var_3,
    )
    assert isinstance(var_4, csv_importer_.CsvImportResult)
    assert var_4.source_path == "data-property-type"
    assert var_4.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_4.records_read == -474
    assert var_4.records_imported is None
    var_5 = lambda *args, **kwargs: False
    var_6 = -1
    assert var_6 == -1
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=var_5,
        records_read=var_5,
        records_imported=var_6,
        records=var_5,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.records_imported == -1
    var_8 = var_7.__eq__(other=var_7)
    assert var_8 is True
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = lambda *args, **kwargs: False
    var_14 = -1
    assert var_14 == -1
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=var_13,
        records_read=var_13,
        records_imported=var_14,
        records=var_13,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.records_imported == -1
    var_15.__eq__(other=complex(1460.5485, 1802.0))
    var_12.__eq__(other=var_13)
    csv_importer_.check_required_columns(fieldnames=var_3)


@pytest.mark.xfail(strict=True)
def test_198():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_12 = -3895
    assert var_12 == -3895
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_10,
        records_read=var_12,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_13, csv_importer_.CsvImportResult)
    assert isinstance(var_13.source_path, csv_importer_.CsvImportResult)
    assert var_13.records_read == -3895
    assert var_13.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_13.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_14 = "#Y1"
    assert var_14 == "#Y1"
    var_15 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=var_14,
        records_read=var_10,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == "#Y1"
    assert var_15.target_path == "#Y1"
    assert var_15.records_imported == 850
    assert var_15.records is None
    var_13.__eq__(other=None)
    var_17 = "data-property-type"
    assert var_17 == "data-property-type"
    var_18 = -474
    assert var_18 == -474
    var_19 = csv_importer_.CsvImportResult
    var_20 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=-1785.72,
        records_read=var_18,
        records_imported=None,
        records=var_19,
    )
    assert isinstance(var_20, csv_importer_.CsvImportResult)
    assert var_20.source_path == "data-property-type"
    assert var_20.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_20.records_read == -474
    assert var_20.records_imported is None
    var_21 = lambda *args, **kwargs: False
    var_22 = -1
    assert var_22 == -1
    var_23 = csv_importer_.CsvImportResult(
        source_path=var_21,
        target_path=var_21,
        records_read=var_21,
        records_imported=var_22,
        records=var_21,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.records_imported == -1
    var_24 = "<E--reliability"
    assert var_24 == "<E--reliability"
    var_25 = dict
    var_26 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_24,
        records_read="Gs$r",
        records_imported=var_25,
        records=[],
    )
    assert isinstance(var_26, csv_importer_.CsvImportResult)
    assert var_26.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_26.target_path == "<E--reliability"
    assert var_26.records_read == "Gs$r"
    assert var_26.records == []
    var_27 = csv_importer_.format_imported_records_table(records=set())
    assert var_27 == "No property records found in CSV file."
    csv_importer_.import_csv_file(
        file_path=var_19, target_csv_path=var_21, optional_columns=var_24
    )


@pytest.mark.xfail(strict=True)
def test_199():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = -3895
    assert var_4 == -3895
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=var_2,
        records_read=var_4,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert isinstance(var_5.source_path, csv_importer_.CsvImportResult)
    assert var_5.records_read == -3895
    assert var_5.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_5.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_6 = "#Y1"
    assert var_6 == "#Y1"
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_6,
        records_read=var_2,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert var_7.source_path == "#Y1"
    assert var_7.target_path == "#Y1"
    assert var_7.records_imported == 850
    assert var_7.records is None
    var_8 = "data-property-type"
    assert var_8 == "data-property-type"
    var_9 = -474
    assert var_9 == -474
    var_10 = csv_importer_.CsvImportResult
    var_11 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=-1785.72,
        records_read=var_9,
        records_imported=None,
        records=var_10,
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == "data-property-type"
    assert var_11.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_11.records_read == -474
    assert var_11.records_imported is None
    var_11.__eq__(other=var_10)
    var_13 = "<E--reliability"
    assert var_13 == "<E--reliability"
    var_14 = dict
    var_15 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_13,
        records_read="Gs$r",
        records_imported=var_14,
        records=[],
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_15.target_path == "<E--reliability"
    assert var_15.records_read == "Gs$r"
    assert var_15.records == []
    var_16 = "data-property-type"
    assert var_16 == "data-property-type"
    var_17 = -474
    assert var_17 == -474
    var_18 = csv_importer_.CsvImportResult
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_16,
        target_path=-1785.72,
        records_read=var_17,
        records_imported=None,
        records=var_18,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.source_path == "data-property-type"
    assert var_19.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_19.records_read == -474
    assert var_19.records_imported is None
    var_20 = lambda *args, **kwargs: False
    var_21 = -1
    assert var_21 == -1
    var_22 = csv_importer_.CsvImportResult(
        source_path=var_20,
        target_path=var_20,
        records_read=var_20,
        records_imported=var_21,
        records=var_20,
    )
    assert isinstance(var_22, csv_importer_.CsvImportResult)
    assert var_22.records_imported == -1
    var_22.__eq__(other=complex(1460.5485, 1802.0))
    var_24 = var_19.__eq__(other=var_20)
    var_25 = "-dCEw~"
    assert var_25 == "-dCEw~"
    var_26 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=var_25,
        records_read=var_25,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_25,
    )
    assert var_26 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_27 = lambda *args, **kwargs: False
    var_28 = -1
    assert var_28 == -1
    var_29 = csv_importer_.CsvImportResult(
        source_path=var_27,
        target_path=var_27,
        records_read=var_27,
        records_imported=var_28,
        records=var_27,
    )
    assert isinstance(var_29, csv_importer_.CsvImportResult)
    assert var_29.records_imported == -1
    var_30 = var_29.__eq__(other=var_29)
    assert var_30 is True
    var_31 = lambda *args, **kwargs: False
    var_32 = -1
    assert var_32 == -1
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_31,
        target_path=var_31,
        records_read=var_31,
        records_imported=var_32,
        records=var_31,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.records_imported == -1
    var_34 = "data-property-type"
    assert var_34 == "data-property-type"
    var_35 = -474
    assert var_35 == -474
    var_36 = csv_importer_.CsvImportResult
    var_37 = csv_importer_.CsvImportResult(
        source_path=var_34,
        target_path=-1785.72,
        records_read=var_35,
        records_imported=None,
        records=var_36,
    )
    assert isinstance(var_37, csv_importer_.CsvImportResult)
    assert var_37.source_path == "data-property-type"
    assert var_37.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_37.records_read == -474
    assert var_37.records_imported is None
    var_38 = -3895
    assert var_38 == -3895
    var_39 = csv_importer_.CsvImportResult(
        source_path=var_37,
        target_path=var_36,
        records_read=var_38,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_39, csv_importer_.CsvImportResult)
    assert isinstance(var_39.source_path, csv_importer_.CsvImportResult)
    assert var_39.records_read == -3895
    assert var_39.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_39.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_40 = True
    assert var_40 is True
    csv_importer_.import_csv_file(file_path=var_24, persist=var_40)


def test_200():
    var_0 = -2350
    assert var_0 == -2350
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = lambda *args, **kwargs: "nigB1S18'"
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_1)


def test_201():
    var_0 = lambda *args, **kwargs: False
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -1
    assert var_1 == -1
    var_2 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=var_1,
        records=var_0,
    )
    assert isinstance(var_2, csv_importer_.CsvImportResult)
    assert var_2.records_imported == -1
    var_3 = "data-property-type"
    assert var_3 == "data-property-type"
    var_4 = -474
    assert var_4 == -474
    var_5 = csv_importer_.CsvImportResult
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_3,
        target_path=-1785.72,
        records_read=var_4,
        records_imported=None,
        records=var_5,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.source_path == "data-property-type"
    assert var_6.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_6.records_read == -474
    assert var_6.records_imported is None
    var_7 = -3895
    assert var_7 == -3895
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_6,
        target_path=var_5,
        records_read=var_7,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert isinstance(var_8.source_path, csv_importer_.CsvImportResult)
    assert var_8.records_read == -3895
    assert var_8.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_8.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_9 = "<E--reliability"
    assert var_9 == "<E--reliability"
    var_10 = dict
    var_11 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_9,
        records_read="Gs$r",
        records_imported=var_10,
        records=[],
    )
    assert isinstance(var_11, csv_importer_.CsvImportResult)
    assert var_11.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_11.target_path == "<E--reliability"
    assert var_11.records_read == "Gs$r"
    assert var_11.records == []
    var_12 = "-dCEw~"
    assert var_12 == "-dCEw~"
    var_13 = csv_importer_.CsvImportResult(
        source_path=var_12,
        target_path=var_12,
        records_read=var_12,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_12,
    )
    assert var_13 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_14 = "data-property-type"
    assert var_14 == "data-property-type"
    var_15 = -474
    assert var_15 == -474
    var_16 = csv_importer_.CsvImportResult
    var_17 = csv_importer_.CsvImportResult(
        source_path=var_14,
        target_path=-1785.72,
        records_read=var_15,
        records_imported=None,
        records=var_16,
    )
    assert isinstance(var_17, csv_importer_.CsvImportResult)
    assert var_17.source_path == "data-property-type"
    assert var_17.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_17.records_read == -474
    assert var_17.records_imported is None
    var_17.__eq__(other=var_16)
    var_19 = csv_importer_.format_imported_records_table(records=set())
    assert var_19 == "No property records found in CSV file."
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path=var_14, required_columns=var_3)


def test_202():
    var_0 = "data-property-type"
    assert var_0 == "data-property-type"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = -474
    assert var_1 == -474
    var_2 = csv_importer_.CsvImportResult
    var_3 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=-1785.72,
        records_read=var_1,
        records_imported=None,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == "data-property-type"
    assert var_3.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_3.records_read == -474
    assert var_3.records_imported is None
    var_4 = lambda *args, **kwargs: False
    var_5 = -1
    assert var_5 == -1
    var_6 = csv_importer_.CsvImportResult(
        source_path=var_4,
        target_path=var_4,
        records_read=var_4,
        records_imported=var_5,
        records=var_4,
    )
    assert isinstance(var_6, csv_importer_.CsvImportResult)
    assert var_6.records_imported == -1
    var_6.__eq__(other=complex(1460.5485, 1802.0))
    var_8 = var_3.__eq__(other=var_4)
    var_9 = "data-property-type"
    assert var_9 == "data-property-type"
    var_10 = -474
    assert var_10 == -474
    var_11 = csv_importer_.CsvImportResult
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_9,
        target_path=-1785.72,
        records_read=var_10,
        records_imported=None,
        records=var_11,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "data-property-type"
    assert var_12.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_12.records_read == -474
    assert var_12.records_imported is None
    var_13 = "<E--reliability"
    assert var_13 == "<E--reliability"
    var_14 = dict
    var_15 = csv_importer_.CsvImportResult(
        source_path=2535.46,
        target_path=var_13,
        records_read="Gs$r",
        records_imported=var_14,
        records=[],
    )
    assert isinstance(var_15, csv_importer_.CsvImportResult)
    assert var_15.source_path == pytest.approx(2535.46, abs=0.01, rel=0.01)
    assert var_15.target_path == "<E--reliability"
    assert var_15.records_read == "Gs$r"
    assert var_15.records == []
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(
            file_path=var_8, optional_columns="$.BAb\\+{my9BCE"
        )


@pytest.mark.xfail(strict=True)
def test_203():
    var_0 = "-dCEw~"
    assert var_0 == "-dCEw~"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_0,
    )
    assert var_1 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_2 = lambda *args, **kwargs: "h'#u(J:l%:AXt`SS`r"
    var_3 = csv_importer_.CsvImportResult(
        source_path={"aP84,-N#yANt"},
        target_path="W bedroom_count --type",
        records_read=var_2,
        records_imported=var_2,
        records=var_2,
    )
    assert isinstance(var_3, csv_importer_.CsvImportResult)
    assert var_3.source_path == {"aP84,-N#yANt"}
    assert var_3.target_path == "W bedroom_count --type"
    var_3.__eq__(other=var_2)
    var_5 = "data-property-type"
    assert var_5 == "data-property-type"
    var_6 = -474
    assert var_6 == -474
    var_7 = csv_importer_.CsvImportResult
    var_8 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=-1785.72,
        records_read=var_6,
        records_imported=None,
        records=var_7,
    )
    assert isinstance(var_8, csv_importer_.CsvImportResult)
    assert var_8.source_path == "data-property-type"
    assert var_8.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_8.records_read == -474
    assert var_8.records_imported is None
    var_9 = -3895
    assert var_9 == -3895
    var_10 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_7,
        records_read=var_9,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_10, csv_importer_.CsvImportResult)
    assert isinstance(var_10.source_path, csv_importer_.CsvImportResult)
    assert var_10.records_read == -3895
    assert var_10.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_10.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_11 = "#Y1"
    assert var_11 == "#Y1"
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_11,
        target_path=var_11,
        records_read=var_7,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.source_path == "#Y1"
    assert var_12.target_path == "#Y1"
    assert var_12.records_imported == 850
    assert var_12.records is None
    var_10.__eq__(other=None)
    var_14 = csv_importer_.format_imported_records_table(records=set())
    assert var_14 == "No property records found in CSV file."
    csv_importer_.format_imported_records_table(records={3762.61})


@pytest.mark.xfail(strict=True)
def test_204():
    var_0 = "-dCEw~"
    assert var_0 == "-dCEw~"
    assert csv_importer_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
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
    assert csv_importer_.OPTIONAL_CSV_COLUMNS == ("area_sqm", "floor_area")
    var_1 = csv_importer_.CsvImportResult(
        source_path=var_0,
        target_path=var_0,
        records_read=var_0,
        records_imported=complex(-1597.6692603, 957.34932),
        records=var_0,
    )
    assert var_1 == CsvImportResult(
        source_path="-dCEw~",
        target_path="-dCEw~",
        records_read="-dCEw~",
        records_imported=(-1597.6692603 + 957.34932j),
        records="-dCEw~",
    )
    var_2 = "data-property-type"
    assert var_2 == "data-property-type"
    var_3 = -474
    assert var_3 == -474
    var_4 = csv_importer_.CsvImportResult
    var_5 = csv_importer_.CsvImportResult(
        source_path=var_2,
        target_path=-1785.72,
        records_read=var_3,
        records_imported=None,
        records=var_4,
    )
    assert isinstance(var_5, csv_importer_.CsvImportResult)
    assert var_5.source_path == "data-property-type"
    assert var_5.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_5.records_read == -474
    assert var_5.records_imported is None
    var_6 = -3895
    assert var_6 == -3895
    var_7 = csv_importer_.CsvImportResult(
        source_path=var_5,
        target_path=var_4,
        records_read=var_6,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_7, csv_importer_.CsvImportResult)
    assert isinstance(var_7.source_path, csv_importer_.CsvImportResult)
    assert var_7.records_read == -3895
    assert var_7.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_7.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_8 = "#Y1"
    assert var_8 == "#Y1"
    var_9 = csv_importer_.CsvImportResult(
        source_path=var_8,
        target_path=var_8,
        records_read=var_4,
        records_imported=850,
        records=None,
    )
    assert isinstance(var_9, csv_importer_.CsvImportResult)
    assert var_9.source_path == "#Y1"
    assert var_9.target_path == "#Y1"
    assert var_9.records_imported == 850
    assert var_9.records is None
    var_10 = lambda *args, **kwargs: False
    var_11 = -1
    assert var_11 == -1
    var_12 = csv_importer_.CsvImportResult(
        source_path=var_10,
        target_path=var_10,
        records_read=var_10,
        records_imported=var_11,
        records=var_10,
    )
    assert isinstance(var_12, csv_importer_.CsvImportResult)
    assert var_12.records_imported == -1
    var_13 = "data-property-type"
    assert var_13 == "data-property-type"
    var_14 = -474
    assert var_14 == -474
    var_15 = csv_importer_.CsvImportResult
    var_16 = csv_importer_.CsvImportResult(
        source_path=var_13,
        target_path=-1785.72,
        records_read=var_14,
        records_imported=None,
        records=var_15,
    )
    assert isinstance(var_16, csv_importer_.CsvImportResult)
    assert var_16.source_path == "data-property-type"
    assert var_16.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_16.records_read == -474
    assert var_16.records_imported is None
    var_17 = lambda *args, **kwargs: False
    var_18 = -1
    assert var_18 == -1
    var_19 = csv_importer_.CsvImportResult(
        source_path=var_17,
        target_path=var_17,
        records_read=var_17,
        records_imported=var_18,
        records=var_17,
    )
    assert isinstance(var_19, csv_importer_.CsvImportResult)
    assert var_19.records_imported == -1
    var_19.__eq__(other=complex(1460.5485, 1802.0))
    var_21 = csv_importer_.format_imported_records_table(records=set())
    assert var_21 == "No property records found in CSV file."
    var_22 = lambda *args, **kwargs: "h'#u(J:l%:AXt`SS`r"
    var_23 = csv_importer_.CsvImportResult(
        source_path={"aP84,-N#yANt"},
        target_path="W bedroom_count --type",
        records_read=var_22,
        records_imported=var_22,
        records=var_22,
    )
    assert isinstance(var_23, csv_importer_.CsvImportResult)
    assert var_23.source_path == {"aP84,-N#yANt"}
    assert var_23.target_path == "W bedroom_count --type"
    var_23.__eq__(other=var_22)
    var_25 = "data-property-type"
    assert var_25 == "data-property-type"
    var_26 = -474
    assert var_26 == -474
    var_27 = csv_importer_.CsvImportResult
    var_28 = csv_importer_.CsvImportResult(
        source_path=var_25,
        target_path=-1785.72,
        records_read=var_26,
        records_imported=None,
        records=var_27,
    )
    assert isinstance(var_28, csv_importer_.CsvImportResult)
    assert var_28.source_path == "data-property-type"
    assert var_28.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_28.records_read == -474
    assert var_28.records_imported is None
    var_28.__eq__(other=var_27)
    var_30 = "data-property-type"
    assert var_30 == "data-property-type"
    var_31 = -474
    assert var_31 == -474
    var_32 = csv_importer_.CsvImportResult
    var_33 = csv_importer_.CsvImportResult(
        source_path=var_30,
        target_path=-1785.72,
        records_read=var_31,
        records_imported=None,
        records=var_32,
    )
    assert isinstance(var_33, csv_importer_.CsvImportResult)
    assert var_33.source_path == "data-property-type"
    assert var_33.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_33.records_read == -474
    assert var_33.records_imported is None
    var_34 = -3895
    assert var_34 == -3895
    var_35 = csv_importer_.CsvImportResult(
        source_path=var_33,
        target_path=var_32,
        records_read=var_34,
        records_imported=b"\xdc\xca\x8d\xa4",
        records=1.0,
    )
    assert isinstance(var_35, csv_importer_.CsvImportResult)
    assert isinstance(var_35.source_path, csv_importer_.CsvImportResult)
    assert var_35.records_read == -3895
    assert var_35.records_imported == b"\xdc\xca\x8d\xa4"
    assert var_35.records == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_36 = "data-property-type"
    assert var_36 == "data-property-type"
    var_37 = -474
    assert var_37 == -474
    var_38 = csv_importer_.CsvImportResult
    var_39 = csv_importer_.CsvImportResult(
        source_path=var_36,
        target_path=-1785.72,
        records_read=var_37,
        records_imported=None,
        records=var_38,
    )
    assert isinstance(var_39, csv_importer_.CsvImportResult)
    assert var_39.source_path == "data-property-type"
    assert var_39.target_path == pytest.approx(-1785.72, abs=0.01, rel=0.01)
    assert var_39.records_read == -474
    assert var_39.records_imported is None
    var_40 = lambda *args, **kwargs: False
    var_41 = -1
    assert var_41 == -1
    var_42 = csv_importer_.CsvImportResult(
        source_path=var_40,
        target_path=var_40,
        records_read=var_40,
        records_imported=var_41,
        records=var_40,
    )
    assert isinstance(var_42, csv_importer_.CsvImportResult)
    assert var_42.records_imported == -1
    var_42.__eq__(other=complex(1460.5485, 1802.0))
    var_39.__eq__(other=var_40)
    csv_importer_.import_csv_file(
        file_path=True, persist=var_31, optional_columns=var_0
    )


def test_205():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames=[], required_columns=None)
