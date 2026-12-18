# ==============================================================================
# File: test/white_box/test_data_sources.py
# Purpose: Pynguin white-box branch-coverage tests (--algorithm DYNAMOSA) for src/data_sources.py.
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
    _pynguin_random.seed(42)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(42)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.mark.xfail(strict=True)
def test_0():
    var_6 = data_sources_.validate_name(name="uilj>_")
    data_sources_.DataSource(
        name=var_6,
        source_type=var_6,
        location=complex(-3029.0, 119.106522),
        reliability_score=b"\xe6\xe9s\xfc\xf5\xe0\x86,C\xe9\xadY\xe3Td\x96j\xf1",
        is_active=(),
        metadata=var_6,
        source_id=var_6,
    )


@pytest.mark.xfail(strict=True)
def test_1():
    data_sources_.DataSource(
        name="4-",
        source_type=[],
        location="&^6v*YL3`8o@hZ\\ D",
        reliability_score=-1357.24,
        is_active=False,
        updated_at="utf-8-sig,ID:          ,https://www.rightmove.co.uk/property-to-arent/Birmingham.html6$-!q~aY6N\rl;J,chFVqD;#.+k",
    )


def test_2():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_name(name=False)


def test_3():
    var_2 = data_sources_.DataSourceManager()
    var_2.list_sources(active_only=True)


def test_4():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data=1270)


def test_5():
    data_sources_.DataSourceManager()


def test_6():
    data_sources_.DataSourceManager(repository=True)


@pytest.mark.xfail(strict=True)
def test_7():
    var_2 = data_sources_.DataSourceManager()
    var_2.list_sources(active_only=False, source_type=3, min_reliability=0.5)


@pytest.mark.xfail(strict=True)
def test_8():
    data_sources_.DataSourceManager.format_sources_table(
        sources=b"\x13\x08,\xf5\xe7c++\xb5S\xc1\xd6\xbc\x1a\x9b3"
    )


@pytest.mark.xfail(strict=True)
def test_9():
    data_sources_.validate_name(
        name="16https://www.rightmove.co.uk/property-to-rent/Manchester.html6g$-!q~aY6g$-!q~aY"
    )
    var_8 = data_sources_.DataSourceManager()
    var_9 = complex
    var_8.get_source(identifier=var_9)


@pytest.mark.xfail(strict=True)
def test_10():
    var_2 = data_sources_.DataSourceManager()
    var_2.get_source(identifier="c(\x0b|Lste\r9HPB`")


def test_11():
    data_sources_.validate_name(name="\nd")


def test_12():
    data_sources_.utc_now_iso()


def test_13():
    var_13 = data_sources_.SourceType.CSV_FEED
    data_sources_.DataSource(
        name=var_13,
        source_type=var_13,
        location="https://www.rightmove.co.uk/property-to-rent/Birmingham.html6$-!q~aY6N\rl;J,cahFVqD;#.+k",
        updated_at="\x0bb%|RP",
    )


def test_14():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score={1268})


@pytest.mark.xfail(strict=True)
def test_15():
    var_59 = data_sources_.DataSourceManager()
    var_59.remove_source(
        identifier="https://www.rightmove.co.uk/property-to-rent/Birmingham.html6$-!q~aY6N\rl;J,chaFVqD;#.+k_https://www.rightmove.co.uk/property-to-rent/Birmingham.htaml6$-!q~aY6N\rl;J,chFVqD;#.+k_https://www.rightmove.co.uk/property-to-rent/Birmingham.html6$-!q~aY6N\rl;J,chFVqD;#a.+k"
    )


def test_16():
    data_sources_.validate_location(
        location="https://www.rightmove.co.uk/property-to-rent/Birmingham.hatml6$-!q~aY6N\rl;J,chFVqD;#.+k",
        source_type=[],
    )


@pytest.mark.xfail(strict=True)
def test_17():
    data_sources_.validate_location(location="J", source_type=[])


def test_18():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=-1700)


def test_19():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_location(location=None, source_type=True)


@pytest.mark.xfail(strict=True)
def test_20():
    var_2 = data_sources_.DataSourceManager()
    var_2.get_source(identifier="")


