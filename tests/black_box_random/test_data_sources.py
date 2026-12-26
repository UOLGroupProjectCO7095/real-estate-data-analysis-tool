# ==============================================================================
# File: test/black_box/test_data_sources.py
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
        x = 1798235002792624600
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import InvalidSourceDataError
import sys
import src.data_sources

data_sources_ = sys.modules["src.data_sources"]


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1798235002792624600)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1798235002792624600)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."


def test_1():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )


def test_2():
    data_sources_.utc_now_iso()


def test_3():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )


def test_4():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()


def test_5():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()


def test_6():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()


def test_7():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()


def test_8():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()


def test_9():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"


def test_10():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = "schedule_name"
    assert var_14 == "schedule_name"
    var_15 = data_sources_.validate_name(name=var_14)
    assert var_15 == "schedule_name"
    data_sources_.validate_name(name=var_4)


def test_11():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = "schedule_name"
    assert var_6 == "schedule_name"
    var_7 = data_sources_.validate_name(name=var_6)
    assert var_7 == "schedule_name"
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()


def test_12():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_4.list_sources()


def test_13():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_10 = "schedule_name"
    assert var_10 == "schedule_name"
    var_11 = data_sources_.validate_name(name=var_10)
    assert var_11 == "schedule_name"
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.format_sources_table(sources=var_1)
    assert var_16 == "No property data sources found."


def test_14():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)


def test_15():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = "schedule_name"
    assert var_10 == "schedule_name"
    var_11 = data_sources_.validate_name(name=var_10)
    assert var_11 == "schedule_name"
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_19)
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = data_sources_.DataSourceManager()
    assert isinstance(var_25, data_sources_.DataSourceManager)
    assert (
        f"{type(var_25.repository).__module__}.{type(var_25.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = var_27.list_sources()
    var_29 = data_sources_.DataSourceManager.format_sources_table(sources=var_28)
    assert var_29 == "No property data sources found."
    data_sources_.utc_now_iso()


def test_16():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager(repository=-2261)
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert var_19.repository == -2261


def test_17():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = var_20.list_sources()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_21)
    assert var_22 == "No property data sources found."
    var_23 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_23)
    var_25 = data_sources_.DataSourceManager()
    assert isinstance(var_25, data_sources_.DataSourceManager)
    assert (
        f"{type(var_25.repository).__module__}.{type(var_25.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_26 = var_25.list_sources()
    var_27 = data_sources_.DataSourceManager.format_sources_table(sources=var_26)
    assert var_27 == "No property data sources found."
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_29 = data_sources_.DataSourceManager()
    assert isinstance(var_29, data_sources_.DataSourceManager)
    assert (
        f"{type(var_29.repository).__module__}.{type(var_29.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_30 = var_20.format_sources_table(sources=var_9)
    assert var_30 == "No property data sources found."


def test_18():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = "schedule_name"
    assert var_5 == "schedule_name"
    var_6 = data_sources_.validate_name(name=var_5)
    assert var_6 == "schedule_name"
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_14)
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )


def test_19():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_6 == "No property data sources found."


def test_20():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_21 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_21 == "No property data sources found."
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_23 = var_22.list_sources()
    var_24 = data_sources_.DataSourceManager.format_sources_table(sources=var_23)
    assert var_24 == "No property data sources found."
    var_25 = data_sources_.DataSourceManager()
    assert isinstance(var_25, data_sources_.DataSourceManager)
    assert (
        f"{type(var_25.repository).__module__}.{type(var_25.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = var_26.list_sources()
    var_28 = data_sources_.DataSourceManager.format_sources_table(sources=var_27)
    assert var_28 == "No property data sources found."
    var_29 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_29)
    data_sources_.utc_now_iso()
    var_32 = data_sources_.DataSourceManager()
    assert isinstance(var_32, data_sources_.DataSourceManager)
    assert (
        f"{type(var_32.repository).__module__}.{type(var_32.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_33 = var_32.list_sources()
    var_34 = data_sources_.DataSourceManager.format_sources_table(sources=var_33)
    assert var_34 == "No property data sources found."
    var_35 = "schedule_name"
    assert var_35 == "schedule_name"
    var_36 = data_sources_.validate_name(name=var_35)
    assert var_36 == "schedule_name"
    var_37 = var_7.format_sources_table(sources=var_23)
    assert var_37 == "No property data sources found."


def test_21():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_11 = 1.0
    assert var_11 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_4.list_sources(active_only=b"\x0f", min_reliability=var_11)


def test_22():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()


def test_23():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_8.format_sources_table(sources=set())
    assert var_13 == "No property data sources found."


def test_24():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = var_23.list_sources()
    var_25 = data_sources_.DataSourceManager.format_sources_table(sources=var_24)
    assert var_25 == "No property data sources found."
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = var_27.list_sources()
    var_29 = data_sources_.DataSourceManager.format_sources_table(sources=var_28)
    assert var_29 == "No property data sources found."
    var_30 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_30)
    var_32 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_32 == "No property data sources found."


def test_25():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = "schedule_name"
    assert var_13 == "schedule_name"
    var_14 = data_sources_.validate_name(name=var_13)
    assert var_14 == "schedule_name"
    var_0.list_sources()


def test_26():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_14)
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_16 == "No property data sources found."


