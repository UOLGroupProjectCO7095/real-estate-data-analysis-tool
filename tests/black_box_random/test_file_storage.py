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
        x = 1797612346079171900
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
    _pynguin_random.seed(1797612346079171900)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797612346079171900)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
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


def test_1():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0


def test_2():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0


def test_3():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv()


def test_4():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv()
    var_7 = file_storage_.load_properties_csv()
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.load_properties_csv(csv_path="BN")
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.write_properties_csv(records=var_9)
    assert var_11 == 0


def test_5():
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
    var_2 = file_storage_.load_properties_csv(csv_path="BN")
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.write_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.JsonSourceRepository()
    assert isinstance(var_6, file_storage_.JsonSourceRepository)
    var_6.load_all()
    var_8 = file_storage_.load_properties_csv()
    var_9 = file_storage_.load_properties_csv()
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.load_properties_csv(csv_path="BN")
    var_12 = file_storage_.write_properties_csv(records=var_11)
    assert var_12 == 0
    var_13 = file_storage_.append_properties_csv(records=var_8)
    assert var_13 == 0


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


def test_7():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv(csv_path="BN")
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    file_storage_.load_properties_csv()
    var_5 = file_storage_.load_properties_csv(csv_path="BN")
    var_6 = file_storage_.write_properties_csv(records=var_5)
    assert var_6 == 0
    var_7 = file_storage_.load_properties_csv()
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.JsonSourceRepository()
    assert isinstance(var_9, file_storage_.JsonSourceRepository)
    var_9.load_all()
    file_storage_.load_properties_csv()
    var_12 = file_storage_.JsonSourceRepository()
    assert isinstance(var_12, file_storage_.JsonSourceRepository)
    var_12.load_all()
    var_14 = file_storage_.JsonSourceRepository()
    assert isinstance(var_14, file_storage_.JsonSourceRepository)


def test_8():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv()
    var_7 = file_storage_.load_properties_csv(csv_path="BN")
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    file_storage_.load_properties_csv()
    var_10 = file_storage_.JsonSourceRepository()
    assert isinstance(var_10, file_storage_.JsonSourceRepository)
    var_10.load_all()
    var_4.load_all()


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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    file_storage_.load_properties_csv()
    var_3 = file_storage_.load_properties_csv(csv_path="BN")
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.load_properties_csv()
    var_6 = file_storage_.write_properties_csv(records=var_5)
    assert var_6 == 0
    var_7 = file_storage_.JsonSourceRepository()
    assert isinstance(var_7, file_storage_.JsonSourceRepository)
    var_8 = var_7.load_all()
    file_storage_.load_properties_csv()
    var_10 = file_storage_.write_properties_csv(records=var_8)
    assert var_10 == 0


def test_10():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    file_storage_.load_properties_csv()
    var_3 = file_storage_.JsonSourceRepository()
    assert isinstance(var_3, file_storage_.JsonSourceRepository)
    var_3.load_all()
    var_5 = file_storage_.load_properties_csv(csv_path="BN")
    var_6 = file_storage_.write_properties_csv(records=var_5)
    assert var_6 == 0
    var_7 = file_storage_.load_properties_csv()
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.JsonSourceRepository()
    assert isinstance(var_9, file_storage_.JsonSourceRepository)
    var_9.load_all()
    file_storage_.load_properties_csv()
    var_3.load_all()


def test_11():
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
    file_storage_.load_properties_csv()
    var_3 = file_storage_.load_properties_csv(csv_path="BN")
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.load_properties_csv()
    var_6 = file_storage_.write_properties_csv(records=var_5)
    assert var_6 == 0
    var_7 = file_storage_.JsonSourceRepository()
    assert isinstance(var_7, file_storage_.JsonSourceRepository)
    var_7.load_all()
    file_storage_.load_properties_csv()
    var_10 = file_storage_.JsonSourceRepository()
    assert isinstance(var_10, file_storage_.JsonSourceRepository)


def test_12():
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
    var_2 = file_storage_.load_properties_csv(csv_path="BN")
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.load_properties_csv(csv_path="BN")
    var_5 = file_storage_.write_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.load_properties_csv()
    var_7 = file_storage_.write_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.JsonSourceRepository()
    assert isinstance(var_8, file_storage_.JsonSourceRepository)
    var_8.load_all()
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_0.load_all()


def test_13():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.append_properties_csv(records=var_0)
    assert var_2 == 0


def test_14():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.append_properties_csv(records=var_0)
    assert var_2 == 0
    var_3 = file_storage_.load_properties_csv()
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.write_properties_csv(records=var_0)
    assert var_5 == 0


def test_15():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_2.load_all()
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.append_properties_csv(records=var_4)
    assert var_5 == 0


def test_16():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv()
    var_7 = file_storage_.load_properties_csv()
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.JsonSourceRepository()
    assert isinstance(var_9, file_storage_.JsonSourceRepository)
    var_9.load_all()
    var_11 = file_storage_.load_properties_csv()
    var_12 = file_storage_.append_properties_csv(records=var_11)
    assert var_12 == 0
    var_13 = file_storage_.JsonSourceRepository()
    assert isinstance(var_13, file_storage_.JsonSourceRepository)
    var_13.load_all()
    var_15 = file_storage_.JsonSourceRepository()
    assert isinstance(var_15, file_storage_.JsonSourceRepository)


def test_17():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_2.load_all()
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.append_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.load_properties_csv()
    var_7 = file_storage_.write_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.load_properties_csv(csv_path="BN")
    var_9 = file_storage_.write_properties_csv(records=var_8)
    assert var_9 == 0
    var_2.load_all()