@pytest.mark.xfail(strict=True)
def test_21():
    var_2 = data_sources_.DataSourceManager(repository=complex(1972.0, -2889.561671))
    var_2.list_sources(active_only=False, min_reliability=1816.99)


def test_22():
    data_sources_.DataSourceManager.format_sources_table(sources=False)


def test_23():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.DataSource.from_dict(data={"5": "K5x~\t[D'KlN6>\ni}"})


def test_24():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_location(location="\r", source_type=[-416, 1685])


def test_25():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_reliability_score(score=True)


def test_26():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_name(name="")


@pytest.mark.xfail(strict=True)
def test_27():
    data_sources_.validate_location(location="https:/_", source_type=[])


def test_28():
    with pytest.raises(InvalidSourceDataError):
        data_sources_.validate_name(
            name="Target CSV path when --persist is set (default: -https://www.rightmove.co.uk/property-toa-rent/Birmingham.html6$-!q~aY6N\rl;J,chFVqD;#.+k"
        )


@pytest.mark.xfail(strict=True)
def test_29():
    var_13 = data_sources_.SourceType.CSV_FEED
    var_14 = "<\x0c/p+7?U8"
    var_15 = "|ux\ttH!q]M"
    var_16 = int
    data_sources_.DataSource(
        name=var_14,
        source_type=var_13,
        location=var_15,
        description=var_16,
        metadata=var_16,
    )


def test_30():
    var_13 = data_sources_.SourceType.CSV_FEED
    data_sources_.DataSource(
        name=var_13,
        source_type=var_13,
        location="Remove an unwanted data source.",
        metadata={},
        source_id=var_13,
    )


@pytest.mark.xfail(strict=True)
def test_31():
    var_13 = data_sources_.SourceType.CSV_FEED
    var_14 = "<\x0c/p+7?E8"
    var_19 = 'BGd"Viz0\'VS}"QR8'
    data_sources_.DataSource(
        name=var_19, source_type=var_13, location=var_14, is_active=var_19
    )


def test_32():
    var_13 = data_sources_.SourceType.MLS
    var_20 = data_sources_.DataSource(
        name=var_13,
        source_type=var_13,
        location="https://www.rightmove.co.uk/property-to-rent/Birmingham.html6$-!q~aY6N\rl;J,cahFVqD;#.+k",
        updated_at="\x0bb%|RP",
    )
    var_21 = var_20.to_dict()
    data_sources_.DataSource.from_dict(data=var_21)


def test_33():
    var_13 = data_sources_.SourceType.API
    var_27 = data_sources_.DataSource(
        name=var_13,
        source_type=var_13,
        location="https://www.rightmove.co.uk/property-to-rent/Birmingham.html6$-!q~aY6N\rl;J,cahFVqD;#.+k",
        updated_at="\x0bb%|RP",
    )
    data_sources_.DataSourceManager.format_source_details(source=var_27)


def test_34():
    var_13 = data_sources_.SourceType.CSV_FEED
    var_30 = data_sources_.DataSource(
        name="9 AuS/)=hzU}NFpN ",
        source_type=var_13,
        location=var_13,
        description=var_13,
        source_id="jf\tR]8tM|lpS~yKrk^B",
        created_at=var_13,
    )
    data_sources_.DataSourceManager.format_source_details(source=var_30)


@pytest.mark.xfail(strict=True)
def test_35():
    var_13 = data_sources_.SourceType.CSV_FEED
    var_27 = data_sources_.DataSource(
        name=var_13,
        source_type=var_13,
        location="https://www.rightmove.co.uk/property-to-rent/Birmingham.html6$-!q~aY6N\rl;J,cahFVqD;#.+k",
        updated_at="\x0bb%|RP",
    )
    var_28 = data_sources_.DataSourceManager()
    var_28.add_source(name=var_27, source_type=var_13, location=var_28)


@pytest.mark.xfail(strict=True)
def test_36():
    var_13 = data_sources_.SourceType.CSV_FEED
    var_28 = data_sources_.DataSourceManager()
    var_29 = -1541.51
    var_28.add_source(
        name=var_13,
        source_type=var_13,
        location=None,
        description=var_13,
        reliability_score=var_29,
        metadata=var_28,
    )