def test_27():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_11 = "schedule_name"
    assert var_11 == "schedule_name"
    var_12 = data_sources_.validate_name(name=var_11)
    assert var_12 == "schedule_name"
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_20)
    data_sources_.utc_now_iso()
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = var_23.list_sources()
    var_25 = data_sources_.DataSourceManager.format_sources_table(sources=var_24)
    assert var_25 == "No property data sources found."
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_29 = data_sources_.DataSourceManager.format_sources_table(sources=var_24)
    assert var_29 == "No property data sources found."
    var_30 = data_sources_.DataSourceManager()
    assert isinstance(var_30, data_sources_.DataSourceManager)
    assert (
        f"{type(var_30.repository).__module__}.{type(var_30.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_31 = var_30.list_sources()
    var_32 = data_sources_.DataSourceManager.format_sources_table(sources=var_31)
    assert var_32 == "No property data sources found."
    var_33 = data_sources_.DataSourceManager()
    assert isinstance(var_33, data_sources_.DataSourceManager)
    assert (
        f"{type(var_33.repository).__module__}.{type(var_33.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_34 = data_sources_.DataSourceManager()
    assert isinstance(var_34, data_sources_.DataSourceManager)
    assert (
        f"{type(var_34.repository).__module__}.{type(var_34.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_35 = var_34.list_sources()
    var_36 = data_sources_.DataSourceManager.format_sources_table(sources=var_35)
    assert var_36 == "No property data sources found."
    var_37 = data_sources_.DataSourceManager()
    assert isinstance(var_37, data_sources_.DataSourceManager)
    assert (
        f"{type(var_37.repository).__module__}.{type(var_37.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_38 = var_37.list_sources()
    var_39 = data_sources_.DataSourceManager.format_sources_table(sources=var_38)
    assert var_39 == "No property data sources found."
    var_40 = data_sources_.DataSourceManager()
    assert isinstance(var_40, data_sources_.DataSourceManager)
    assert (
        f"{type(var_40.repository).__module__}.{type(var_40.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_41 = data_sources_.DataSourceManager()
    assert isinstance(var_41, data_sources_.DataSourceManager)
    assert (
        f"{type(var_41.repository).__module__}.{type(var_41.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_42 = var_41.list_sources()
    var_43 = data_sources_.DataSourceManager.format_sources_table(sources=var_42)
    assert var_43 == "No property data sources found."
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()


def test_28():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = "schedule_name"
    assert var_20 == "schedule_name"
    var_21 = data_sources_.validate_name(name=var_20)
    assert var_21 == "schedule_name"
    data_sources_.utc_now_iso()


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = "\n              AUTOMATED COLLECTION SCHEDULING (SPRINT 03)             \n"
    assert (
        var_0
        == "\n              AUTOMATED COLLECTION SCHEDULING (SPRINT 03)             \n"
    )
    var_1 = [var_0, 14, "M*ms\x0cL]Ne", 2360, True]
    var_2 = data_sources_.validate_location
    data_sources_.DataSource(
        name=var_0, source_type=var_1, location=var_2, source_id=True
    )


def test_30():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data={})


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = "attempt_count"
    assert var_1 == "attempt_count"
    var_2 = -1606.61
    assert var_2 == pytest.approx(-1606.61, abs=0.01, rel=0.01)
    var_0.add_source(
        name=var_0,
        source_type=var_0,
        location=var_1,
        reliability_score=var_2,
        metadata=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = "studio flat"
    assert var_0 == "studio flat"
    var_1 = "Path to JSON collection history file (default: "
    assert var_1 == "Path to JSON collection history file (default: "
    data_sources_.DataSource(
        name=None, source_type={}, location=None, source_id=var_0, updated_at=var_1
    )


@pytest.mark.xfail(strict=True)
def test_33():
    var_2 = "kJVc"
    assert var_2 == "kJVc"
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = "O$c"
    assert var_4 == "O$c"
    var_3.update_source(identifier=var_4)


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = lambda *args, **kwargs: True
    var_1 = "{GJ~hUw&PTF|"
    assert var_1 == "{GJ~hUw&PTF|"
    data_sources_.DataSource(
        name=var_0, source_type=32, location=var_1, reliability_score=var_0
    )


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = "Leicester %H:%M:%S"
    assert var_1 == "Leicester %H:%M:%S"
    var_2 = data_sources_.SourceRepository
    var_0.add_source(name=var_1, source_type=var_1, location=var_2)


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = "--activity-type- below threshold -scheduled_collection-Register source as inactive initially."
    assert (
        var_1
        == "--activity-type- below threshold -scheduled_collection-Register source as inactive initially."
    )
    var_0.get_source(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = 'A5*"1/B;<I9^>\x0c0U'
    assert var_1 == 'A5*"1/B;<I9^>\x0c0U'
    var_0.get_source(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = data_sources_.DataSourceManager(repository=[-1882.47, ">t$"])
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert var_0.repository == [-1882.47, ">t$"]
    var_0.get_source(identifier=-211)


def test_39():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=[False])


@pytest.mark.xfail(strict=True)
def test_40():
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_41():
    var_0 = data_sources_.DataSourceManager(repository=set())
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert var_0.repository == set()
    var_1 = "-\x0b#;%!\x0bW="
    assert var_1 == "-\x0b#;%!\x0bW="
    var_0.update_source(identifier=var_1, reliability_score={"UNKNOWN": 0})


@pytest.mark.xfail(strict=True)
def test_42():
    data_sources_.SourceRepository(*[])


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = data_sources_.DataSourceManager(repository=None)
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = "1\x0cf"
    assert var_1 == "1\x0cf"
    var_0.remove_source(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_44():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = "H`Y8\nyZ@r/<AI\nho"
    assert var_1 == "H`Y8\nyZ@r/<AI\nho"
    var_0.remove_source(identifier=var_1)


def test_45():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=b"\xe5\xb4\x014\xf6d")


def test_46():
    var_0 = lambda *args, **kwargs: True
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_0)


@pytest.mark.xfail(strict=True)
def test_47():
    data_sources_.DataSourceManager.format_source_details(
        source=complex(1615.93, -1357.7)
    )


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_0.list_sources(source_type=4042.75)


def test_50():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=None)


@pytest.mark.xfail(strict=True)
def test_51():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = False
    assert var_7 is False
    var_8 = "TG\t8VGBm}4K9%"
    assert var_8 == "TG\t8VGBm}4K9%"
    var_9 = "%Z!{Hb"
    assert var_9 == "%Z!{Hb"
    data_sources_.DataSource(
        name=var_2,
        source_type=set(),
        location=var_5,
        description=var_6,
        reliability_score=-400.46,
        is_active=var_7,
        metadata={True, 146.24, 469.85},
        source_id=[48.77],
        created_at=var_8,
        updated_at=var_9,
    )


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = " (persisted: "
    assert var_4 == " (persisted: "
    var_0.remove_source(identifier=var_4)


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_5 = "*K)nQT~9YxE"
    assert var_5 == "*K)nQT~9YxE"
    var_3.get_source(identifier=var_5)


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = "f!\x0cT"
    assert var_4 == "f!\x0cT"
    var_3.add_source(name=[], source_type=-829, location=True, description=var_4)


@pytest.mark.xfail(strict=True)
def test_55():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = lambda *args, **kwargs: False
    var_4.update_source(identifier=var_5)


def test_56():
    var_0 = data_sources_.SourceType
    assert f"{type(var_0).__module__}.{type(var_0).__qualname__}" == "enum.EnumType"
    assert len(var_0) == 5
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_0)


@pytest.mark.xfail(strict=True)
def test_57():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = lambda *args, **kwargs: 'H@{O7Bgg!).MZF""'
    var_6 = [var_2]
    data_sources_.DataSource(
        name=var_5, source_type=var_6, location=var_5, description=var_5, metadata=True
    )


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.UUID(bytes=var_4, version=var_0)


def test_59():
    var_0 = data_sources_.utc_now_iso()
    var_1 = [var_0, var_0, var_0, -1, 2898.41]
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_location(location=None, source_type=var_1)


@pytest.mark.xfail(strict=True)
def test_60():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7.list_sources(source_type={'3[3ZP5Pk"\r*qkJm7'}, min_reliability=-943)


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = data_sources_.DataSourceManager(repository=[True, -1036.88, 5875])
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert var_0.repository == [True, -1036.88, 5875]
    var_0.get_source(identifier=var_0)


@pytest.mark.xfail(strict=True)
def test_62():
    var_0 = data_sources_.DataSourceManager(repository=[1000000.0, 100])
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert var_0.repository == [1000000.0, 100]
    var_1 = "6~"
    assert var_1 == "6~"
    var_0.get_source(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_63():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_5.list_sources(source_type=["w:N5GzX{N/", False])


def test_64():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = lambda *args, **kwargs: "PD\nM@\\A"
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_8)


@pytest.mark.xfail(strict=True)
def test_65():
    var_0 = data_sources_.utc_now_iso()
    var_1 = bool
    var_2 = data_sources_.DataSourceManager(repository=var_1)
    assert isinstance(var_2, data_sources_.DataSourceManager)
    var_3 = -2080.59
    assert var_3 == pytest.approx(-2080.59, abs=0.01, rel=0.01)
    var_2.add_source(
        name=var_0,
        source_type=complex(2891.6056392, -3666.984),
        location=var_1,
        reliability_score=var_3,
    )


@pytest.mark.xfail(strict=True)
def test_66():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    data_sources_.SourceRepository()


def test_67():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_name(name=[-719.15, True])


@pytest.mark.xfail(strict=True)
def test_68():
    var_1 = "\\@"
    assert var_1 == "\\@"
    var_2 = data_sources_.DataSourceManager(
        repository=b"i6\xc7\xed\x05\xaa\x12\x90\x9a\xf8/\x89C\t"
    )
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert var_2.repository == b"i6\xc7\xed\x05\xaa\x12\x90\x9a\xf8/\x89C\t"
    var_2.get_source(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = ""
    assert var_0 == ""
    var_1 = []
    data_sources_.DataSource(
        name=var_0,
        source_type=var_1,
        location=var_0,
        reliability_score=var_1,
        metadata=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_70():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.DataSource(name=var_3, source_type=set(), location=var_2)


@pytest.mark.xfail(strict=True)
def test_71():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.SourceRepository()


def test_72():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=b"\xce\x1a \xd9\xab\x0c")


@pytest.mark.xfail(strict=True)
def test_73():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = lambda *args, **kwargs: -1385
    var_3.add_source(
        name=True,
        source_type=var_5,
        location=False,
        description=var_3,
        is_active=b"\x8e#p\x8f{\xde\xcf\xca \x1a\x98\xbdw\x06\x92",
        metadata=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_74():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.DataSourceManager.format_sources_table(sources=var_4)


@pytest.mark.xfail(strict=True)
def test_75():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_6.add_source(name=True, source_type=var_6, location=43)


@pytest.mark.xfail(strict=True)
def test_76():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_3.remove_source(identifier="URU7F&")


@pytest.mark.xfail(strict=True)
def test_77():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.SourceRepository(*var_10)


@pytest.mark.xfail(strict=True)
def test_78():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = lambda *args, **kwargs: -3569
    var_12.add_source(
        name=var_13,
        source_type=b"\xe9\x05\xb1\x95I",
        location=var_8,
        description=var_13,
    )


def test_79():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_2)


@pytest.mark.xfail(strict=True)
def test_80():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_81():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_8.update_source(identifier=var_2, name=True)


def test_82():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_2)


@pytest.mark.xfail(strict=True)
def test_83():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = "QRlMM"
    assert var_8 == "QRlMM"
    var_5.update_source(identifier=var_8, name=None, source_type=3, description=var_5)


@pytest.mark.xfail(strict=True)
def test_84():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = False
    assert var_5 is False
    var_6 = lambda *args, **kwargs: "02u7"
    var_3.list_sources(active_only=var_5, source_type=var_6)


@pytest.mark.xfail(strict=True)
def test_85():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = lambda *args, **kwargs: 1644
    var_0.update_source(identifier=True, name=var_1)


@pytest.mark.xfail(strict=True)
def test_86():
    var_0 = data_sources_.DataSourceManager(
        repository=complex(-2763.0773259, 2853.318294)
    )
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert var_0.repository == (-2763.0773259 + 2853.318294j)
    var_1 = "Failed to read sources file '"
    assert var_1 == "Failed to read sources file '"
    var_0.get_source(identifier=var_1)


def test_87():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(
            score='Active? [Y/n] (default Y): ::\': expected {"schedules": [...]}.:max_retries must be an integer >= 1.'
        )


def test_88():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=1673)


@pytest.mark.xfail(strict=True)
def test_89():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.SourceRepository(*var_1)


def test_90():
    var_0 = dict
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_0)


@pytest.mark.xfail(strict=True)
def test_91():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_92():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = lambda *args, **kwargs: True
    var_11.update_source(
        identifier=var_12, source_type=set(), reliability_score=var_12, metadata=var_10
    )


@pytest.mark.xfail(strict=True)
def test_93():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    data_sources_.SourceRepository(*var_13, **complex(-2219.0, 1845.25))


@pytest.mark.xfail(strict=True)
def test_94():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_15 = data_sources_.SourceType
    assert f"{type(var_15).__module__}.{type(var_15).__qualname__}" == "enum.EnumType"
    assert len(var_15) == 5
    var_3.remove_source(identifier=var_15)


def test_95():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_location(
            location=b"\xa5l\x95\x1d\x92\x0e\xc6%\rg\xb6W^{\xdcn\xf0$\xa2",
            source_type=None,
        )


@pytest.mark.xfail(strict=True)
def test_96():
    var_0 = data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = "Unsupported URL scheme ,Optional retry attempt cap override.,Properties Collected : ,7"
    assert (
        var_4
        == "Unsupported URL scheme ,Optional retry attempt cap override.,Properties Collected : ,7"
    )
    var_5 = [-1538, "4 cFl;^+.V(z(J"]
    var_6 = "=l><o)IDj]"
    assert var_6 == "=l><o)IDj]"
    data_sources_.DataSource(
        name=var_4, source_type=var_5, location=var_0, source_id=var_6
    )


@pytest.mark.xfail(strict=True)
def test_97():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_98():
    var_0 = "Collection failure record '.--active-only"
    assert var_0 == "Collection failure record '.--active-only"
    var_1 = bytes
    var_2 = True
    assert var_2 is True
    var_3 = "/"
    assert var_3 == "/"
    data_sources_.DataSource(
        name=var_0,
        source_type=var_1,
        location=var_0,
        is_active=var_2,
        metadata={1.0, False, "cardiff"},
        source_id=var_3,
        updated_at=set(),
    )


@pytest.mark.xfail(strict=True)
def test_99():
    var_0 = data_sources_.DataSourceManager(repository=None)
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_0.get_source(identifier=-3108.88)


@pytest.mark.xfail(strict=True)
def test_100():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5.get_source(identifier=var_5)


def test_101():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_18)


@pytest.mark.xfail(strict=True)
def test_102():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = "schedule_name"
    assert var_3 == "schedule_name"
    var_4 = data_sources_.validate_name(name=var_3)
    assert var_4 == "schedule_name"
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = dict
    var_9.add_source(
        name=var_3,
        source_type=(43,),
        location=var_11,
        description=var_11,
        reliability_score=var_3,
        metadata=var_14,
    )


@pytest.mark.xfail(strict=True)
def test_103():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_5 = data_sources_.DataSource
    var_3.list_sources(min_reliability=var_5)


@pytest.mark.xfail(strict=True)
def test_104():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.SourceType
    assert f"{type(var_16).__module__}.{type(var_16).__qualname__}" == "enum.EnumType"
    assert len(var_16) == 5
    var_17 = True
    assert var_17 is True
    var_18 = -1096.89
    assert var_18 == pytest.approx(-1096.89, abs=0.01, rel=0.01)
    var_15.add_source(
        name=var_14,
        source_type=b"U\x8b:Mo44{\xe3\x15I\x16I^:\xd9C\xb8",
        location=var_9,
        reliability_score=var_18,
    )


def test_105():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_1)


@pytest.mark.xfail(strict=True)
def test_106():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = "schedule_name"
    assert var_10 == "schedule_name"
    var_11 = data_sources_.validate_name(name=var_10)
    assert var_11 == "schedule_name"
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    data_sources_.SourceRepository(**{"streetAddress": 1730})


def test_107():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=3)


def test_108():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=(True, "6r}rU_0z\r", -1457))


@pytest.mark.xfail(strict=True)
def test_109():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.utc_now_iso()
    var_2.update_source(identifier=var_5, metadata=var_1)


@pytest.mark.xfail(strict=True)
def test_110():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = "schedule_name"
    assert var_9 == "schedule_name"
    var_10 = data_sources_.validate_name(name=var_9)
    assert var_10 == "schedule_name"
    var_11 = "<@~'L5\x0bj=M"
    assert var_11 == "<@~'L5\x0bj=M"
    var_3.add_source(name=var_11, source_type=var_11, location=var_11)


