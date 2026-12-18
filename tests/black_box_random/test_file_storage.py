# ==============================================================================
# File: test/black_box/test_file_storage.py
# Purpose: Pynguin black-box random tests (--algorithm RANDOM) for src/file_storage.py.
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
    file_storage_.load_properties_csv()
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_2.load_all()


def test_3():
    var_0 = file_storage_.load_properties_csv()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    file_storage_.append_properties_csv(records=var_0)


def test_4():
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
    file_storage_.load_properties_csv()
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_2.load_all()
    file_storage_.load_properties_csv()


def test_5():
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
    var_1 = file_storage_.JsonSourceRepository()
    assert isinstance(var_1, file_storage_.JsonSourceRepository)
    var_2 = file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_2)
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)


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
    file_storage_.load_properties_csv()
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_2.load_all()
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_6 = file_storage_.JsonSourceRepository()
    assert isinstance(var_6, file_storage_.JsonSourceRepository)
    var_6.load_all()
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_10 = file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_10)
    file_storage_.load_properties_csv()
    var_13 = file_storage_.JsonSourceRepository()
    assert isinstance(var_13, file_storage_.JsonSourceRepository)
    var_14 = file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_14)
    var_16 = file_storage_.JsonSourceRepository()
    assert isinstance(var_16, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()
    var_18 = file_storage_.JsonSourceRepository()
    assert isinstance(var_18, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()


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
    file_storage_.load_properties_csv()
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_2.load_all()
    file_storage_.load_properties_csv()
    var_5 = file_storage_.JsonSourceRepository()
    assert isinstance(var_5, file_storage_.JsonSourceRepository)
    var_6 = file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_6)
    var_8 = file_storage_.JsonSourceRepository()
    assert isinstance(var_8, file_storage_.JsonSourceRepository)
    var_9 = file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_9)
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_13 = file_storage_.JsonSourceRepository()
    assert isinstance(var_13, file_storage_.JsonSourceRepository)
    var_13.load_all()
    file_storage_.load_properties_csv()
    var_16 = file_storage_.JsonSourceRepository()
    assert isinstance(var_16, file_storage_.JsonSourceRepository)


def test_8():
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
    file_storage_.load_properties_csv()
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_2.load_all()
    var_4 = file_storage_.write_properties_csv(records={'G"9'})
    assert var_4 == 1


@pytest.mark.xfail(strict=True)
def test_9():
    var_0 = file_storage_.load_properties_csv()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    file_storage_.append_properties_csv(records={True, -31, "X%"}, csv_path=var_0)


@pytest.mark.xfail(strict=True)
def test_10():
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
    var_1 = file_storage_.JsonSourceRepository()
    assert isinstance(var_1, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()
    var_3 = file_storage_.load_properties_csv()
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv(csv_path=var_3)


@pytest.mark.xfail(strict=True)
def test_11():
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
    file_storage_.load_properties_csv()
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_2.load_all()
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_6 = file_storage_.JsonSourceRepository()
    assert isinstance(var_6, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_9 = file_storage_.JsonSourceRepository()
    assert isinstance(var_9, file_storage_.JsonSourceRepository)
    var_9.load_all()
    var_11 = file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_11)
    file_storage_.load_properties_csv()
    var_14 = lambda *args, **kwargs: False
    file_storage_.write_properties_csv(records=var_14, csv_path=b"\x95")


@pytest.mark.xfail(strict=True)
def test_12():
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
    var_1 = file_storage_.JsonSourceRepository()
    assert isinstance(var_1, file_storage_.JsonSourceRepository)
    var_2 = file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_2)
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()
    var_6 = file_storage_.JsonSourceRepository()
    assert isinstance(var_6, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_9 = file_storage_.JsonSourceRepository()
    assert isinstance(var_9, file_storage_.JsonSourceRepository)
    var_9.load_all()
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_14 = file_storage_.JsonSourceRepository()
    assert isinstance(var_14, file_storage_.JsonSourceRepository)
    var_14.load_all()
    file_storage_.load_properties_csv()
    var_17 = file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_17)
    var_4.save_all(sources=var_14)


def test_13():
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
    var_1 = file_storage_.JsonSourceRepository()
    assert isinstance(var_1, file_storage_.JsonSourceRepository)
    var_2 = file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_2)
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_7 = file_storage_.JsonSourceRepository()
    assert isinstance(var_7, file_storage_.JsonSourceRepository)
    var_7.load_all()
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_11 = file_storage_.JsonSourceRepository()
    assert isinstance(var_11, file_storage_.JsonSourceRepository)
    var_7.save_all(sources=[])


@pytest.mark.xfail(strict=True)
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
    var_1 = file_storage_.JsonSourceRepository()
    assert isinstance(var_1, file_storage_.JsonSourceRepository)
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.append_properties_csv(records=var_2)
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_5 = file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_7 = file_storage_.JsonSourceRepository()
    assert isinstance(var_7, file_storage_.JsonSourceRepository)
    var_7.load_all()
    file_storage_.write_properties_csv(records=var_5, csv_path=var_3)


def test_15():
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
    var_1 = var_0.load_all()
    var_0.save_all(sources=var_1)
