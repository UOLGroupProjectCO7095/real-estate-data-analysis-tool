# ==============================================================================
# File: test/black_box/test_data_sources.py
# Purpose: Pynguin black-box random tests (--algorithm RANDOM) for src/data_sources.py.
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
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )


def test_1():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.utc_now_iso()


@pytest.mark.xfail(strict=True)
def test_2():
    var_0 = data_sources_.DataSourceManager(
        repository="public_recordswDescription [wLondonwType ["
    )
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert var_0.repository == "public_recordswDescription [wLondonwType ["
    var_1 = data_sources_.validate_location
    var_0.get_source(identifier=var_1)


def test_3():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=-4273)


@pytest.mark.xfail(strict=True)
def test_4():
    var_0 = "w(P\rgJ_Y7g |/\x0c"
    assert var_0 == "w(P\rgJ_Y7g |/\x0c"
    var_2 = "Source ID or name to update.6command6list"
    assert var_2 == "Source ID or name to update.6command6list"
    var_3 = data_sources_.DataSourceManager(repository=-2032.6)
    assert isinstance(var_3, data_sources_.DataSourceManager)
    assert var_3.repository == pytest.approx(-2032.6, abs=0.01, rel=0.01)
    var_4 = "Z'gwTBQ[;k"
    assert var_4 == "Z'gwTBQ[;k"
    var_3.remove_source(identifier=var_4)


@pytest.mark.xfail(strict=True)
def test_5():
    data_sources_.SourceRepository(**b"\x00\x85O\xf3\xac\xfa\xbf")


@pytest.mark.xfail(strict=True)
def test_6():
    data_sources_.SourceRepository()


def test_7():
    var_0 = bool
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=var_0)


def test_8():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=0.0)


@pytest.mark.xfail(strict=True)
def test_9():
    data_sources_.SourceRepository(**{'G"9'})


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_0.get_source(identifier=0.5)


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = bytes
    var_0.list_sources(active_only=var_1, source_type=var_1)


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = 'oDm ei"?%~1tM'
    assert var_1 == 'oDm ei"?%~1tM'
    var_0.get_source(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = object
    var_0.add_source(
        name=var_1,
        source_type=["", False, 1198.16],
        location=1.0,
        reliability_score=0.0,
        metadata=set(),
    )


def test_14():
    var_0 = [
        -856,
        "\n         PROPERTY DATA COLLECTION & SOURCE MANAGEMENT          \n-Collected -properties.csv-' already exists.",
        -824,
        -1976,
        True,
    ]
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_location(location=(), source_type=var_0)


@pytest.mark.xfail(strict=True)
def test_15():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = lambda *args, **kwargs: "Collected :Update an existing data source."
    var_0.add_source(
        name=var_0, source_type=var_0, location=var_1, metadata="ey&v84syF<d"
    )


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_0.remove_source(identifier=var_0)


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = "1TA"
    assert var_1 == "1TA"
    var_2 = lambda *args, **kwargs: False
    var_0.add_source(name=var_1, source_type=var_2, location=var_2)


@pytest.mark.xfail(strict=True)
def test_18():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = ":6Update an existing data source.6Source location (URL or path) must be non-empty.6realestate"
    assert (
        var_1
        == ":6Update an existing data source.6Source location (URL or path) must be non-empty.6realestate"
    )
    var_2 = lambda *args, **kwargs: 850
    data_sources_.DataSource(
        name=var_1, source_type=var_0, location=var_1, is_active=var_2
    )


@pytest.mark.xfail(strict=True)
def test_19():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.SourceRepository()


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = ")G_\x0b_"
    assert var_1 == ")G_\x0b_"
    var_2 = 721.53
    assert var_2 == pytest.approx(721.53, abs=0.01, rel=0.01)
    var_0.add_source(
        name=var_1,
        source_type=2791,
        location=var_1,
        description=[],
        reliability_score=var_2,
    )


def test_21():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_name(name=93)


@pytest.mark.xfail(strict=True)
def test_22():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_1 = data_sources_.utc_now_iso
    var_2 = "--type:--description:--description:https://amberstudent.com/places/search/leicester-1811058253133"
    assert (
        var_2
        == "--type:--description:--description:https://amberstudent.com/places/search/leicester-1811058253133"
    )
    data_sources_.DataSource(
        name=var_1, source_type=var_1, location=var_2, description=False, metadata=var_2
    )


@pytest.mark.xfail(strict=True)
def test_23():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_0.get_source(identifier=True)


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = data_sources_.DataSourceManager()
    assert isinstance(var_0, data_sources_.DataSourceManager)
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    data_sources_.SourceRepository()