@pytest.mark.xfail(strict=True)
def test_111():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = [var_0, var_6, False, var_4, 2239.16]
    var_16 = "B.c,}}_Q>\n$fvy"
    assert var_16 == "B.c,}}_Q>\n$fvy"
    var_17 = 990.03
    assert var_17 == pytest.approx(990.03, abs=0.01, rel=0.01)
    data_sources_.DataSource(
        name=1727,
        source_type=var_15,
        location=var_16,
        reliability_score=var_17,
        updated_at=var_14,
    )


def test_112():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=[])


@pytest.mark.xfail(strict=True)
def test_113():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = []
    var_16 = data_sources_.DataSourceManager
    data_sources_.DataSource(
        name=var_6, source_type=var_15, location=var_16, description=var_16
    )


@pytest.mark.xfail(strict=True)
def test_114():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = object
    var_8.update_source(
        identifier=var_7, location=var_9, description=var_9, metadata=var_10
    )


@pytest.mark.xfail(strict=True)
def test_115():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = list
    var_0.get_source(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_116():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_12 = lambda *args, **kwargs: "EC"
    var_5.remove_source(identifier=var_12)


@pytest.mark.xfail(strict=True)
def test_117():
    var_0 = " | Attempts: "
    assert var_0 == " | Attempts: "
    var_1 = "{aVT4~t"
    assert var_1 == "{aVT4~t"
    var_2 = False
    assert var_2 is False
    var_3 = str
    data_sources_.DataSource(
        name=(),
        source_type=(1447, "data-bathroomsnTotal Records      : "),
        location=var_0,
        description=var_1,
        reliability_score=var_1,
        is_active=var_2,
        metadata=var_3,
    )


@pytest.mark.xfail(strict=True)
def test_118():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_2.update_source(identifier=var_3, name=complex(1450.3862, 2494.146))


@pytest.mark.xfail(strict=True)
def test_119():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_10 = data_sources_.validate_name
    var_0.get_source(identifier=var_10)


@pytest.mark.xfail(strict=True)
def test_120():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = "|JgN\n#^<"
    assert var_9 == "|JgN\n#^<"
    data_sources_.validate_location(location=var_9, source_type=None)


@pytest.mark.xfail(strict=True)
def test_121():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6.remove_source(identifier=var_8)


@pytest.mark.xfail(strict=True)
def test_122():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_6 = "schedule_name"
    assert var_6 == "schedule_name"
    var_7 = data_sources_.validate_name(name=var_6)
    assert var_7 == "schedule_name"
    var_8 = True
    assert var_8 is True
    var_3.add_source(
        name=var_7, source_type=None, location=var_2, is_active=var_8, metadata=False
    )


def test_123():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = "schedule_name"
    assert var_4 == "schedule_name"
    var_5 = data_sources_.validate_name(name=var_4)
    assert var_5 == "schedule_name"
    data_sources_.utc_now_iso()
    var_7 = lambda *args, **kwargs: []
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_name(name=var_7)


@pytest.mark.xfail(strict=True)
def test_124():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14.get_source(identifier=" collection history record(s).")


def test_125():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_18 = "schedule_name"
    assert var_18 == "schedule_name"
    var_19 = data_sources_.validate_name(name=var_18)
    assert var_19 == "schedule_name"
    data_sources_.utc_now_iso()
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_15)


@pytest.mark.xfail(strict=True)
def test_126():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_21 = ".not found.ROW_."
    assert var_21 == ".not found.ROW_."
    var_8.get_source(identifier=var_21)


@pytest.mark.xfail(strict=True)
def test_127():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_6 = "schedule_name"
    assert var_6 == "schedule_name"
    var_7 = data_sources_.validate_name(name=var_6)
    assert var_7 == "schedule_name"
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_21 = ""
    assert var_21 == ""
    var_22 = 2077.26
    assert var_22 == pytest.approx(2077.26, abs=0.01, rel=0.01)
    var_15.add_source(
        name=var_10, source_type=var_0, location=var_21, reliability_score=var_22
    )


@pytest.mark.xfail(strict=True)
def test_128():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = "schedule_name"
    assert var_12 == "schedule_name"
    var_13 = data_sources_.validate_name(name=var_12)
    assert var_13 == "schedule_name"
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_3.format_source_details(source=var_16)


@pytest.mark.xfail(strict=True)
def test_129():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4.format_source_details(source=False)


@pytest.mark.xfail(strict=True)
def test_130():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = "schedule_name"
    assert var_13 == "schedule_name"
    var_14 = data_sources_.validate_name(name=var_13)
    assert var_14 == "schedule_name"
    var_6.remove_source(identifier=var_8)


@pytest.mark.xfail(strict=True)
def test_131():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = "schedule_name"
    assert var_4 == "schedule_name"
    var_5 = data_sources_.validate_name(name=var_4)
    assert var_5 == "schedule_name"
    data_sources_.utc_now_iso()
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_132():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = "X\r1%0Im&H]~P"
    assert var_5 == "X\r1%0Im&H]~P"
    data_sources_.validate_location(location=var_5, source_type=var_2)


@pytest.mark.xfail(strict=True)
def test_133():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.utc_now_iso()
    var_10 = "schedule_name"
    assert var_10 == "schedule_name"
    var_11 = data_sources_.validate_name(name=var_10)
    assert var_11 == "schedule_name"
    var_8.get_source(identifier=var_9)


@pytest.mark.xfail(strict=True)
def test_134():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    data_sources_.utc_now_iso()
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6.remove_source(identifier=var_17)


def test_135():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_13)


@pytest.mark.xfail(strict=True)
def test_136():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.SourceRepository(*var_1)


@pytest.mark.xfail(strict=True)
def test_137():
    var_0 = data_sources_.DataSourceManager(repository=())
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert var_0.repository == ()
    var_1 = "cgV~O"
    assert var_1 == "cgV~O"
    var_0.add_source(name=var_1, source_type=set(), location=var_1, description=var_1)


@pytest.mark.xfail(strict=True)
def test_138():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_18)
    var_4.remove_source(
        identifier="\n    Extract a positive finite numeric price from a number or formatted string\n    (e.g. 'Â£450,000', '$1,200 pcm', '250k', '1.25m'). Returns None if missing or invalid.\n    "
    )


@pytest.mark.xfail(strict=True)
def test_139():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_4 = "schedule_name"
    assert var_4 == "schedule_name"
    var_5 = data_sources_.validate_name(name=var_4)
    assert var_5 == "schedule_name"
    var_6 = str
    data_sources_.validate_location(location=var_2, source_type=var_6)


@pytest.mark.xfail(strict=True)
def test_140():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = "\nw,2Dk#W5y\ran"
    assert var_1 == "\nw,2Dk#W5y\ran"
    var_0.remove_source(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_141():
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_142():
    data_sources_.DataSourceManager.format_sources_table(sources=-322.52)


@pytest.mark.xfail(strict=True)
def test_143():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_10)
    var_12 = "schedule_name"
    assert var_12 == "schedule_name"
    var_13 = data_sources_.validate_name(name=var_12)
    assert var_13 == "schedule_name"
    var_15 = "file"
    assert var_15 == "file"
    var_16 = lambda *args, **kwargs: -3202
    var_3.update_source(
        identifier="sspsQw",
        location=var_16,
        reliability_score={False, "rM{8@*\x0bUnM*=\tU!+", ""},
        is_active=None,
        metadata=None,
    )


@pytest.mark.xfail(strict=True)
def test_144():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_18 = data_sources_.utc_now_iso()
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = var_19.list_sources()
    var_21 = data_sources_.DataSourceManager.format_sources_table(sources=var_20)
    assert var_21 == "No property data sources found."
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = var_23.list_sources()
    var_25 = data_sources_.DataSourceManager.format_sources_table(sources=var_24)
    assert var_25 == "No property data sources found."
    var_26 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_26)
    var_28 = object
    var_22.update_source(
        identifier=var_28,
        name=var_18,
        source_type=var_22,
        description={-88.99, "vwy[F{,nhjd0x.K^d?T", '|-LlC<jK"B'},
    )


@pytest.mark.xfail(strict=True)
def test_145():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_9)
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = var_19.list_sources()
    var_21 = data_sources_.DataSourceManager.format_sources_table(sources=var_20)
    assert var_21 == "No property data sources found."
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.SourceRepository()


def test_146():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = "schedule_name"
    assert var_6 == "schedule_name"
    var_7 = data_sources_.validate_name(name=var_6)
    assert var_7 == "schedule_name"
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_9)


@pytest.mark.xfail(strict=True)
def test_147():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_10)
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.SourceRepository()


def test_148():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_5)


@pytest.mark.xfail(strict=True)
def test_149():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = "5|Oyyq<W\r"
    assert var_5 == "5|Oyyq<W\r"
    var_6 = lambda *args, **kwargs: True
    var_7 = "R8&"
    assert var_7 == "R8&"
    data_sources_.DataSource(
        name=var_5, source_type=var_6, location=var_1, created_at=var_7
    )


@pytest.mark.xfail(strict=True)
def test_150():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = "schedule_name"
    assert var_9 == "schedule_name"
    var_10 = data_sources_.validate_name(name=var_9)
    assert var_10 == "schedule_name"
    data_sources_.utc_now_iso()
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = var_20.list_sources()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_21)
    assert var_22 == "No property data sources found."
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = var_26.list_sources()
    var_28 = data_sources_.DataSourceManager.format_sources_table(sources=var_27)
    assert var_28 == "No property data sources found."
    var_29 = data_sources_.DataSourceManager()
    assert isinstance(var_29, data_sources_.DataSourceManager)
    assert (
        f"{type(var_29.repository).__module__}.{type(var_29.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_151():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = "-\\xKzrmcuq"
    assert var_1 == "-\\xKzrmcuq"
    var_0.get_source(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_152():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    data_sources_.utc_now_iso()
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_10)
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_17 = data_sources_.utc_now_iso()
    data_sources_.validate_location(location=var_17, source_type=var_12)


def test_153():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_2)


@pytest.mark.xfail(strict=True)
def test_154():
    var_0 = data_sources_.utc_now_iso()
    var_1 = [86, -1287.17, "", 0.9]
    data_sources_.DataSource(
        name=var_0,
        source_type=var_1,
        location=var_0,
        description=var_0,
        reliability_score=var_1,
        metadata=var_1,
        source_id=393,
        created_at={1051.6},
    )


