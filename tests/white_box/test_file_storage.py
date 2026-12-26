# ==============================================================================
# File: test/white_box/test_file_storage.py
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
        x = 1798233325341614600
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
import sys
import src.file_storage

file_storage_ = sys.modules["src.file_storage"]


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1798233325341614600)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1798233325341614600)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_15 = file_storage_.JsonSourceRepository(file_path="\x0cM@HW9t]>q3'VOWh+;]")
    assert isinstance(var_15, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )


def test_1():
    var_15 = file_storage_.JsonSourceRepository()
    assert isinstance(var_15, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )


def test_2():
    var_15 = file_storage_.JsonSourceRepository(file_path="\x0cM@HW9t]>q3'VOWh+;]")
    assert isinstance(var_15, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )
    var_15.load_all()


def test_3():
    var_15 = file_storage_.JsonSourceRepository()
    assert isinstance(var_15, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )
    var_15.load_all()


@pytest.mark.xfail(strict=True)
def test_4():
    var_15 = file_storage_.JsonSourceRepository(file_path="\x0cM@HW9t]>q3'VOWh+;]")
    assert isinstance(var_15, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )
    var_15.save_all(sources=[])


@pytest.mark.xfail(strict=True)
def test_5():
    var_14 = file_storage_.JsonSourceRepository()
    assert isinstance(var_14, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )
    var_18 = file_storage_.load_properties_csv()
    file_storage_.write_properties_csv(records=var_18)
    var_12 = file_storage_.JsonSourceRepository()
    assert isinstance(var_12, file_storage_.JsonSourceRepository)
    var_12.save_all(sources=(866, -208, False))


def test_6():
    file_storage_.load_properties_csv(csv_path="p-kH")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )


def test_7():
    file_storage_.load_properties_csv()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )


def test_8():
    var_2 = file_storage_.append_properties_csv(
        records=[3135, 0.0, -510.56],
        csv_path="                   PROPERTY COLLECTION HISTORY REPORT                 LSource location (URL or path) must be non-empty.",
    )
    assert var_2 == 3
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )


def test_9():
    var_2 = file_storage_.append_properties_csv(
        records=[668, "' was not found..decode"]
    )
    assert var_2 == 2
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )


def test_10():
    var_2 = file_storage_.append_properties_csv(
        records=[3135, 0.0, -510.56],
        csv_path="                   PROPERTY COLLECTION HISTORY REPORT                 LSource location (URL or path) must be non-empty.",
    )
    assert var_2 == 3
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )
    var_6 = file_storage_.append_properties_csv(records=[2370, -1344.35, var_2])
    assert var_6 == 3


@pytest.mark.xfail(strict=True)
def test_11():
    file_storage_.write_properties_csv(records=[True, 1880], csv_path=True)


def test_12():
    var_47 = file_storage_.write_properties_csv(records=b"0*\t\x87")
    assert var_47 == 4
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )


@pytest.mark.xfail(strict=True)
def test_13():
    file_storage_.append_properties_csv(records=False)


def test_14():
    var_3 = file_storage_.load_properties_csv()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )
    file_storage_.write_properties_csv(records=var_3)


def test_15():
    var_31 = file_storage_.load_properties_csv()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    assert file_storage_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert file_storage_.EXTENDED_PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
        "area_sqm",
        "floor_area",
    )
    var_39 = file_storage_.JsonSourceRepository()
    assert isinstance(var_39, file_storage_.JsonSourceRepository)
    var_42 = file_storage_.JsonSourceRepository()
    assert isinstance(var_42, file_storage_.JsonSourceRepository)
    file_storage_.append_properties_csv(records=var_31, csv_path=None)
