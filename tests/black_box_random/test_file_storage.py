# ==============================================================================
# File: test/black_box/test_file_storage.py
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
        x = 1798233343704664500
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
    _pynguin_random.seed(1798233343704664500)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1798233343704664500)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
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


def test_1():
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
    var_1 = file_storage_.JsonSourceRepository()
    assert isinstance(var_1, file_storage_.JsonSourceRepository)


def test_2():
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
    var_1 = file_storage_.JsonSourceRepository()
    assert isinstance(var_1, file_storage_.JsonSourceRepository)
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)


def test_3():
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
    var_1 = file_storage_.JsonSourceRepository()
    assert isinstance(var_1, file_storage_.JsonSourceRepository)
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_5 = file_storage_.JsonSourceRepository()
    assert isinstance(var_5, file_storage_.JsonSourceRepository)
    var_1.load_all()


def test_4():
    file_storage_.load_properties_csv()


def test_5():
    file_storage_.load_properties_csv()


def test_6():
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
    var_1 = file_storage_.JsonSourceRepository()
    assert isinstance(var_1, file_storage_.JsonSourceRepository)
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()


@pytest.mark.xfail(strict=True)
def test_7():
    file_storage_.write_properties_csv(records=165)


@pytest.mark.xfail(strict=True)
def test_8():
    file_storage_.load_properties_csv(csv_path={"bungalow": 2161.29, "null": False})


def test_9():
    file_storage_.load_properties_csv()


@pytest.mark.xfail(strict=True)
def test_10():
    file_storage_.load_properties_csv(csv_path=1000)