@pytest.mark.xfail(strict=True)
def test_155():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    var_8 = data_sources_.validate_name(name=var_7)
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = "schedule_name"
    assert var_12 == "schedule_name"
    var_13 = data_sources_.validate_name(name=var_12)
    assert var_13 == "schedule_name"
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = data_sources_.DataSourceManager()
    assert isinstance(var_25, data_sources_.DataSourceManager)
    assert (
        f"{type(var_25.repository).__module__}.{type(var_25.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_26 = var_25.list_sources()
    var_27 = data_sources_.DataSourceManager.format_sources_table(sources=var_26)
    assert var_27 == "No property data sources found."
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_29 = data_sources_.DataSourceManager()
    assert isinstance(var_29, data_sources_.DataSourceManager)
    assert (
        f"{type(var_29.repository).__module__}.{type(var_29.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_30 = [var_8, 1, -2461.74]
    var_31 = data_sources_.validate_reliability_score
    data_sources_.DataSource(
        name=658.51,
        source_type=var_30,
        location=[-1961.49, True],
        description=var_2,
        source_id=var_12,
        updated_at=var_31,
    )


@pytest.mark.xfail(strict=True)
def test_156():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = "schedule_name"
    assert var_13 == "schedule_name"
    var_14 = data_sources_.validate_name(name=var_13)
    assert var_14 == "schedule_name"
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = var_19.list_sources()
    var_21 = data_sources_.DataSourceManager.format_sources_table(sources=var_20)
    assert var_21 == "No property data sources found."
    var_22 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_22)
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = var_24.list_sources()
    var_26 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_26 == "No property data sources found."
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_4.get_source(identifier="%I:%M %pwfilewNwfile")


@pytest.mark.xfail(strict=True)
def test_157():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = "schedule_name"
    assert var_12 == "schedule_name"
    var_13 = data_sources_.validate_name(name=var_12)
    assert var_13 == "schedule_name"
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.DataSource(name=var_12, source_type=(), location=var_5)


@pytest.mark.xfail(strict=True)
def test_158():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = "schedule_name"
    assert var_6 == "schedule_name"
    var_7 = data_sources_.validate_name(name=var_6)
    assert var_7 == "schedule_name"
    data_sources_.utc_now_iso()
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = lambda *args, **kwargs: 9
    var_12.get_source(identifier=var_14)


@pytest.mark.xfail(strict=True)
def test_159():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_23 = var_22.list_sources()
    var_24 = data_sources_.DataSourceManager.format_sources_table(sources=var_23)
    assert var_24 == "No property data sources found."
    var_25 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_25)
    data_sources_.utc_now_iso()
    var_28 = "schedule_name"
    assert var_28 == "schedule_name"
    var_29 = data_sources_.validate_name(name=var_28)
    assert var_29 == "schedule_name"
    var_21.remove_source(identifier=719)


@pytest.mark.xfail(strict=True)
def test_160():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_20)
    var_22 = [var_2, "AM`R", var_8, 148.39, var_10]
    var_23 = "hV]!MqRr`\t\rV=l5k"
    assert var_23 == "hV]!MqRr`\t\rV=l5k"
    var_24 = "sb"
    assert var_24 == "sb"
    data_sources_.DataSource(
        name=var_14, source_type=var_22, location=var_23, source_id=var_24
    )


@pytest.mark.xfail(strict=True)
def test_161():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = "schedule_name"
    assert var_10 == "schedule_name"
    var_11 = data_sources_.validate_name(name=var_10)
    assert var_11 == "schedule_name"
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = var_20.list_sources()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_21)
    assert var_22 == "No property data sources found."
    var_23 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_23)
    var_25 = "4>Zi\rvp>?[4"
    assert var_25 == "4>Zi\rvp>?[4"
    var_6.remove_source(identifier=var_25)


@pytest.mark.xfail(strict=True)
def test_162():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_13 = "schedule_name"
    assert var_13 == "schedule_name"
    var_14 = data_sources_.validate_name(name=var_13)
    assert var_14 == "schedule_name"
    data_sources_.utc_now_iso()
    var_7.add_source(
        name=var_9,
        source_type=None,
        location=var_14,
        reliability_score={"four": "..file", "streetaddress": 342},
    )


@pytest.mark.xfail(strict=True)
def test_163():
    data_sources_.SourceRepository()


def test_164():
    var_0 = data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_8)
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_0)


@pytest.mark.xfail(strict=True)
def test_165():
    var_0 = object
    var_1 = data_sources_.DataSourceManager(repository=var_0)
    assert isinstance(var_1, data_sources_.DataSourceManager)
    var_1.add_source(
        name=0.0, source_type=complex(-328.276917, -1130.6839), location=var_0
    )


def test_166():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_23 = var_22.list_sources()
    var_24 = data_sources_.DataSourceManager.format_sources_table(sources=var_23)
    assert var_24 == "No property data sources found."
    var_25 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_25)
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_22)


@pytest.mark.xfail(strict=True)
def test_167():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = "schedule_name"
    assert var_9 == "schedule_name"
    var_10 = data_sources_.validate_name(name=var_9)
    assert var_10 == "schedule_name"
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_168():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_19)
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = var_24.list_sources()
    var_26 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_26 == "No property data sources found."
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = "schedule_name"
    assert var_28 == "schedule_name"
    var_29 = data_sources_.validate_name(name=var_28)
    assert var_29 == "schedule_name"
    var_15.get_source(identifier=var_3)


@pytest.mark.xfail(strict=True)
def test_169():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_19 = "schedule_name"
    assert var_19 == "schedule_name"
    var_20 = data_sources_.validate_name(name=var_19)
    assert var_20 == "schedule_name"
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = data_sources_.DataSourceManager()
    assert isinstance(var_25, data_sources_.DataSourceManager)
    assert (
        f"{type(var_25.repository).__module__}.{type(var_25.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_26 = var_25.list_sources()
    var_27 = data_sources_.DataSourceManager.format_sources_table(sources=var_26)
    assert var_27 == "No property data sources found."
    var_28 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_28)
    var_13.get_source(identifier=var_10)


def test_170():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_24)
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = var_26.list_sources()
    var_28 = data_sources_.DataSourceManager.format_sources_table(sources=var_27)
    assert var_28 == "No property data sources found."
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_14)


@pytest.mark.xfail(strict=True)
def test_171():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_23 = var_22.list_sources()
    var_24 = data_sources_.DataSourceManager.format_sources_table(sources=var_23)
    assert var_24 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_26 = "schedule_name"
    assert var_26 == "schedule_name"
    var_27 = data_sources_.validate_name(name=var_26)
    assert var_27 == "schedule_name"
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_29 = var_28.list_sources()
    var_30 = data_sources_.DataSourceManager.format_sources_table(sources=var_29)
    assert var_30 == "No property data sources found."
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = data_sources_.DataSourceManager()
    assert isinstance(var_32, data_sources_.DataSourceManager)
    assert (
        f"{type(var_32.repository).__module__}.{type(var_32.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_33 = var_32.list_sources()
    var_34 = data_sources_.DataSourceManager.format_sources_table(sources=var_33)
    assert var_34 == "No property data sources found."
    var_35 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_35)
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_172():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_11)
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_24 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_24 == "No property data sources found."
    var_25 = data_sources_.SourceType
    assert f"{type(var_25).__module__}.{type(var_25).__qualname__}" == "enum.EnumType"
    assert len(var_25) == 5
    var_7.add_source(name=var_25, source_type={True, True}, location=var_25)


@pytest.mark.xfail(strict=True)
def test_173():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = '4?"C\x0c8:"$}JrUfj\r'
    assert var_2 == '4?"C\x0c8:"$}JrUfj\r'
    data_sources_.DataSource(
        name=False,
        source_type=405.5,
        location=var_1,
        created_at=set(),
        updated_at=var_2,
    )


@pytest.mark.xfail(strict=True)
def test_174():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = var_20.list_sources()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_21)
    assert var_22 == "No property data sources found."
    var_23 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_23)
    var_25 = "file:last_retried_at:file:file"
    assert var_25 == "file:last_retried_at:file:file"
    var_0.add_source(name={}, source_type=None, location=var_25)


@pytest.mark.xfail(strict=True)
def test_175():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_10 == "No property data sources found."
    data_sources_.SourceRepository(*var_5)


@pytest.mark.xfail(strict=True)
def test_176():
    var_0 = "cambridge-file"
    assert var_0 == "cambridge-file"
    var_1 = [True, var_0]
    data_sources_.DataSource(name=var_0, source_type=var_1, location=var_0)


@pytest.mark.xfail(strict=True)
def test_177():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    var_8 = data_sources_.validate_name(name=var_7)
    var_9 = "schedule_name"
    assert var_9 == "schedule_name"
    var_10 = data_sources_.validate_name(name=var_9)
    assert var_10 == "schedule_name"
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = "timed outBB"
    assert var_18 == "timed outBB"
    var_4.add_source(
        name=var_8,
        source_type={False, ":(?:\\s*,\\s*){2,}:file", "--no-save"},
        location=var_18,
        metadata={},
    )


@pytest.mark.xfail(strict=True)
def test_178():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = "schedule_name"
    assert var_9 == "schedule_name"
    var_10 = data_sources_.validate_name(name=var_9)
    assert var_10 == "schedule_name"
    data_sources_.utc_now_iso()
    data_sources_.DataSourceManager.format_sources_table(sources=(-471, True))


def test_179():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_21)
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = var_23.list_sources()
    var_25 = data_sources_.DataSourceManager.format_sources_table(sources=var_24)
    assert var_25 == "No property data sources found."
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = "schedule_name"
    assert var_28 == "schedule_name"
    var_29 = data_sources_.validate_name(name=var_28)
    assert var_29 == "schedule_name"
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=b"\x897y\x9f")


@pytest.mark.xfail(strict=True)
def test_180():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = var_19.list_sources()
    var_21 = data_sources_.DataSourceManager.format_sources_table(sources=var_20)
    assert var_21 == "No property data sources found."
    var_22 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_22)
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = var_24.list_sources()
    var_26 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_26 == "No property data sources found."
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_30 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_30 == "No property data sources found."
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = var_31.list_sources()
    var_33 = data_sources_.DataSourceManager.format_sources_table(sources=var_32)
    assert var_33 == "No property data sources found."
    var_34 = data_sources_.DataSourceManager()
    assert isinstance(var_34, data_sources_.DataSourceManager)
    assert (
        f"{type(var_34.repository).__module__}.{type(var_34.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_35 = lambda *args, **kwargs: []
    var_36 = "Z,Source ID or name."
    assert var_36 == "Z,Source ID or name."
    var_37 = "a|"
    assert var_37 == "a|"
    var_38 = "U,$x"
    assert var_38 == "U,$x"
    data_sources_.DataSource(
        name=var_19,
        source_type=var_35,
        location=var_13,
        description=var_36,
        metadata=b"0\xa4US",
        source_id=var_37,
        created_at=var_38,
    )


def test_181():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = "schedule_name"
    assert var_9 == "schedule_name"
    var_10 = data_sources_.validate_name(name=var_9)
    assert var_10 == "schedule_name"
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = var_24.list_sources()
    var_26 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_26 == "No property data sources found."
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_29 = data_sources_.DataSourceManager()
    assert isinstance(var_29, data_sources_.DataSourceManager)
    assert (
        f"{type(var_29.repository).__module__}.{type(var_29.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_30 = var_29.list_sources()
    var_31 = data_sources_.DataSourceManager.format_sources_table(sources=var_30)
    assert var_31 == "No property data sources found."
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_31)


def test_182():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=b"\x1f\x8b")


@pytest.mark.xfail(strict=True)
def test_183():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.utc_now_iso()
    var_13 = data_sources_.utc_now_iso()
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_21)
    var_23 = [var_13]
    var_24 = "file"
    assert var_24 == "file"
    data_sources_.DataSource(name=var_12, source_type=var_23, location=var_24)


def test_184():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data="kIm*Gf%Kg2N")


