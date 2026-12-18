# ==============================================================================
# File: test/white_box/test_file_storage.py
# Purpose: Pynguin white-box branch-coverage tests (--algorithm DYNAMOSA) for src/file_storage.py.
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
        x = 42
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
    _pynguin_random.seed(42)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(42)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = file_storage_.JsonSourceRepository()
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


@pytest.mark.xfail(strict=True)
def test_1():
    var_39 = file_storage_.JsonSourceRepository(file_path="bedrooms<_")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_40 = var_39.load_all()
    var_39.save_all(sources=var_40)


def test_2():
    var_26 = file_storage_.append_properties_csv(records=[])
    assert var_26 == 0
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
def test_3():
    file_storage_.append_properties_csv(records=["summary"])


def test_4():
    file_storage_.JsonSourceRepository()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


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


@pytest.mark.xfail(strict=True)
def test_6():
    var_27 = file_storage_.JsonSourceRepository()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_29 = file_storage_.load_properties_csv()
    file_storage_.write_properties_csv(records=var_29)
    var_27.save_all(sources=var_29)


def test_7():
    var_13 = file_storage_.write_properties_csv(records=[])
    assert var_13 == 0
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_8():
    var_13 = file_storage_.write_properties_csv(records="WhX")
    assert var_13 == 3
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_9():
    var_16 = file_storage_.load_properties_csv()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    file_storage_.JsonSourceRepository()
    var_28 = file_storage_.append_properties_csv(records=var_16)
    assert var_28 == 3


def test_10():
    var_25 = file_storage_.load_properties_csv()
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    file_storage_.write_properties_csv(records=var_25)


def test_11():
    file_storage_.load_properties_csv(csv_path="sig:")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_12():
    var_27 = file_storage_.JsonSourceRepository(file_path="\r\x0b")
    assert file_storage_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_27.load_all()


@pytest.mark.xfail(strict=True)
def test_13():
    file_storage_.append_properties_csv(
        records=[-335.83],
        csv_path="Per-Source Results:)Removed source ')\n         PROPERTY DATA COLLECTION & SOURCE MANAGEMENT          \n)data-property-id",
    )


@pytest.mark.xfail(strict=True)
def test_14():
    file_storage_.write_properties_csv(
        records=["lMj^t\rNe(\x0beKU.XUQA"], csv_path="+{3?>DWLIkp\n1\x0c"
    )