def test_18():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.append_properties_csv(records=var_0)
    assert var_2 == 0
    var_3 = file_storage_.load_properties_csv()
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.load_properties_csv()
    var_6 = file_storage_.write_properties_csv(records=var_5)
    assert var_6 == 0
    var_7 = file_storage_.JsonSourceRepository()
    assert isinstance(var_7, file_storage_.JsonSourceRepository)
    var_7.load_all()
    var_9 = file_storage_.load_properties_csv()
    var_10 = file_storage_.append_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.load_properties_csv(csv_path="BN")
    var_12 = file_storage_.write_properties_csv(records=var_11)
    assert var_12 == 0
    var_13 = file_storage_.append_properties_csv(records=var_11)
    assert var_13 == 0
    var_14 = file_storage_.load_properties_csv()
    var_15 = file_storage_.write_properties_csv(records=var_14)
    assert var_15 == 0
    var_16 = file_storage_.write_properties_csv(records=var_11)
    assert var_16 == 0
    file_storage_.load_properties_csv()
    var_18 = file_storage_.load_properties_csv(csv_path="BN")
    var_19 = file_storage_.write_properties_csv(records=var_18)
    assert var_19 == 0
    var_20 = file_storage_.JsonSourceRepository()
    assert isinstance(var_20, file_storage_.JsonSourceRepository)
    var_20.load_all()
    var_22 = file_storage_.load_properties_csv(csv_path="BN")
    var_23 = file_storage_.write_properties_csv(records=var_22)
    assert var_23 == 0
    var_24 = file_storage_.load_properties_csv()
    var_25 = file_storage_.write_properties_csv(records=var_24)
    assert var_25 == 0
    var_26 = file_storage_.JsonSourceRepository()
    assert isinstance(var_26, file_storage_.JsonSourceRepository)
    var_26.load_all()
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()


def test_19():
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
    var_1.load_all()
    var_3 = file_storage_.load_properties_csv()
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.load_properties_csv(csv_path="BN")
    var_6 = file_storage_.write_properties_csv(records=var_5)
    assert var_6 == 0
    var_7 = file_storage_.load_properties_csv()
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.JsonSourceRepository()
    assert isinstance(var_9, file_storage_.JsonSourceRepository)
    var_9.load_all()
    file_storage_.load_properties_csv()
    var_12 = file_storage_.load_properties_csv()
    var_13 = file_storage_.write_properties_csv(records=var_12)
    assert var_13 == 0
    var_14 = file_storage_.JsonSourceRepository()
    assert isinstance(var_14, file_storage_.JsonSourceRepository)
    var_14.load_all()
    var_16 = file_storage_.load_properties_csv()
    var_17 = file_storage_.append_properties_csv(records=var_16)
    assert var_17 == 0
    var_18 = file_storage_.load_properties_csv(csv_path="BN")
    var_19 = file_storage_.write_properties_csv(records=var_18)
    assert var_19 == 0
    var_20 = file_storage_.append_properties_csv(records=var_18)
    assert var_20 == 0
    var_21 = file_storage_.load_properties_csv(csv_path="BN")
    var_22 = file_storage_.write_properties_csv(records=var_21)
    assert var_22 == 0
    var_23 = file_storage_.append_properties_csv(records=var_21)
    assert var_23 == 0
    var_24 = file_storage_.load_properties_csv()
    var_25 = file_storage_.write_properties_csv(records=var_24)
    assert var_25 == 0
    var_26 = file_storage_.write_properties_csv(records=var_21)
    assert var_26 == 0
    file_storage_.load_properties_csv()


def test_20():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_3 = var_2.load_all()
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.append_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.append_properties_csv(records=var_3)
    assert var_6 == 0


def test_21():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv(csv_path="BN")
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.append_properties_csv(records=var_2)
    assert var_4 == 0
    var_5 = file_storage_.JsonSourceRepository()
    assert isinstance(var_5, file_storage_.JsonSourceRepository)