@pytest.mark.xfail(strict=True)
def test_185():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_9 == "No property data sources found."
    var_10 = "schedule_name"
    assert var_10 == "schedule_name"
    var_11 = data_sources_.validate_name(name=var_10)
    assert var_11 == "schedule_name"
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_24)
    var_26 = lambda *args, **kwargs: "L"
    var_27 = "rW=?a,w!%xeV "
    assert var_27 == "rW=?a,w!%xeV "
    var_28 = 1351.2
    assert var_28 == pytest.approx(1351.2, abs=0.01, rel=0.01)
    var_20.add_source(
        name=var_26, source_type=True, location=var_27, reliability_score=var_28
    )


@pytest.mark.xfail(strict=True)
def test_186():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_22 = bool
    data_sources_.DataSourceManager.format_source_details(source=var_22)


@pytest.mark.xfail(strict=True)
def test_187():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.utc_now_iso()
    var_13 = data_sources_.validate_name(name=var_12)
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_22 = data_sources_.utc_now_iso()
    var_17.update_source(identifier=var_22, description=var_13)


@pytest.mark.xfail(strict=True)
def test_188():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = bool
    var_0.add_source(name=var_1, source_type=31, location=())


@pytest.mark.xfail(strict=True)
def test_189():
    var_0 = data_sources_.DataSourceManager(repository="file:file")
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert var_0.repository == "file:file"
    var_1 = lambda *args, **kwargs: 1859
    var_0.get_source(identifier=var_1)


def test_190():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score={43, "gWW3", -283})


@pytest.mark.xfail(strict=True)
def test_191():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    data_sources_.SourceRepository(*var_4)


@pytest.mark.xfail(strict=True)
def test_192():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_11 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_13 = "gDoyaSJ.&`0NE"
    assert var_13 == "gDoyaSJ.&`0NE"
    var_14 = []
    data_sources_.validate_location(location=var_13, source_type=var_14)


@pytest.mark.xfail(strict=True)
def test_193():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8.update_source(identifier=var_6, reliability_score=var_2, is_active=var_4)


@pytest.mark.xfail(strict=True)
def test_194():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_29 = var_28.list_sources()
    var_30 = data_sources_.DataSourceManager.format_sources_table(sources=var_29)
    assert var_30 == "No property data sources found."
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_0.remove_source(identifier={})


