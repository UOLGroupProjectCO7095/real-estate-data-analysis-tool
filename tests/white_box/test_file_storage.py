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
        x = 1797612457817213900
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
    _pynguin_random.seed(1797612457817213900)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797612457817213900)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_39 = file_storage_.JsonSourceRepository(file_path='Y"7I;\njsFy')
    assert isinstance(var_39, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_39.load_all()
    var_41 = file_storage_.write_properties_csv(records=b"\xc7<#5")
    assert var_41 == 4


def test_1():
    var_9 = file_storage_.JsonSourceRepository()
    assert isinstance(var_9, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_2():
    file_storage_.load_properties_csv(
        csv_path="Display details for one data source.LDescription [LYOLInvalid choice. Please enter a number from 1 to 10."
    )
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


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


@pytest.mark.xfail(strict=True)
def test_4():
    file_storage_.append_properties_csv(
        records=[-2733.41, 'l"/<GON+^![F8qbk', False], csv_path="K0P=a3Y<B0K/3U!Yn~"
    )


def test_5():
    var_35 = file_storage_.append_properties_csv(records=[])
    assert var_35 == 0
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


@pytest.mark.xfail(strict=True)
def test_6():
    var_1 = lambda *args, **kwargs: False
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_1, csv_path="BL\\{Z^^^;lq-`?")


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = file_storage_.append_properties_csv(records=[])
    assert var_0 == 0
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    file_storage_.load_properties_csv(csv_path=var_0)


def test_8():
    var_6 = file_storage_.write_properties_csv(records=[])
    assert var_6 == 0
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


@pytest.mark.xfail(strict=True)
def test_9():
    var_0 = file_storage_.JsonSourceRepository()
    assert isinstance(var_0, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_0.load_all()
    var_0.save_all(sources=["tyDPx?k+.\n]5=D(Q8"])


@pytest.mark.xfail(strict=True)
def test_10():
    file_storage_.append_properties_csv(records=[1443.06, 100, 2447.21])


def test_11():
    var_9 = file_storage_.JsonSourceRepository()
    assert isinstance(var_9, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_11 = file_storage_.JsonSourceRepository()
    assert isinstance(var_11, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()
    var_13 = var_9.load_all()
    var_11.save_all(sources=var_13)


def test_12():
    var_37 = file_storage_.write_properties_csv(records="b\x0b@mdxoaTq`MmOI")
    assert var_37 == 15
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_13():
    var_9 = file_storage_.JsonSourceRepository()
    assert isinstance(var_9, file_storage_.JsonSourceRepository)
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_9.load_all()


def test_14():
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


@pytest.mark.xfail(strict=True)
def test_15():
    var_36 = file_storage_.load_properties_csv()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_37 = file_storage_.write_properties_csv(records=var_36)
    file_storage_.write_properties_csv(records=12.62, csv_path=var_37)


def test_16():
    var_36 = file_storage_.load_properties_csv()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_37 = file_storage_.write_properties_csv(records=b"\x0f\x94\x00n\x08M3")
    assert var_37 == 7
    file_storage_.write_properties_csv(records=var_36)


def test_17():
    var_36 = file_storage_.load_properties_csv()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    file_storage_.write_properties_csv(records=var_36)
    file_storage_.write_properties_csv(records=var_36)
    file_storage_.append_properties_csv(records=var_36)