def test_22():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_3 = var_2.load_all()
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.append_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.append_properties_csv(records=var_3)
    assert var_6 == 0
    var_7 = file_storage_.JsonSourceRepository()
    assert isinstance(var_7, file_storage_.JsonSourceRepository)
    var_7.load_all()
    var_9 = file_storage_.load_properties_csv()
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.load_properties_csv()
    var_12 = file_storage_.write_properties_csv(records=var_11)
    assert var_12 == 0
    var_13 = file_storage_.JsonSourceRepository()
    assert isinstance(var_13, file_storage_.JsonSourceRepository)
    var_13.load_all()
    var_15 = file_storage_.load_properties_csv()
    var_16 = file_storage_.append_properties_csv(records=var_15)
    assert var_16 == 0
    var_17 = file_storage_.load_properties_csv(csv_path="BN")
    var_18 = file_storage_.write_properties_csv(records=var_17)
    assert var_18 == 0
    var_19 = file_storage_.append_properties_csv(records=var_17)
    assert var_19 == 0
    var_20 = file_storage_.load_properties_csv(csv_path="BN")
    var_21 = file_storage_.write_properties_csv(records=var_20)
    assert var_21 == 0
    var_22 = file_storage_.load_properties_csv()
    var_23 = file_storage_.write_properties_csv(records=var_22)
    assert var_23 == 0
    var_24 = file_storage_.JsonSourceRepository()
    assert isinstance(var_24, file_storage_.JsonSourceRepository)
    var_24.load_all()
    file_storage_.load_properties_csv()
    var_27 = file_storage_.load_properties_csv(csv_path="BN")
    var_28 = file_storage_.write_properties_csv(records=var_27)
    assert var_28 == 0
    var_29 = file_storage_.append_properties_csv(records=var_27)
    assert var_29 == 0
    var_30 = file_storage_.load_properties_csv()
    var_31 = file_storage_.write_properties_csv(records=var_30)
    assert var_31 == 0
    var_32 = file_storage_.write_properties_csv(records=var_27)
    assert var_32 == 0
    var_33 = file_storage_.load_properties_csv(csv_path="BN")
    var_34 = file_storage_.write_properties_csv(records=var_33)
    assert var_34 == 0
    var_35 = file_storage_.load_properties_csv(csv_path="BN")
    var_36 = file_storage_.write_properties_csv(records=var_35)
    assert var_36 == 0
    var_37 = file_storage_.append_properties_csv(records=var_35)
    assert var_37 == 0
    var_38 = file_storage_.JsonSourceRepository()
    assert isinstance(var_38, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()
    var_40 = file_storage_.load_properties_csv(csv_path="BN")
    var_41 = file_storage_.write_properties_csv(records=var_40)
    assert var_41 == 0
    var_2.load_all()


def test_23():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv()
    var_7 = file_storage_.load_properties_csv(csv_path="BN")
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.load_properties_csv(csv_path="BN")
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.append_properties_csv(records=var_9)
    assert var_11 == 0
    var_12 = file_storage_.JsonSourceRepository()
    assert isinstance(var_12, file_storage_.JsonSourceRepository)
    var_13 = file_storage_.load_properties_csv()
    var_14 = file_storage_.write_properties_csv(records=var_13)
    assert var_14 == 0
    var_15 = file_storage_.JsonSourceRepository()
    assert isinstance(var_15, file_storage_.JsonSourceRepository)
    var_16 = var_15.load_all()
    var_17 = file_storage_.load_properties_csv()
    var_18 = file_storage_.append_properties_csv(records=var_17)
    assert var_18 == 0
    var_19 = file_storage_.append_properties_csv(records=var_16)
    assert var_19 == 0
    file_storage_.load_properties_csv()
    var_21 = file_storage_.load_properties_csv(csv_path="BN")
    var_22 = file_storage_.write_properties_csv(records=var_21)
    assert var_22 == 0
    var_23 = file_storage_.append_properties_csv(records=var_21)
    assert var_23 == 0
    var_15.load_all()


def test_24():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.append_properties_csv(records=var_0)
    assert var_2 == 0
    var_3 = file_storage_.load_properties_csv()
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.load_properties_csv(csv_path="BN")
    var_6 = file_storage_.write_properties_csv(records=var_5)
    assert var_6 == 0
    var_7 = file_storage_.load_properties_csv(csv_path="BN")
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.append_properties_csv(records=var_7)
    assert var_9 == 0
    var_10 = file_storage_.JsonSourceRepository()
    assert isinstance(var_10, file_storage_.JsonSourceRepository)
    var_11 = file_storage_.load_properties_csv()
    var_12 = file_storage_.write_properties_csv(records=var_11)
    assert var_12 == 0
    var_13 = file_storage_.JsonSourceRepository()
    assert isinstance(var_13, file_storage_.JsonSourceRepository)
    var_14 = var_13.load_all()
    var_15 = file_storage_.load_properties_csv()
    var_16 = file_storage_.append_properties_csv(records=var_15)
    assert var_16 == 0
    var_17 = file_storage_.append_properties_csv(records=var_14)
    assert var_17 == 0
    file_storage_.load_properties_csv()


def test_25():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_3 = var_2.load_all()
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.append_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.append_properties_csv(records=var_3)
    assert var_6 == 0
    var_7 = file_storage_.load_properties_csv(csv_path="BN")
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.load_properties_csv(csv_path="BN")
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.append_properties_csv(records=var_9)
    assert var_11 == 0
    var_12 = file_storage_.JsonSourceRepository()
    assert isinstance(var_12, file_storage_.JsonSourceRepository)
    var_13 = file_storage_.JsonSourceRepository()
    assert isinstance(var_13, file_storage_.JsonSourceRepository)
    var_13.load_all()
    file_storage_.load_properties_csv()


def test_26():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv()
    var_7 = file_storage_.load_properties_csv(csv_path="BN")
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.append_properties_csv(records=var_7)
    assert var_9 == 0
    var_10 = file_storage_.load_properties_csv()
    var_11 = file_storage_.write_properties_csv(records=var_10)
    assert var_11 == 0
    var_12 = file_storage_.write_properties_csv(records=var_7)
    assert var_12 == 0
    var_13 = file_storage_.load_properties_csv()
    var_14 = file_storage_.write_properties_csv(records=var_13)
    assert var_14 == 0
    var_4.load_all()


def test_27():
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
    var_2 = file_storage_.load_properties_csv(csv_path="BN")
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.append_properties_csv(records=var_2)
    assert var_4 == 0
    var_5 = file_storage_.load_properties_csv()
    var_6 = file_storage_.write_properties_csv(records=var_5)
    assert var_6 == 0
    var_7 = file_storage_.write_properties_csv(records=var_2)
    assert var_7 == 0
    file_storage_.load_properties_csv()
    var_9 = file_storage_.load_properties_csv(csv_path="BN")
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.load_properties_csv(csv_path="BN")
    var_12 = file_storage_.write_properties_csv(records=var_11)
    assert var_12 == 0
    var_13 = file_storage_.append_properties_csv(records=var_11)
    assert var_13 == 0
    var_14 = file_storage_.JsonSourceRepository()
    assert isinstance(var_14, file_storage_.JsonSourceRepository)
    file_storage_.load_properties_csv()


def test_28():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_3 = var_2.load_all()
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.append_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.append_properties_csv(records=var_3)
    assert var_6 == 0
    var_7 = file_storage_.JsonSourceRepository()
    assert isinstance(var_7, file_storage_.JsonSourceRepository)
    var_7.load_all()
    file_storage_.load_properties_csv()
    var_10 = file_storage_.load_properties_csv()
    var_11 = file_storage_.write_properties_csv(records=var_10)
    assert var_11 == 0
    var_12 = file_storage_.load_properties_csv(csv_path="BN")
    var_13 = file_storage_.write_properties_csv(records=var_12)
    assert var_13 == 0
    var_14 = file_storage_.load_properties_csv(csv_path="BN")
    var_15 = file_storage_.write_properties_csv(records=var_14)
    assert var_15 == 0
    var_16 = file_storage_.load_properties_csv(csv_path="BN")
    var_17 = file_storage_.write_properties_csv(records=var_16)
    assert var_17 == 0
    var_18 = file_storage_.append_properties_csv(records=var_16)
    assert var_18 == 0
    var_19 = file_storage_.JsonSourceRepository()
    assert isinstance(var_19, file_storage_.JsonSourceRepository)
    var_20 = file_storage_.load_properties_csv(csv_path="BN")
    var_21 = file_storage_.write_properties_csv(records=var_20)
    assert var_21 == 0
    var_22 = file_storage_.append_properties_csv(records=var_20)
    assert var_22 == 0
    var_23 = file_storage_.load_properties_csv(csv_path="BN")
    var_24 = file_storage_.write_properties_csv(records=var_23)
    assert var_24 == 0
    var_25 = file_storage_.load_properties_csv()
    var_26 = file_storage_.write_properties_csv(records=var_25)
    assert var_26 == 0
    var_27 = file_storage_.JsonSourceRepository()
    assert isinstance(var_27, file_storage_.JsonSourceRepository)
    var_27.load_all()
    file_storage_.load_properties_csv()
    var_30 = file_storage_.load_properties_csv(csv_path="BN")
    var_31 = file_storage_.write_properties_csv(records=var_30)
    assert var_31 == 0
    var_32 = file_storage_.append_properties_csv(records=var_30)
    assert var_32 == 0
    var_33 = file_storage_.load_properties_csv()
    var_34 = file_storage_.write_properties_csv(records=var_33)
    assert var_34 == 0
    var_35 = file_storage_.write_properties_csv(records=var_30)
    assert var_35 == 0
    var_36 = file_storage_.load_properties_csv()
    var_37 = file_storage_.write_properties_csv(records=var_36)
    assert var_37 == 0
    var_38 = file_storage_.JsonSourceRepository()
    assert isinstance(var_38, file_storage_.JsonSourceRepository)
    var_38.load_all()
    var_40 = file_storage_.load_properties_csv()
    var_41 = file_storage_.append_properties_csv(records=var_40)
    assert var_41 == 0
    var_42 = file_storage_.append_properties_csv(records=var_33)
    assert var_42 == 0


def test_29():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv(csv_path="BN")
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    var_6 = file_storage_.load_properties_csv(csv_path="BN")
    var_7 = file_storage_.write_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.load_properties_csv()
    var_9 = file_storage_.write_properties_csv(records=var_8)
    assert var_9 == 0
    var_10 = file_storage_.JsonSourceRepository()
    assert isinstance(var_10, file_storage_.JsonSourceRepository)
    var_10.load_all()
    file_storage_.load_properties_csv()
    var_13 = file_storage_.load_properties_csv(csv_path="BN")
    var_14 = file_storage_.write_properties_csv(records=var_13)
    assert var_14 == 0
    var_15 = file_storage_.load_properties_csv(csv_path="BN")
    var_16 = file_storage_.write_properties_csv(records=var_15)
    assert var_16 == 0
    var_17 = file_storage_.append_properties_csv(records=var_15)
    assert var_17 == 0
    var_18 = file_storage_.JsonSourceRepository()
    assert isinstance(var_18, file_storage_.JsonSourceRepository)
    var_4.load_all()


def test_30():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    file_storage_.load_properties_csv()
    var_3 = file_storage_.load_properties_csv(csv_path="BN")
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.load_properties_csv()
    var_6 = file_storage_.write_properties_csv(records=var_5)
    assert var_6 == 0
    var_7 = file_storage_.JsonSourceRepository()
    assert isinstance(var_7, file_storage_.JsonSourceRepository)
    var_7.load_all()
    file_storage_.load_properties_csv()
    var_10 = file_storage_.load_properties_csv(csv_path="BN")
    var_11 = file_storage_.write_properties_csv(records=var_10)
    assert var_11 == 0
    var_12 = file_storage_.append_properties_csv(records=var_10)
    assert var_12 == 0
    var_13 = file_storage_.load_properties_csv()
    var_14 = file_storage_.write_properties_csv(records=var_13)
    assert var_14 == 0
    var_15 = file_storage_.write_properties_csv(records=var_10)
    assert var_15 == 0
    var_16 = file_storage_.load_properties_csv(csv_path="BN")
    var_17 = file_storage_.write_properties_csv(records=var_16)
    assert var_17 == 0
    var_18 = file_storage_.load_properties_csv(csv_path="BN")
    var_19 = file_storage_.write_properties_csv(records=var_18)
    assert var_19 == 0
    var_20 = file_storage_.append_properties_csv(records=var_18)
    assert var_20 == 0
    var_21 = file_storage_.JsonSourceRepository()
    assert isinstance(var_21, file_storage_.JsonSourceRepository)
    var_22 = file_storage_.load_properties_csv()
    var_23 = file_storage_.write_properties_csv(records=var_22)
    assert var_23 == 0
    var_24 = file_storage_.JsonSourceRepository()
    assert isinstance(var_24, file_storage_.JsonSourceRepository)
    var_25 = var_24.load_all()
    var_26 = file_storage_.load_properties_csv()
    var_27 = file_storage_.append_properties_csv(records=var_26)
    assert var_27 == 0
    var_28 = file_storage_.append_properties_csv(records=var_25)
    assert var_28 == 0
    var_29 = file_storage_.JsonSourceRepository()
    assert isinstance(var_29, file_storage_.JsonSourceRepository)


def test_31():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_3 = var_2.load_all()
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.append_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.append_properties_csv(records=var_3)
    assert var_6 == 0
    var_7 = file_storage_.JsonSourceRepository()
    assert isinstance(var_7, file_storage_.JsonSourceRepository)
    var_7.load_all()
    file_storage_.load_properties_csv()
    var_10 = file_storage_.load_properties_csv(csv_path="BN")
    var_11 = file_storage_.write_properties_csv(records=var_10)
    assert var_11 == 0
    var_12 = file_storage_.append_properties_csv(records=var_10)
    assert var_12 == 0
    var_13 = file_storage_.load_properties_csv()
    var_14 = file_storage_.write_properties_csv(records=var_13)
    assert var_14 == 0
    var_15 = file_storage_.write_properties_csv(records=var_10)
    assert var_15 == 0
    var_2.load_all()


def test_32():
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
    var_1 = file_storage_.load_properties_csv()
    var_2 = file_storage_.write_properties_csv(records=var_1)
    assert var_2 == 0
    var_3 = file_storage_.load_properties_csv()
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.JsonSourceRepository()
    assert isinstance(var_5, file_storage_.JsonSourceRepository)
    var_6 = var_5.load_all()
    var_7 = file_storage_.load_properties_csv()
    var_8 = file_storage_.append_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.append_properties_csv(records=var_6)
    assert var_9 == 0
    var_10 = file_storage_.load_properties_csv(csv_path="BN")
    var_11 = file_storage_.write_properties_csv(records=var_10)
    assert var_11 == 0
    var_12 = file_storage_.append_properties_csv(records=var_10)
    assert var_12 == 0
    var_13 = file_storage_.load_properties_csv(csv_path="BN")
    var_14 = file_storage_.write_properties_csv(records=var_13)
    assert var_14 == 0
    file_storage_.load_properties_csv()


def test_33():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv(csv_path="BN")
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.append_properties_csv(records=var_2)
    assert var_4 == 0
    var_5 = file_storage_.JsonSourceRepository()
    assert isinstance(var_5, file_storage_.JsonSourceRepository)
    var_6 = file_storage_.load_properties_csv(csv_path="BN")
    var_7 = file_storage_.write_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.load_properties_csv()
    var_9 = file_storage_.write_properties_csv(records=var_8)
    assert var_9 == 0
    var_10 = file_storage_.JsonSourceRepository()
    assert isinstance(var_10, file_storage_.JsonSourceRepository)
    var_10.load_all()
    file_storage_.load_properties_csv()
    var_13 = file_storage_.append_properties_csv(records=var_0)
    assert var_13 == 0


def test_34():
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


def test_35():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv()
    var_7 = file_storage_.load_properties_csv(csv_path="BN")
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.load_properties_csv(csv_path="BN")
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.append_properties_csv(records=var_9)
    assert var_11 == 0
    var_12 = file_storage_.JsonSourceRepository()
    assert isinstance(var_12, file_storage_.JsonSourceRepository)
    var_13 = file_storage_.JsonSourceRepository()
    assert isinstance(var_13, file_storage_.JsonSourceRepository)
    var_13.load_all()
    var_15 = file_storage_.JsonSourceRepository()
    assert isinstance(var_15, file_storage_.JsonSourceRepository)


def test_36():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.append_properties_csv(records=var_0)
    assert var_2 == 0
    var_3 = file_storage_.load_properties_csv()
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.write_properties_csv(records=var_0)
    assert var_5 == 0
    var_6 = file_storage_.load_properties_csv(csv_path="BN")
    var_7 = file_storage_.write_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.append_properties_csv(records=var_6)
    assert var_8 == 0
    var_9 = file_storage_.load_properties_csv()
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.JsonSourceRepository()
    assert isinstance(var_11, file_storage_.JsonSourceRepository)
    var_11.save_all(sources=var_0)


@pytest.mark.xfail(strict=True)
def test_37():
    file_storage_.JsonSourceRepository(file_path={"Description (optional): ": -42})


@pytest.mark.xfail(strict=True)
def test_38():
    file_storage_.append_properties_csv(records=complex(-1234.9, -2685.7035))


@pytest.mark.xfail(strict=True)
def test_39():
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
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    file_storage_.append_properties_csv(records=False)


@pytest.mark.xfail(strict=True)
def test_40():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    var_4.save_all(sources=var_4)


@pytest.mark.xfail(strict=True)
def test_41():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    file_storage_.append_properties_csv(records=var_0, csv_path=var_0)


@pytest.mark.xfail(strict=True)
def test_42():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_2.load_all()
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.write_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.load_properties_csv(csv_path="BN")
    var_7 = file_storage_.write_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.load_properties_csv()
    var_9 = file_storage_.write_properties_csv(records=var_8)
    assert var_9 == 0
    var_10 = file_storage_.JsonSourceRepository()
    assert isinstance(var_10, file_storage_.JsonSourceRepository)
    var_10.load_all()
    file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(
        records=var_10,
        csv_path={
            "\n    Read and validate property records from an uploaded CSV file.\n    Raises InvalidCsvFileError if the file is invalid, unreadable, or missing required columns.\n    ": "Gw9]"
        },
    )


@pytest.mark.xfail(strict=True)
def test_43():
    file_storage_.JsonSourceRepository(file_path=True)


def test_44():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    var_6 = file_storage_.load_properties_csv()
    var_7 = file_storage_.load_properties_csv()
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_4.save_all(sources=var_6)


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv()
    file_storage_.load_properties_csv()
    var_8 = file_storage_.load_properties_csv(csv_path="BN")
    var_9 = file_storage_.write_properties_csv(records=var_8)
    assert var_9 == 0
    var_10 = file_storage_.append_properties_csv(records=var_8)
    assert var_10 == 0
    var_11 = file_storage_.load_properties_csv(csv_path="BN")
    var_12 = file_storage_.write_properties_csv(records=var_11)
    assert var_12 == 0
    var_13 = file_storage_.append_properties_csv(records=var_11)
    assert var_13 == 0
    var_14 = file_storage_.load_properties_csv()
    var_15 = file_storage_.write_properties_csv(records=var_14)
    assert var_15 == 0
    var_16 = file_storage_.write_properties_csv(records=var_11)
    assert var_16 == 0
    var_17 = file_storage_.load_properties_csv()
    var_18 = file_storage_.write_properties_csv(records=var_17)
    assert var_18 == 0
    var_19 = file_storage_.JsonSourceRepository()
    assert isinstance(var_19, file_storage_.JsonSourceRepository)
    var_19.load_all()
    var_21 = file_storage_.load_properties_csv()
    var_22 = file_storage_.write_properties_csv(records=var_21)
    assert var_22 == 0
    var_23 = file_storage_.JsonSourceRepository()
    assert isinstance(var_23, file_storage_.JsonSourceRepository)
    var_23.load_all()
    var_25 = file_storage_.load_properties_csv()
    var_26 = file_storage_.append_properties_csv(records=var_25)
    assert var_26 == 0
    var_27 = file_storage_.load_properties_csv(csv_path="BN")
    var_28 = file_storage_.write_properties_csv(records=var_27)
    assert var_28 == 0
    file_storage_.write_properties_csv(records=var_22)


@pytest.mark.xfail(strict=True)
def test_46():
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
    var_2 = lambda *args, **kwargs: []
    file_storage_.append_properties_csv(records=var_2, csv_path=set())


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv()
    var_7 = file_storage_.load_properties_csv(csv_path="BN")
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.load_properties_csv(csv_path="BN")
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.append_properties_csv(records=var_9)
    assert var_11 == 0
    file_storage_.load_properties_csv()
    var_13 = file_storage_.load_properties_csv()
    var_14 = file_storage_.write_properties_csv(records=var_13)
    assert var_14 == 0
    var_15 = file_storage_.JsonSourceRepository()
    assert isinstance(var_15, file_storage_.JsonSourceRepository)
    var_15.load_all()
    var_17 = file_storage_.load_properties_csv()
    var_18 = file_storage_.append_properties_csv(records=var_17)
    assert var_18 == 0
    var_19 = file_storage_.load_properties_csv()
    var_20 = file_storage_.write_properties_csv(records=var_19)
    assert var_20 == 0
    var_21 = file_storage_.load_properties_csv(csv_path="BN")
    var_22 = file_storage_.write_properties_csv(records=var_21)
    assert var_22 == 0
    var_23 = file_storage_.append_properties_csv(records=var_21)
    assert var_23 == 0
    var_24 = file_storage_.load_properties_csv()
    var_25 = file_storage_.write_properties_csv(records=var_24)
    assert var_25 == 0
    var_26 = file_storage_.write_properties_csv(records=var_21)
    assert var_26 == 0
    var_15.save_all(sources="\n\tbQY0>$,}%fn")


@pytest.mark.xfail(strict=True)
def test_48():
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
    file_storage_.load_properties_csv()
    file_storage_.append_properties_csv(records=var_1, csv_path=var_1)


@pytest.mark.xfail(strict=True)
def test_49():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.JsonSourceRepository()
    assert isinstance(var_2, file_storage_.JsonSourceRepository)
    var_3 = var_2.load_all()
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.append_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.append_properties_csv(records=var_3)
    assert var_6 == 0
    var_7 = file_storage_.load_properties_csv()
    var_8 = file_storage_.write_properties_csv(records=var_7)
    assert var_8 == 0
    var_9 = file_storage_.load_properties_csv(csv_path="BN")
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.append_properties_csv(records=var_9)
    assert var_11 == 0
    var_12 = file_storage_.load_properties_csv(csv_path="BN")
    var_13 = file_storage_.write_properties_csv(records=var_12)
    assert var_13 == 0
    var_14 = file_storage_.load_properties_csv()
    var_15 = file_storage_.write_properties_csv(records=var_14)
    assert var_15 == 0
    var_16 = file_storage_.JsonSourceRepository()
    assert isinstance(var_16, file_storage_.JsonSourceRepository)
    var_16.load_all()
    file_storage_.load_properties_csv()
    var_19 = file_storage_.load_properties_csv(csv_path="BN")
    var_20 = file_storage_.write_properties_csv(records=var_19)
    assert var_20 == 0
    var_21 = lambda *args, **kwargs: [1000, 521.6]
    file_storage_.append_properties_csv(records=var_21)


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv(csv_path="BN")
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.append_properties_csv(records=var_2)
    assert var_4 == 0
    var_5 = file_storage_.JsonSourceRepository()
    assert isinstance(var_5, file_storage_.JsonSourceRepository)
    var_6 = file_storage_.load_properties_csv()
    var_7 = file_storage_.write_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.JsonSourceRepository()
    assert isinstance(var_8, file_storage_.JsonSourceRepository)
    var_9 = var_8.load_all()
    var_10 = file_storage_.load_properties_csv()
    var_11 = file_storage_.append_properties_csv(records=var_10)
    assert var_11 == 0
    var_12 = file_storage_.append_properties_csv(records=var_9)
    assert var_12 == 0
    var_13 = file_storage_.load_properties_csv()
    var_14 = file_storage_.write_properties_csv(records=var_13)
    assert var_14 == 0
    var_15 = file_storage_.JsonSourceRepository()
    assert isinstance(var_15, file_storage_.JsonSourceRepository)
    var_15.load_all()
    var_17 = file_storage_.load_properties_csv()
    var_18 = file_storage_.append_properties_csv(records=var_17)
    assert var_18 == 0
    var_19 = file_storage_.load_properties_csv(csv_path="BN")
    var_20 = file_storage_.write_properties_csv(records=var_19)
    assert var_20 == 0
    var_21 = file_storage_.load_properties_csv(csv_path="BN")
    var_22 = file_storage_.write_properties_csv(records=var_21)
    assert var_22 == 0
    var_23 = file_storage_.load_properties_csv()
    var_24 = file_storage_.write_properties_csv(records=var_23)
    assert var_24 == 0
    var_25 = file_storage_.JsonSourceRepository()
    assert isinstance(var_25, file_storage_.JsonSourceRepository)
    var_25.load_all()
    file_storage_.load_properties_csv()
    var_28 = file_storage_.load_properties_csv()
    var_29 = file_storage_.write_properties_csv(records=var_28)
    assert var_29 == 0
    var_30 = file_storage_.JsonSourceRepository()
    assert isinstance(var_30, file_storage_.JsonSourceRepository)
    var_30.load_all()
    var_32 = file_storage_.load_properties_csv(csv_path="BN")
    var_33 = file_storage_.write_properties_csv(records=var_32)
    assert var_33 == 0
    var_34 = file_storage_.append_properties_csv(records=var_32)
    assert var_34 == 0
    var_35 = file_storage_.load_properties_csv(csv_path="BN")
    var_36 = file_storage_.write_properties_csv(records=var_35)
    assert var_36 == 0
    var_37 = file_storage_.append_properties_csv(records=var_35)
    assert var_37 == 0
    var_38 = file_storage_.load_properties_csv()
    var_39 = file_storage_.write_properties_csv(records=var_38)
    assert var_39 == 0
    var_40 = file_storage_.write_properties_csv(records=var_35)
    assert var_40 == 0
    file_storage_.load_properties_csv()
    file_storage_.write_properties_csv(records=var_34, csv_path=var_14)


@pytest.mark.xfail(strict=True)
def test_51():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.append_properties_csv(records=var_0)
    assert var_2 == 0
    var_3 = file_storage_.load_properties_csv()
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.write_properties_csv(records=var_0)
    assert var_5 == 0
    var_6 = file_storage_.load_properties_csv(csv_path="BN")
    var_7 = file_storage_.write_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.load_properties_csv()
    var_9 = file_storage_.write_properties_csv(records=var_8)
    assert var_9 == 0
    file_storage_.append_properties_csv(records=-2237.27, csv_path=None)


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.append_properties_csv(records=var_0)
    assert var_2 == 0
    var_3 = file_storage_.load_properties_csv()
    var_4 = file_storage_.write_properties_csv(records=var_3)
    assert var_4 == 0
    var_5 = file_storage_.write_properties_csv(records=var_0)
    assert var_5 == 0
    var_6 = file_storage_.load_properties_csv(csv_path="BN")
    var_7 = file_storage_.write_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.append_properties_csv(records=var_6)
    assert var_8 == 0
    var_9 = file_storage_.JsonSourceRepository()
    assert isinstance(var_9, file_storage_.JsonSourceRepository)
    var_9.load_all()
    var_11 = file_storage_.load_properties_csv()
    var_12 = file_storage_.write_properties_csv(records=var_11)
    assert var_12 == 0
    file_storage_.load_properties_csv()
    var_14 = file_storage_.load_properties_csv(csv_path="BN")
    var_15 = file_storage_.write_properties_csv(records=var_14)
    assert var_15 == 0
    var_16 = file_storage_.load_properties_csv()
    var_17 = file_storage_.write_properties_csv(records=var_16)
    assert var_17 == 0
    var_18 = file_storage_.JsonSourceRepository()
    assert isinstance(var_18, file_storage_.JsonSourceRepository)
    var_18.load_all()
    var_20 = file_storage_.load_properties_csv()
    var_21 = file_storage_.append_properties_csv(records=var_20)
    assert var_21 == 0
    var_22 = file_storage_.load_properties_csv(csv_path="BN")
    var_23 = file_storage_.write_properties_csv(records=var_22)
    assert var_23 == 0
    var_24 = file_storage_.load_properties_csv()
    var_25 = file_storage_.write_properties_csv(records=var_24)
    assert var_25 == 0
    var_26 = file_storage_.JsonSourceRepository()
    assert isinstance(var_26, file_storage_.JsonSourceRepository)
    var_26.load_all()
    file_storage_.load_properties_csv()
    var_29 = file_storage_.load_properties_csv()
    var_30 = file_storage_.write_properties_csv(records=var_29)
    assert var_30 == 0
    var_31 = file_storage_.JsonSourceRepository()
    assert isinstance(var_31, file_storage_.JsonSourceRepository)
    var_32 = var_31.load_all()
    var_33 = file_storage_.load_properties_csv()
    var_34 = file_storage_.append_properties_csv(records=var_33)
    assert var_34 == 0
    var_35 = file_storage_.append_properties_csv(records=var_32)
    assert var_35 == 0
    var_18.save_all(sources=None)


@pytest.mark.xfail(strict=True)
def test_53():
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
    var_1 = file_storage_.load_properties_csv(csv_path="BN")
    var_2 = file_storage_.write_properties_csv(records=var_1)
    assert var_2 == 0
    var_3 = file_storage_.append_properties_csv(records=var_1)
    assert var_3 == 0
    var_4 = file_storage_.load_properties_csv()
    var_5 = file_storage_.write_properties_csv(records=var_4)
    assert var_5 == 0
    var_6 = file_storage_.JsonSourceRepository()
    assert isinstance(var_6, file_storage_.JsonSourceRepository)
    var_6.load_all()
    var_8 = file_storage_.load_properties_csv()
    var_9 = file_storage_.append_properties_csv(records=var_8)
    assert var_9 == 0
    var_10 = file_storage_.load_properties_csv(csv_path="BN")
    var_11 = file_storage_.write_properties_csv(records=var_10)
    assert var_11 == 0
    var_12 = file_storage_.load_properties_csv(csv_path="BN")
    var_13 = file_storage_.write_properties_csv(records=var_12)
    assert var_13 == 0
    var_14 = file_storage_.append_properties_csv(records=var_12)
    assert var_14 == 0
    var_15 = file_storage_.JsonSourceRepository()
    assert isinstance(var_15, file_storage_.JsonSourceRepository)
    var_16 = file_storage_.load_properties_csv(csv_path="BN")
    var_17 = file_storage_.write_properties_csv(records=var_16)
    assert var_17 == 0
    var_18 = file_storage_.append_properties_csv(records=var_16)
    assert var_18 == 0
    var_19 = file_storage_.load_properties_csv()
    var_20 = file_storage_.write_properties_csv(records=var_19)
    assert var_20 == 0
    var_21 = file_storage_.write_properties_csv(records=var_16)
    assert var_21 == 0
    file_storage_.append_properties_csv(
        records=b"S\x8d\xa5\xf7\xed\xf8\x8fs\xbb\x9e\xbe2U\xd1\x01e\xa8\xb9"
    )


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv(csv_path="BN")
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.append_properties_csv(records=var_2)
    assert var_4 == 0
    var_5 = file_storage_.JsonSourceRepository()
    assert isinstance(var_5, file_storage_.JsonSourceRepository)
    var_6 = file_storage_.load_properties_csv(csv_path="BN")
    var_7 = file_storage_.write_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.JsonSourceRepository()
    assert isinstance(var_8, file_storage_.JsonSourceRepository)
    var_8.load_all()
    var_10 = file_storage_.JsonSourceRepository()
    assert isinstance(var_10, file_storage_.JsonSourceRepository)
    var_11 = abs
    file_storage_.write_properties_csv(records=var_11)


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = file_storage_.load_properties_csv(csv_path="BN")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_4.load_all()
    file_storage_.load_properties_csv()
    var_7 = file_storage_.JsonSourceRepository()
    assert isinstance(var_7, file_storage_.JsonSourceRepository)
    var_8 = file_storage_.load_properties_csv(csv_path="BN")
    var_9 = file_storage_.write_properties_csv(records=var_8)
    assert var_9 == 0
    var_10 = file_storage_.append_properties_csv(records=var_8)
    assert var_10 == 0
    var_11 = file_storage_.load_properties_csv()
    var_12 = file_storage_.write_properties_csv(records=var_11)
    assert var_12 == 0
    var_13 = file_storage_.write_properties_csv(records=var_8)
    assert var_13 == 0
    var_14 = file_storage_.load_properties_csv(csv_path="BN")
    var_15 = file_storage_.write_properties_csv(records=var_14)
    assert var_15 == 0
    var_16 = file_storage_.append_properties_csv(records=var_14)
    assert var_16 == 0
    var_17 = file_storage_.load_properties_csv()
    var_18 = file_storage_.write_properties_csv(records=var_17)
    assert var_18 == 0
    var_19 = file_storage_.JsonSourceRepository()
    assert isinstance(var_19, file_storage_.JsonSourceRepository)
    var_20 = var_19.load_all()
    var_21 = file_storage_.load_properties_csv()
    var_22 = file_storage_.append_properties_csv(records=var_21)
    assert var_22 == 0
    var_23 = file_storage_.append_properties_csv(records=var_20)
    assert var_23 == 0
    var_24 = file_storage_.load_properties_csv()
    var_25 = file_storage_.write_properties_csv(records=var_24)
    assert var_25 == 0
    var_26 = file_storage_.JsonSourceRepository()
    assert isinstance(var_26, file_storage_.JsonSourceRepository)
    var_26.load_all()
    var_28 = file_storage_.load_properties_csv()
    var_29 = file_storage_.append_properties_csv(records=var_28)
    assert var_29 == 0
    var_30 = file_storage_.JsonSourceRepository()
    assert isinstance(var_30, file_storage_.JsonSourceRepository)
    var_30.load_all()
    file_storage_.load_properties_csv()
    var_33 = file_storage_.load_properties_csv()
    var_34 = file_storage_.write_properties_csv(records=var_33)
    assert var_34 == 0
    var_35 = lambda *args, **kwargs: 3044
    var_7.save_all(sources=var_35)


@pytest.mark.xfail(strict=True)
def test_56():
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
    var_1 = file_storage_.write_properties_csv(records=var_0)
    assert var_1 == 0
    var_2 = file_storage_.load_properties_csv()
    var_3 = file_storage_.write_properties_csv(records=var_2)
    assert var_3 == 0
    var_4 = file_storage_.JsonSourceRepository()
    assert isinstance(var_4, file_storage_.JsonSourceRepository)
    var_5 = var_4.load_all()
    var_6 = file_storage_.load_properties_csv()
    var_7 = file_storage_.append_properties_csv(records=var_6)
    assert var_7 == 0
    var_8 = file_storage_.append_properties_csv(records=var_5)
    assert var_8 == 0
    var_9 = file_storage_.load_properties_csv(csv_path="BN")
    var_10 = file_storage_.write_properties_csv(records=var_9)
    assert var_10 == 0
    var_11 = file_storage_.load_properties_csv()
    var_12 = file_storage_.write_properties_csv(records=var_11)
    assert var_12 == 0
    var_13 = file_storage_.JsonSourceRepository()
    assert isinstance(var_13, file_storage_.JsonSourceRepository)
    var_13.load_all()
    file_storage_.load_properties_csv()
    var_16 = file_storage_.load_properties_csv()
    var_17 = file_storage_.write_properties_csv(records=var_16)
    assert var_17 == 0
    var_18 = file_storage_.JsonSourceRepository()
    assert isinstance(var_18, file_storage_.JsonSourceRepository)
    var_18.load_all()
    var_20 = file_storage_.load_properties_csv()
    var_21 = file_storage_.append_properties_csv(records=var_20)
    assert var_21 == 0
    var_22 = file_storage_.load_properties_csv(csv_path="BN")
    var_23 = file_storage_.write_properties_csv(records=var_22)
    assert var_23 == 0
    var_24 = file_storage_.append_properties_csv(records=var_22)
    assert var_24 == 0
    var_25 = file_storage_.load_properties_csv()
    var_26 = file_storage_.write_properties_csv(records=var_25)
    assert var_26 == 0
    var_27 = file_storage_.write_properties_csv(records=var_22)
    assert var_27 == 0
    var_28 = file_storage_.load_properties_csv(csv_path="BN")
    var_29 = file_storage_.write_properties_csv(records=var_28)
    assert var_29 == 0
    var_30 = file_storage_.load_properties_csv(csv_path="BN")
    var_31 = file_storage_.write_properties_csv(records=var_30)
    assert var_31 == 0
    var_32 = file_storage_.append_properties_csv(records=var_30)
    assert var_32 == 0
    var_33 = file_storage_.JsonSourceRepository()
    assert isinstance(var_33, file_storage_.JsonSourceRepository)
    var_33.load_all()
    file_storage_.append_properties_csv(records=var_8, csv_path=1.0)