@pytest.mark.xfail(strict=True)
def test_195():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_20)
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_23 = var_22.list_sources()
    var_24 = data_sources_.DataSourceManager.format_sources_table(sources=var_23)
    assert var_24 == "No property data sources found."
    var_25 = data_sources_.DataSourceManager()
    assert isinstance(var_25, data_sources_.DataSourceManager)
    assert (
        f"{type(var_25.repository).__module__}.{type(var_25.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_28 = data_sources_.DataSourceManager.format_sources_table(sources=var_23)
    assert var_28 == "No property data sources found."
    var_29 = data_sources_.DataSourceManager()
    assert isinstance(var_29, data_sources_.DataSourceManager)
    assert (
        f"{type(var_29.repository).__module__}.{type(var_29.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_30 = var_29.list_sources()
    var_31 = data_sources_.DataSourceManager.format_sources_table(sources=var_30)
    assert var_31 == "No property data sources found."
    var_32 = data_sources_.DataSourceManager()
    assert isinstance(var_32, data_sources_.DataSourceManager)
    assert (
        f"{type(var_32.repository).__module__}.{type(var_32.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_33 = data_sources_.DataSourceManager()
    assert isinstance(var_33, data_sources_.DataSourceManager)
    assert (
        f"{type(var_33.repository).__module__}.{type(var_33.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_34 = var_33.list_sources()
    var_35 = data_sources_.DataSourceManager.format_sources_table(sources=var_34)
    assert var_35 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_37 = data_sources_.DataSourceManager()
    assert isinstance(var_37, data_sources_.DataSourceManager)
    assert (
        f"{type(var_37.repository).__module__}.{type(var_37.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_38 = var_37.list_sources()
    var_39 = data_sources_.DataSourceManager.format_sources_table(sources=var_38)
    assert var_39 == "No property data sources found."
    var_40 = data_sources_.DataSourceManager()
    assert isinstance(var_40, data_sources_.DataSourceManager)
    assert (
        f"{type(var_40.repository).__module__}.{type(var_40.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_41 = data_sources_.DataSourceManager()
    assert isinstance(var_41, data_sources_.DataSourceManager)
    assert (
        f"{type(var_41.repository).__module__}.{type(var_41.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_42 = lambda *args, **kwargs: 2280
    var_25.list_sources(active_only=var_42, min_reliability=var_9)


@pytest.mark.xfail(strict=True)
def test_196():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3.remove_source(identifier=-1629.1)


def test_197():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=1)


def test_198():
    var_0 = [-2522.73, 43, -125.66, 1771.19]
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_location(location=[], source_type=var_0)


@pytest.mark.xfail(strict=True)
def test_199():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_15 = "schedule_name"
    assert var_15 == "schedule_name"
    var_16 = data_sources_.validate_name(name=var_15)
    assert var_16 == "schedule_name"
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = var_23.list_sources()
    var_25 = data_sources_.DataSourceManager.format_sources_table(sources=var_24)
    assert var_25 == "No property data sources found."
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = var_27.list_sources()
    var_29 = data_sources_.DataSourceManager.format_sources_table(sources=var_28)
    assert var_29 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = var_31.list_sources()
    var_33 = data_sources_.DataSourceManager.format_sources_table(sources=var_32)
    assert var_33 == "No property data sources found."
    var_34 = "<"
    assert var_34 == "<"
    var_27.remove_source(identifier=var_34)


def test_200():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = var_19.list_sources()
    var_21 = data_sources_.DataSourceManager.format_sources_table(sources=var_20)
    assert var_21 == "No property data sources found."
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = var_24.list_sources()
    var_26 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_26 == "No property data sources found."
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = var_27.list_sources()
    var_29 = data_sources_.DataSourceManager.format_sources_table(sources=var_28)
    assert var_29 == "No property data sources found."
    var_30 = data_sources_.DataSourceManager()
    assert isinstance(var_30, data_sources_.DataSourceManager)
    assert (
        f"{type(var_30.repository).__module__}.{type(var_30.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = var_31.list_sources()
    var_33 = data_sources_.DataSourceManager.format_sources_table(sources=var_32)
    assert var_33 == "No property data sources found."
    var_34 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_34)
    var_36 = "schedule_name"
    assert var_36 == "schedule_name"
    var_37 = data_sources_.validate_name(name=var_36)
    assert var_37 == "schedule_name"
    var_38 = [var_19, var_19, var_21, 181.14]
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_location(location=(247.15, ""), source_type=var_38)


@pytest.mark.xfail(strict=True)
def test_201():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_15 == "No property data sources found."
    var_16 = list
    var_9.update_source(
        identifier=var_10,
        name=var_16,
        is_active="': file is empty.|\nRemoved source '",
        metadata=complex(-793.42, 46.0272295),
    )


@pytest.mark.xfail(strict=True)
def test_202():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = var_20.list_sources()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_21)
    assert var_22 == "No property data sources found."
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = var_24.list_sources()
    var_26 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_26 == "No property data sources found."
    var_27 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_27)
    var_29 = data_sources_.DataSourceManager()
    assert isinstance(var_29, data_sources_.DataSourceManager)
    assert (
        f"{type(var_29.repository).__module__}.{type(var_29.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_30 = var_29.list_sources()
    var_31 = data_sources_.DataSourceManager.format_sources_table(sources=var_30)
    assert var_31 == "No property data sources found."
    var_32 = data_sources_.DataSourceManager()
    assert isinstance(var_32, data_sources_.DataSourceManager)
    assert (
        f"{type(var_32.repository).__module__}.{type(var_32.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_35 = data_sources_.DataSourceManager.format_sources_table(sources=var_30)
    assert var_35 == "No property data sources found."
    var_36 = data_sources_.DataSourceManager()
    assert isinstance(var_36, data_sources_.DataSourceManager)
    assert (
        f"{type(var_36.repository).__module__}.{type(var_36.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_37 = var_36.list_sources()
    var_38 = data_sources_.DataSourceManager.format_sources_table(sources=var_37)
    assert var_38 == "No property data sources found."
    var_39 = data_sources_.DataSourceManager()
    assert isinstance(var_39, data_sources_.DataSourceManager)
    assert (
        f"{type(var_39.repository).__module__}.{type(var_39.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_42 = "schedule_name"
    assert var_42 == "schedule_name"
    var_43 = data_sources_.validate_name(name=var_42)
    assert var_43 == "schedule_name"
    var_44 = "qC#7@\x0b.aIs|Eu<$`"
    assert var_44 == "qC#7@\x0b.aIs|Eu<$`"
    var_14.get_source(identifier=var_44)


@pytest.mark.xfail(strict=True)
def test_203():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_22 == "No property data sources found."
    var_23 = "schedule_name"
    assert var_23 == "schedule_name"
    var_24 = data_sources_.validate_name(name=var_23)
    assert var_24 == "schedule_name"
    var_25 = data_sources_.DataSourceManager()
    assert isinstance(var_25, data_sources_.DataSourceManager)
    assert (
        f"{type(var_25.repository).__module__}.{type(var_25.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_26 = var_25.list_sources()
    var_27 = data_sources_.DataSourceManager.format_sources_table(sources=var_26)
    assert var_27 == "No property data sources found."
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_31 = "\rDH:_KI{S4Bdks^"
    assert var_31 == "\rDH:_KI{S4Bdks^"
    var_32 = [13, var_10, 17]
    data_sources_.validate_location(location=var_31, source_type=var_32)


@pytest.mark.xfail(strict=True)
def test_204():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = ["file,file,file,file", True]
    data_sources_.DataSource(
        name=-1345.26,
        source_type=var_6,
        location={True, 2},
        is_active=var_2,
        updated_at=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_205():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.SourceRepository(*var_5)


@pytest.mark.xfail(strict=True)
def test_206():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = var_20.list_sources()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_21)
    assert var_22 == "No property data sources found."
    var_23 = data_sources_.utc_now_iso()
    var_24 = "schedule_name"
    assert var_24 == "schedule_name"
    var_25 = data_sources_.validate_name(name=var_24)
    assert var_25 == "schedule_name"
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = var_26.list_sources()
    var_28 = data_sources_.DataSourceManager.format_sources_table(sources=var_27)
    assert var_28 == "No property data sources found."
    var_29 = data_sources_.DataSourceManager()
    assert isinstance(var_29, data_sources_.DataSourceManager)
    assert (
        f"{type(var_29.repository).__module__}.{type(var_29.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_32 = data_sources_.DataSourceManager()
    assert isinstance(var_32, data_sources_.DataSourceManager)
    assert (
        f"{type(var_32.repository).__module__}.{type(var_32.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_33 = var_32.list_sources()
    var_34 = data_sources_.DataSourceManager.format_sources_table(sources=var_33)
    assert var_34 == "No property data sources found."
    var_35 = data_sources_.DataSourceManager()
    assert isinstance(var_35, data_sources_.DataSourceManager)
    assert (
        f"{type(var_35.repository).__module__}.{type(var_35.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_36 = data_sources_.DataSourceManager()
    assert isinstance(var_36, data_sources_.DataSourceManager)
    assert (
        f"{type(var_36.repository).__module__}.{type(var_36.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_37 = data_sources_.DataSourceManager()
    assert isinstance(var_37, data_sources_.DataSourceManager)
    assert (
        f"{type(var_37.repository).__module__}.{type(var_37.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_38 = var_37.list_sources()
    var_39 = data_sources_.DataSourceManager.format_sources_table(sources=var_38)
    assert var_39 == "No property data sources found."
    var_40 = data_sources_.DataSourceManager()
    assert isinstance(var_40, data_sources_.DataSourceManager)
    assert (
        f"{type(var_40.repository).__module__}.{type(var_40.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_41 = hash
    var_19.update_source(
        identifier=var_23, name=(3251,), reliability_score=var_41, is_active=True
    )


@pytest.mark.xfail(strict=True)
def test_207():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_27 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_27 == "No property data sources found."
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_29 = var_28.list_sources()
    var_30 = data_sources_.DataSourceManager.format_sources_table(sources=var_29)
    assert var_30 == "No property data sources found."
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = var_31.list_sources()
    var_33 = data_sources_.DataSourceManager.format_sources_table(sources=var_32)
    assert var_33 == "No property data sources found."
    var_34 = data_sources_.DataSourceManager()
    assert isinstance(var_34, data_sources_.DataSourceManager)
    assert (
        f"{type(var_34.repository).__module__}.{type(var_34.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_35 = data_sources_.DataSourceManager()
    assert isinstance(var_35, data_sources_.DataSourceManager)
    assert (
        f"{type(var_35.repository).__module__}.{type(var_35.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_36 = data_sources_.DataSourceManager()
    assert isinstance(var_36, data_sources_.DataSourceManager)
    assert (
        f"{type(var_36.repository).__module__}.{type(var_36.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_37 = var_36.list_sources()
    var_38 = data_sources_.DataSourceManager.format_sources_table(sources=var_37)
    assert var_38 == "No property data sources found."
    var_39 = data_sources_.DataSourceManager()
    assert isinstance(var_39, data_sources_.DataSourceManager)
    assert (
        f"{type(var_39.repository).__module__}.{type(var_39.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_42 = "schedule_name"
    assert var_42 == "schedule_name"
    var_43 = data_sources_.validate_name(name=var_42)
    assert var_43 == "schedule_name"
    var_44 = lambda *args, **kwargs: [-508, True, True]
    var_20.remove_source(identifier=var_44)


@pytest.mark.xfail(strict=True)
def test_208():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = var_20.list_sources()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_21)
    assert var_22 == "No property data sources found."
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = "XwE("
    assert var_24 == "XwE("
    var_25 = [0, "_iyaEqb", 25]
    data_sources_.validate_location(location=var_24, source_type=var_25)


@pytest.mark.xfail(strict=True)
def test_209():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_12 = "."
    assert var_12 == "."
    var_6.remove_source(identifier=var_12)


@pytest.mark.xfail(strict=True)
def test_210():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_23 = var_22.list_sources()
    var_24 = data_sources_.DataSourceManager.format_sources_table(sources=var_23)
    assert var_24 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = var_26.list_sources()
    var_28 = data_sources_.DataSourceManager.format_sources_table(sources=var_27)
    assert var_28 == "No property data sources found."
    var_29 = "schedule_name"
    assert var_29 == "schedule_name"
    var_30 = data_sources_.validate_name(name=var_29)
    assert var_30 == "schedule_name"
    var_31 = " Next scheduled run: "
    assert var_31 == " Next scheduled run: "
    var_8.remove_source(identifier=var_31)


@pytest.mark.xfail(strict=True)
def test_211():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_4 = "]^gI0Icl@,_"
    assert var_4 == "]^gI0Icl@,_"
    var_5 = ["", var_2, 862, var_4]
    data_sources_.validate_location(location=var_4, source_type=var_5)


@pytest.mark.xfail(strict=True)
def test_212():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = data_sources_.DataSourceManager()
    assert isinstance(var_25, data_sources_.DataSourceManager)
    assert (
        f"{type(var_25.repository).__module__}.{type(var_25.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_26 = var_25.list_sources()
    var_27 = data_sources_.DataSourceManager.format_sources_table(sources=var_26)
    assert var_27 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_29 = data_sources_.DataSourceManager()
    assert isinstance(var_29, data_sources_.DataSourceManager)
    assert (
        f"{type(var_29.repository).__module__}.{type(var_29.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_30 = var_29.list_sources()
    var_31 = data_sources_.DataSourceManager.format_sources_table(sources=var_30)
    assert var_31 == "No property data sources found."
    var_3.update_source(identifier=None, reliability_score={})


@pytest.mark.xfail(strict=True)
def test_213():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_10)
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_6.format_source_details(source=var_12)


@pytest.mark.xfail(strict=True)
def test_214():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = "schedule_name"
    assert var_9 == "schedule_name"
    var_10 = data_sources_.validate_name(name=var_9)
    assert var_10 == "schedule_name"
    var_8.format_sources_table(
        sources="View previous property collection records, dates, times, and totals."
    )


@pytest.mark.xfail(strict=True)
def test_215():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_23 = var_22.list_sources()
    var_24 = data_sources_.DataSourceManager.format_sources_table(sources=var_23)
    assert var_24 == "No property data sources found."
    var_25 = data_sources_.DataSourceManager()
    assert isinstance(var_25, data_sources_.DataSourceManager)
    assert (
        f"{type(var_25.repository).__module__}.{type(var_25.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = var_27.list_sources()
    var_29 = data_sources_.DataSourceManager.format_sources_table(sources=var_28)
    assert var_29 == "No property data sources found."
    var_30 = data_sources_.DataSourceManager()
    assert isinstance(var_30, data_sources_.DataSourceManager)
    assert (
        f"{type(var_30.repository).__module__}.{type(var_30.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = var_31.list_sources()
    var_33 = data_sources_.DataSourceManager.format_sources_table(sources=var_32)
    assert var_33 == "No property data sources found."
    var_34 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_34)
    var_36 = data_sources_.DataSourceManager()
    assert isinstance(var_36, data_sources_.DataSourceManager)
    assert (
        f"{type(var_36.repository).__module__}.{type(var_36.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_37 = var_36.list_sources()
    var_38 = data_sources_.DataSourceManager.format_sources_table(sources=var_37)
    assert var_38 == "No property data sources found."
    var_39 = data_sources_.DataSourceManager()
    assert isinstance(var_39, data_sources_.DataSourceManager)
    assert (
        f"{type(var_39.repository).__module__}.{type(var_39.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_42 = data_sources_.DataSourceManager.format_sources_table(sources=var_37)
    assert var_42 == "No property data sources found."
    var_43 = "schedule_name"
    assert var_43 == "schedule_name"
    var_44 = data_sources_.validate_name(name=var_43)
    assert var_44 == "schedule_name"
    var_39.remove_source(identifier=complex(419.80722, -584.859927))


@pytest.mark.xfail(strict=True)
def test_216():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = var_19.list_sources()
    var_21 = data_sources_.DataSourceManager.format_sources_table(sources=var_20)
    assert var_21 == "No property data sources found."
    var_22 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_22)
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = var_24.list_sources()
    var_26 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_26 == "No property data sources found."
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_29 = var_28.list_sources()
    var_30 = data_sources_.DataSourceManager.format_sources_table(sources=var_29)
    assert var_30 == "No property data sources found."
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = data_sources_.DataSourceManager()
    assert isinstance(var_32, data_sources_.DataSourceManager)
    assert (
        f"{type(var_32.repository).__module__}.{type(var_32.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_33 = data_sources_.DataSourceManager()
    assert isinstance(var_33, data_sources_.DataSourceManager)
    assert (
        f"{type(var_33.repository).__module__}.{type(var_33.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_34 = var_33.list_sources()
    var_35 = data_sources_.DataSourceManager.format_sources_table(sources=var_34)
    assert var_35 == "No property data sources found."
    var_36 = data_sources_.DataSourceManager()
    assert isinstance(var_36, data_sources_.DataSourceManager)
    assert (
        f"{type(var_36.repository).__module__}.{type(var_36.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_18.remove_source(identifier=None)


def test_217():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = var_19.list_sources()
    var_21 = data_sources_.DataSourceManager.format_sources_table(sources=var_20)
    assert var_21 == "No property data sources found."
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = var_24.list_sources()
    var_26 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_26 == "No property data sources found."
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_29 = var_28.list_sources()
    var_30 = data_sources_.DataSourceManager.format_sources_table(sources=var_29)
    assert var_30 == "No property data sources found."
    var_31 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_31)
    var_33 = data_sources_.DataSourceManager()
    assert isinstance(var_33, data_sources_.DataSourceManager)
    assert (
        f"{type(var_33.repository).__module__}.{type(var_33.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_34 = var_33.list_sources()
    var_35 = data_sources_.DataSourceManager.format_sources_table(sources=var_34)
    assert var_35 == "No property data sources found."
    var_36 = data_sources_.DataSourceManager()
    assert isinstance(var_36, data_sources_.DataSourceManager)
    assert (
        f"{type(var_36.repository).__module__}.{type(var_36.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_14)


def test_218():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_15)
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_27 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_27 == "No property data sources found."
    var_28 = "schedule_name"
    assert var_28 == "schedule_name"
    var_29 = data_sources_.validate_name(name=var_28)
    assert var_29 == "schedule_name"
    var_30 = data_sources_.DataSourceManager()
    assert isinstance(var_30, data_sources_.DataSourceManager)
    assert (
        f"{type(var_30.repository).__module__}.{type(var_30.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_31 = var_30.list_sources()
    var_32 = data_sources_.DataSourceManager.format_sources_table(sources=var_31)
    assert var_32 == "No property data sources found."
    var_33 = data_sources_.DataSourceManager()
    assert isinstance(var_33, data_sources_.DataSourceManager)
    assert (
        f"{type(var_33.repository).__module__}.{type(var_33.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_36 = data_sources_.DataSourceManager()
    assert isinstance(var_36, data_sources_.DataSourceManager)
    assert (
        f"{type(var_36.repository).__module__}.{type(var_36.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_37 = var_36.list_sources()
    var_38 = data_sources_.DataSourceManager.format_sources_table(sources=var_37)
    assert var_38 == "No property data sources found."
    var_39 = data_sources_.DataSourceManager()
    assert isinstance(var_39, data_sources_.DataSourceManager)
    assert (
        f"{type(var_39.repository).__module__}.{type(var_39.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_40 = data_sources_.DataSourceManager()
    assert isinstance(var_40, data_sources_.DataSourceManager)
    assert (
        f"{type(var_40.repository).__module__}.{type(var_40.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_41 = var_40.list_sources()
    var_42 = data_sources_.DataSourceManager.format_sources_table(sources=var_41)
    assert var_42 == "No property data sources found."
    var_43 = data_sources_.DataSourceManager()
    assert isinstance(var_43, data_sources_.DataSourceManager)
    assert (
        f"{type(var_43.repository).__module__}.{type(var_43.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_44 = data_sources_.DataSourceManager()
    assert isinstance(var_44, data_sources_.DataSourceManager)
    assert (
        f"{type(var_44.repository).__module__}.{type(var_44.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_45 = lambda *args, **kwargs: []
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_location(location=var_45, source_type=86)


def test_219():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = var_20.list_sources()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_21)
    assert var_22 == "No property data sources found."
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = var_23.list_sources()
    var_25 = data_sources_.DataSourceManager.format_sources_table(sources=var_24)
    assert var_25 == "No property data sources found."
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = var_27.list_sources()
    var_29 = data_sources_.DataSourceManager.format_sources_table(sources=var_28)
    assert var_29 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = var_31.list_sources()
    var_33 = data_sources_.DataSourceManager.format_sources_table(sources=var_32)
    assert var_33 == "No property data sources found."
    var_34 = data_sources_.DataSourceManager()
    assert isinstance(var_34, data_sources_.DataSourceManager)
    assert (
        f"{type(var_34.repository).__module__}.{type(var_34.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_35 = data_sources_.DataSourceManager()
    assert isinstance(var_35, data_sources_.DataSourceManager)
    assert (
        f"{type(var_35.repository).__module__}.{type(var_35.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_36 = data_sources_.DataSourceManager()
    assert isinstance(var_36, data_sources_.DataSourceManager)
    assert (
        f"{type(var_36.repository).__module__}.{type(var_36.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_37 = var_36.list_sources()
    var_38 = data_sources_.DataSourceManager.format_sources_table(sources=var_37)
    assert var_38 == "No property data sources found."
    var_39 = data_sources_.DataSourceManager()
    assert isinstance(var_39, data_sources_.DataSourceManager)
    assert (
        f"{type(var_39.repository).__module__}.{type(var_39.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_40 = data_sources_.DataSourceManager()
    assert isinstance(var_40, data_sources_.DataSourceManager)
    assert (
        f"{type(var_40.repository).__module__}.{type(var_40.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_41 = var_40.list_sources()
    var_42 = data_sources_.DataSourceManager.format_sources_table(sources=var_41)
    assert var_42 == "No property data sources found."
    var_43 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_43)
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=None)


def test_220():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_6 = "schedule_name"
    assert var_6 == "schedule_name"
    var_7 = data_sources_.validate_name(name=var_6)
    assert var_7 == "schedule_name"
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_15)
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_25 = []
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_location(location=-4261.22, source_type=var_25)


@pytest.mark.xfail(strict=True)
def test_221():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    data_sources_.utc_now_iso()
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = data_sources_.DataSourceManager()
    assert isinstance(var_25, data_sources_.DataSourceManager)
    assert (
        f"{type(var_25.repository).__module__}.{type(var_25.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_26 = var_25.list_sources()
    var_27 = data_sources_.DataSourceManager.format_sources_table(sources=var_26)
    assert var_27 == "No property data sources found."
    var_28 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_28)
    var_30 = data_sources_.DataSourceManager()
    assert isinstance(var_30, data_sources_.DataSourceManager)
    assert (
        f"{type(var_30.repository).__module__}.{type(var_30.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_31 = var_30.list_sources()
    var_32 = data_sources_.DataSourceManager.format_sources_table(sources=var_31)
    assert var_32 == "No property data sources found."
    var_33 = data_sources_.DataSourceManager()
    assert isinstance(var_33, data_sources_.DataSourceManager)
    assert (
        f"{type(var_33.repository).__module__}.{type(var_33.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_36 = data_sources_.DataSourceManager()
    assert isinstance(var_36, data_sources_.DataSourceManager)
    assert (
        f"{type(var_36.repository).__module__}.{type(var_36.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_37 = var_36.list_sources()
    var_38 = data_sources_.DataSourceManager.format_sources_table(sources=var_37)
    assert var_38 == "No property data sources found."
    var_39 = data_sources_.DataSourceManager()
    assert isinstance(var_39, data_sources_.DataSourceManager)
    assert (
        f"{type(var_39.repository).__module__}.{type(var_39.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_40 = data_sources_.DataSourceManager()
    assert isinstance(var_40, data_sources_.DataSourceManager)
    assert (
        f"{type(var_40.repository).__module__}.{type(var_40.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_41 = data_sources_.DataSourceManager()
    assert isinstance(var_41, data_sources_.DataSourceManager)
    assert (
        f"{type(var_41.repository).__module__}.{type(var_41.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_42 = var_41.list_sources()
    var_43 = data_sources_.DataSourceManager.format_sources_table(sources=var_42)
    assert var_43 == "No property data sources found."
    var_44 = data_sources_.DataSourceManager()
    assert isinstance(var_44, data_sources_.DataSourceManager)
    assert (
        f"{type(var_44.repository).__module__}.{type(var_44.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.DataSourceManager.format_sources_table(
        sources=complex(-334.79, -852.0)
    )


@pytest.mark.xfail(strict=True)
def test_222():
    data_sources_.utc_now_iso()
    var_1 = "schedule_name"
    assert var_1 == "schedule_name"
    var_2 = data_sources_.validate_name(name=var_1)
    assert var_2 == "schedule_name"
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = var_10.list_sources()
    var_12 = data_sources_.DataSourceManager.format_sources_table(sources=var_11)
    assert var_12 == "No property data sources found."
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = var_14.list_sources()
    var_16 = data_sources_.DataSourceManager.format_sources_table(sources=var_15)
    assert var_16 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = var_18.list_sources()
    var_20 = data_sources_.DataSourceManager.format_sources_table(sources=var_19)
    assert var_20 == "No property data sources found."
    var_21 = lambda *args, **kwargs: False
    var_14.update_source(
        identifier=None,
        source_type=var_16,
        is_active=var_21,
        metadata=b"a\xaa3Ji\xc37\x9e\xcb\xf6\xcdD\xe2!",
    )


def test_223():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = var_9.list_sources()
    var_11 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_11 == "No property data sources found."
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_10)
    assert var_15 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_23 = data_sources_.DataSourceManager()
    assert isinstance(var_23, data_sources_.DataSourceManager)
    assert (
        f"{type(var_23.repository).__module__}.{type(var_23.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_24 = var_23.list_sources()
    var_25 = data_sources_.DataSourceManager.format_sources_table(sources=var_24)
    assert var_25 == "No property data sources found."
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = "schedule_name"
    assert var_28 == "schedule_name"
    var_29 = data_sources_.validate_name(name=var_28)
    assert var_29 == "schedule_name"
    var_30 = data_sources_.DataSourceManager()
    assert isinstance(var_30, data_sources_.DataSourceManager)
    assert (
        f"{type(var_30.repository).__module__}.{type(var_30.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_31 = var_30.list_sources()
    var_32 = data_sources_.DataSourceManager.format_sources_table(sources=var_31)
    assert var_32 == "No property data sources found."
    var_33 = data_sources_.DataSourceManager()
    assert isinstance(var_33, data_sources_.DataSourceManager)
    assert (
        f"{type(var_33.repository).__module__}.{type(var_33.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_34 = data_sources_.DataSourceManager()
    assert isinstance(var_34, data_sources_.DataSourceManager)
    assert (
        f"{type(var_34.repository).__module__}.{type(var_34.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_35 = var_34.list_sources()
    var_36 = data_sources_.DataSourceManager.format_sources_table(sources=var_35)
    assert var_36 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_38 = data_sources_.DataSourceManager()
    assert isinstance(var_38, data_sources_.DataSourceManager)
    assert (
        f"{type(var_38.repository).__module__}.{type(var_38.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_39 = var_38.list_sources()
    var_40 = data_sources_.DataSourceManager.format_sources_table(sources=var_39)
    assert var_40 == "No property data sources found."
    var_41 = data_sources_.DataSourceManager()
    assert isinstance(var_41, data_sources_.DataSourceManager)
    assert (
        f"{type(var_41.repository).__module__}.{type(var_41.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_42 = data_sources_.DataSourceManager()
    assert isinstance(var_42, data_sources_.DataSourceManager)
    assert (
        f"{type(var_42.repository).__module__}.{type(var_42.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_43 = var_42.list_sources()
    var_44 = data_sources_.DataSourceManager.format_sources_table(sources=var_43)
    assert var_44 == "No property data sources found."
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_42)


def test_224():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = var_6.list_sources()
    var_8 = data_sources_.DataSourceManager.format_sources_table(sources=var_7)
    assert var_8 == "No property data sources found."
    var_9 = data_sources_.DataSourceManager()
    assert isinstance(var_9, data_sources_.DataSourceManager)
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.utc_now_iso
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_16)


@pytest.mark.xfail(strict=True)
def test_225():
    var_0 = data_sources_.DataSourceManager(repository=None)
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = -1305.33
    assert var_1 == pytest.approx(-1305.33, abs=0.01, rel=0.01)
    var_0.list_sources(source_type=var_0, min_reliability=var_1)


@pytest.mark.xfail(strict=True)
def test_226():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.DataSourceManager()
    assert isinstance(var_10, data_sources_.DataSourceManager)
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = "schedule_name"
    assert var_25 == "schedule_name"
    var_26 = data_sources_.validate_name(name=var_25)
    assert var_26 == "schedule_name"
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = var_27.list_sources()
    var_29 = data_sources_.DataSourceManager.format_sources_table(sources=var_28)
    assert var_29 == "No property data sources found."
    var_30 = data_sources_.DataSourceManager()
    assert isinstance(var_30, data_sources_.DataSourceManager)
    assert (
        f"{type(var_30.repository).__module__}.{type(var_30.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_0.get_source(identifier=var_19)


@pytest.mark.xfail(strict=True)
def test_227():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = [1647, var_3, var_4]
    var_6 = "(n{l=LF*.v-yi+"
    assert var_6 == "(n{l=LF*.v-yi+"
    var_7 = "=C8eh@ObY>y}q{cZpT^"
    assert var_7 == "=C8eh@ObY>y}q{cZpT^"
    data_sources_.DataSource(
        name=var_1, source_type=var_5, location=var_6, description=var_7
    )


def test_228():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_22 == "No property data sources found."
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data="R5]S~mup=O:UmG;c")


@pytest.mark.xfail(strict=True)
def test_229():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = var_16.list_sources()
    var_18 = data_sources_.DataSourceManager.format_sources_table(sources=var_17)
    assert var_18 == "No property data sources found."
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = var_20.list_sources()
    var_22 = data_sources_.DataSourceManager.format_sources_table(sources=var_21)
    assert var_22 == "No property data sources found."
    var_23 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_23)
    var_25 = "schedule_name"
    assert var_25 == "schedule_name"
    var_26 = data_sources_.validate_name(name=var_25)
    assert var_26 == "schedule_name"
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_28 = var_27.list_sources()
    var_29 = data_sources_.DataSourceManager.format_sources_table(sources=var_28)
    assert var_29 == "No property data sources found."
    var_30 = data_sources_.DataSourceManager()
    assert isinstance(var_30, data_sources_.DataSourceManager)
    assert (
        f"{type(var_30.repository).__module__}.{type(var_30.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = var_31.list_sources()
    var_33 = data_sources_.DataSourceManager.format_sources_table(sources=var_32)
    assert var_33 == "No property data sources found."
    var_34 = data_sources_.DataSourceManager()
    assert isinstance(var_34, data_sources_.DataSourceManager)
    assert (
        f"{type(var_34.repository).__module__}.{type(var_34.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_38 = data_sources_.DataSourceManager()
    assert isinstance(var_38, data_sources_.DataSourceManager)
    assert (
        f"{type(var_38.repository).__module__}.{type(var_38.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_39 = var_38.list_sources()
    var_40 = data_sources_.DataSourceManager.format_sources_table(sources=var_39)
    assert var_40 == "No property data sources found."
    var_41 = data_sources_.DataSourceManager()
    assert isinstance(var_41, data_sources_.DataSourceManager)
    assert (
        f"{type(var_41.repository).__module__}.{type(var_41.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_44 = data_sources_.DataSourceManager.format_sources_table(sources=var_39)
    assert var_44 == "No property data sources found."
    var_45 = "Filter failures by lifecycle status (default: all)."
    assert var_45 == "Filter failures by lifecycle status (default: all)."
    var_6.add_source(name=var_45, source_type=[], location=var_17)


def test_230():
    var_0 = "schedule_name"
    assert var_0 == "schedule_name"
    var_1 = data_sources_.validate_name(name=var_0)
    assert var_1 == "schedule_name"
    var_2 = data_sources_.DataSourceManager()
    assert isinstance(var_2, data_sources_.DataSourceManager)
    assert (
        f"{type(var_2.repository).__module__}.{type(var_2.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_3 = var_2.list_sources()
    var_4 = data_sources_.DataSourceManager.format_sources_table(sources=var_3)
    assert var_4 == "No property data sources found."
    var_5 = data_sources_.DataSourceManager()
    assert isinstance(var_5, data_sources_.DataSourceManager)
    assert (
        f"{type(var_5.repository).__module__}.{type(var_5.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_6 = var_5.list_sources()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_6)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = var_11.list_sources()
    var_13 = data_sources_.DataSourceManager.format_sources_table(sources=var_12)
    assert var_13 == "No property data sources found."
    var_14 = data_sources_.DataSourceManager()
    assert isinstance(var_14, data_sources_.DataSourceManager)
    assert (
        f"{type(var_14.repository).__module__}.{type(var_14.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = var_15.list_sources()
    var_17 = data_sources_.DataSourceManager.format_sources_table(sources=var_16)
    assert var_17 == "No property data sources found."
    var_18 = data_sources_.DataSourceManager()
    assert isinstance(var_18, data_sources_.DataSourceManager)
    assert (
        f"{type(var_18.repository).__module__}.{type(var_18.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = var_19.list_sources()
    var_21 = data_sources_.DataSourceManager.format_sources_table(sources=var_20)
    assert var_21 == "No property data sources found."
    var_22 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_22)
    var_24 = data_sources_.DataSourceManager()
    assert isinstance(var_24, data_sources_.DataSourceManager)
    assert (
        f"{type(var_24.repository).__module__}.{type(var_24.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_25 = var_24.list_sources()
    var_26 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_26 == "No property data sources found."
    var_27 = data_sources_.DataSourceManager()
    assert isinstance(var_27, data_sources_.DataSourceManager)
    assert (
        f"{type(var_27.repository).__module__}.{type(var_27.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_30 = data_sources_.DataSourceManager.format_sources_table(sources=var_25)
    assert var_30 == "No property data sources found."
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = var_31.list_sources()
    var_33 = data_sources_.DataSourceManager.format_sources_table(sources=var_32)
    assert var_33 == "No property data sources found."
    var_34 = data_sources_.DataSourceManager()
    assert isinstance(var_34, data_sources_.DataSourceManager)
    assert (
        f"{type(var_34.repository).__module__}.{type(var_34.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_35 = data_sources_.DataSourceManager()
    assert isinstance(var_35, data_sources_.DataSourceManager)
    assert (
        f"{type(var_35.repository).__module__}.{type(var_35.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_2)


@pytest.mark.xfail(strict=True)
def test_231():
    data_sources_.utc_now_iso()
    var_1 = "schedule_name"
    assert var_1 == "schedule_name"
    var_2 = data_sources_.validate_name(name=var_1)
    assert var_2 == "schedule_name"
    data_sources_.SourceRepository()


def test_232():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = var_3.list_sources()
    var_5 = data_sources_.DataSourceManager.format_sources_table(sources=var_4)
    assert var_5 == "No property data sources found."
    var_6 = data_sources_.DataSourceManager()
    assert isinstance(var_6, data_sources_.DataSourceManager)
    assert (
        f"{type(var_6.repository).__module__}.{type(var_6.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_7 = data_sources_.DataSourceManager()
    assert isinstance(var_7, data_sources_.DataSourceManager)
    assert (
        f"{type(var_7.repository).__module__}.{type(var_7.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_8 = var_7.list_sources()
    var_9 = data_sources_.DataSourceManager.format_sources_table(sources=var_8)
    assert var_9 == "No property data sources found."
    var_10 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_10)
    data_sources_.utc_now_iso()
    var_13 = data_sources_.DataSourceManager()
    assert isinstance(var_13, data_sources_.DataSourceManager)
    assert (
        f"{type(var_13.repository).__module__}.{type(var_13.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_14 = var_13.list_sources()
    var_15 = data_sources_.DataSourceManager.format_sources_table(sources=var_14)
    assert var_15 == "No property data sources found."
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_19 = data_sources_.DataSourceManager()
    assert isinstance(var_19, data_sources_.DataSourceManager)
    assert (
        f"{type(var_19.repository).__module__}.{type(var_19.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20 = var_19.list_sources()
    var_21 = data_sources_.DataSourceManager.format_sources_table(sources=var_20)
    assert var_21 == "No property data sources found."
    var_22 = data_sources_.DataSourceManager()
    assert isinstance(var_22, data_sources_.DataSourceManager)
    assert (
        f"{type(var_22.repository).__module__}.{type(var_22.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_25 = data_sources_.DataSourceManager.format_sources_table(sources=var_20)
    assert var_25 == "No property data sources found."
    var_26 = "schedule_name"
    assert var_26 == "schedule_name"
    var_27 = data_sources_.validate_name(name=var_26)
    assert var_27 == "schedule_name"
    var_28 = data_sources_.DataSourceManager()
    assert isinstance(var_28, data_sources_.DataSourceManager)
    assert (
        f"{type(var_28.repository).__module__}.{type(var_28.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_29 = var_28.list_sources()
    var_30 = data_sources_.DataSourceManager.format_sources_table(sources=var_29)
    assert var_30 == "No property data sources found."
    var_31 = data_sources_.DataSourceManager()
    assert isinstance(var_31, data_sources_.DataSourceManager)
    assert (
        f"{type(var_31.repository).__module__}.{type(var_31.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_32 = -3808.4
    assert var_32 == pytest.approx(-3808.4, abs=0.01, rel=0.01)
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=var_30)


def test_233():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_name(name=complex(2513.1814, -930.3464882))


def test_234():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = var_0.list_sources()
    var_2 = data_sources_.DataSourceManager.format_sources_table(sources=var_1)
    assert var_2 == "No property data sources found."
    var_3 = data_sources_.DataSourceManager()
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert (
        f"{type(var_3.repository).__module__}.{type(var_3.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = var_4.list_sources()
    var_6 = data_sources_.DataSourceManager.format_sources_table(sources=var_5)
    assert var_6 == "No property data sources found."
    var_7 = data_sources_.utc_now_iso()
    data_sources_.validate_name(name=var_7)
    var_9 = "schedule_name"
    assert var_9 == "schedule_name"
    var_10 = data_sources_.validate_name(name=var_9)
    assert var_10 == "schedule_name"
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=complex(1640.0665, -4389.276))


@pytest.mark.xfail(strict=True)
def test_235():
    data_sources_.utc_now_iso()
    var_1 = data_sources_.DataSourceManager()
    assert isinstance(var_1, data_sources_.DataSourceManager)
    assert (
        f"{type(var_1.repository).__module__}.{type(var_1.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_2 = var_1.list_sources()
    var_3 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_3 == "No property data sources found."
    var_4 = data_sources_.DataSourceManager()
    assert isinstance(var_4, data_sources_.DataSourceManager)
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()
    data_sources_.utc_now_iso()
    var_7 = data_sources_.DataSourceManager.format_sources_table(sources=var_2)
    assert var_7 == "No property data sources found."
    var_8 = data_sources_.DataSourceManager()
    assert isinstance(var_8, data_sources_.DataSourceManager)
    assert (
        f"{type(var_8.repository).__module__}.{type(var_8.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_9 = var_8.list_sources()
    var_10 = data_sources_.DataSourceManager.format_sources_table(sources=var_9)
    assert var_10 == "No property data sources found."
    var_11 = data_sources_.DataSourceManager()
    assert isinstance(var_11, data_sources_.DataSourceManager)
    assert (
        f"{type(var_11.repository).__module__}.{type(var_11.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_12 = data_sources_.DataSourceManager()
    assert isinstance(var_12, data_sources_.DataSourceManager)
    assert (
        f"{type(var_12.repository).__module__}.{type(var_12.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_13 = var_12.list_sources()
    var_14 = data_sources_.DataSourceManager.format_sources_table(sources=var_13)
    assert var_14 == "No property data sources found."
    var_15 = data_sources_.DataSourceManager()
    assert isinstance(var_15, data_sources_.DataSourceManager)
    assert (
        f"{type(var_15.repository).__module__}.{type(var_15.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_16 = data_sources_.DataSourceManager()
    assert isinstance(var_16, data_sources_.DataSourceManager)
    assert (
        f"{type(var_16.repository).__module__}.{type(var_16.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_17 = data_sources_.DataSourceManager()
    assert isinstance(var_17, data_sources_.DataSourceManager)
    assert (
        f"{type(var_17.repository).__module__}.{type(var_17.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_18 = var_17.list_sources()
    var_19 = data_sources_.DataSourceManager.format_sources_table(sources=var_18)
    assert var_19 == "No property data sources found."
    var_20 = data_sources_.DataSourceManager()
    assert isinstance(var_20, data_sources_.DataSourceManager)
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_21 = data_sources_.DataSourceManager()
    assert isinstance(var_21, data_sources_.DataSourceManager)
    assert (
        f"{type(var_21.repository).__module__}.{type(var_21.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_22 = var_21.list_sources()
    var_23 = data_sources_.DataSourceManager.format_sources_table(sources=var_22)
    assert var_23 == "No property data sources found."
    var_24 = data_sources_.utc_now_iso()
    var_25 = data_sources_.validate_name(name=var_24)
    var_26 = data_sources_.DataSourceManager()
    assert isinstance(var_26, data_sources_.DataSourceManager)
    assert (
        f"{type(var_26.repository).__module__}.{type(var_26.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_27 = var_26.list_sources()
    var_28 = data_sources_.DataSourceManager.format_sources_table(sources=var_27)
    assert var_28 == "No property data sources found."
    var_29 = data_sources_.DataSourceManager()
    assert isinstance(var_29, data_sources_.DataSourceManager)
    assert (
        f"{type(var_29.repository).__module__}.{type(var_29.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_30 = data_sources_.DataSourceManager()
    assert isinstance(var_30, data_sources_.DataSourceManager)
    assert (
        f"{type(var_30.repository).__module__}.{type(var_30.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_31 = var_30.list_sources()
    var_32 = data_sources_.DataSourceManager.format_sources_table(sources=var_31)
    assert var_32 == "No property data sources found."
    data_sources_.utc_now_iso()
    var_34 = "schedule_name"
    assert var_34 == "schedule_name"
    var_35 = data_sources_.validate_name(name=var_34)
    assert var_35 == "schedule_name"
    data_sources_.SourceRepository(**var_25)
