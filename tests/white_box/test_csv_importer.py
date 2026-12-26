# ==============================================================================
# File: test/white_box/test_csv_importer.py
# Purpose: Pynguin-generated white-box tests (DYNAMOSA) covering branch & statement logic.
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
        x = 1798233887408527000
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


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1798233887408527000)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1798233887408527000)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.mark.xfail(strict=True)
def test_0():
    csv_importer_.import_csv_file(file_path=1002)


@pytest.mark.xfail(strict=True)
def test_1():
    csv_importer_.import_csv_file(
        file_path="]1jp", target_csv_path=[False], optional_columns=[]
    )


def test_2():
    csv_importer_.check_required_columns(
        fieldnames="internal_areaapi; expected one of: ", required_columns=[]
    )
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


@pytest.mark.xfail(strict=True)
def test_3():
    csv_importer_.format_imported_records_table(
        records=[False, "{oj {-&\x0bQCI/j[bJPg`", "5EEB"]
    )


def test_4():
    var_5 = csv_importer_.format_imported_records_table(records=[])
    assert var_5 == "No property records found in CSV file."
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


def test_5():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(
            fieldnames="listing_url3': missing column values.3 below threshold 3'. Must be one of "
        )


def test_6():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames=None)


def test_7():
    var_5 = "' due to a network or HTTP connection issue (-]: ---start-date-Destination CSV path (default: "
    assert (
        var_5
        == "' due to a network or HTTP connection issue (-]: ---start-date-Destination CSV path (default: "
    )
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
        csv_importer_.check_required_columns(fieldnames=var_5, required_columns=var_5)


def test_8():
    var_5 = "_~e1J\\"
    assert var_5 == "_~e1J\\"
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
    var_7 = 10
    assert var_7 == 10
    csv_importer_.check_required_columns(fieldnames=var_5, required_columns=var_5)
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path={104, False, 2827.56})


@pytest.mark.xfail(strict=True)
def test_9():
    csv_importer_.import_csv_file(
        file_path="", required_columns=["k47NDh.*_4\\QfBF 2", -757.13, -702.17]
    )
