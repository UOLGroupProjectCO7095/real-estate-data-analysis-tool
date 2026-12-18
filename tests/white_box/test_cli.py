# ==============================================================================
# File: test/white_box/test_cli.py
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
        x = 1797615170019010800
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
import sys
import src.cli

cli_ = sys.modules["src.cli"]


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1797615170019010800)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797615170019010800)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.mark.xfail(strict=True)
def test_0():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0
    cli_.build_parser()
    var_2 = int
    cli_.handle_import_csv_data(input_fn=var_2)


@pytest.mark.xfail(strict=True)
def test_1():
    cli_.handle_extract_property_specifications(
        target_csv_path=b"mK{v\x13\xe8\xf3", input_fn=cli_.handle_import_csv_data
    )


@pytest.mark.xfail(strict=True)
def test_2():
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = cli_.handle_import_csv_data(input_fn=cli_.handle_extract_property_locations)
    assert var_0 == 1
    cli_.build_parser()
    var_2 = lambda *args, **kwargs: "cmdc'1fa?seMT\n~,}w"
    var_3 = cli_.handle_extract_property_prices(source_csv_path=[], input_fn=var_2)
    assert var_3 == 1
    cli_.handle_run_automated_collection(
        manager=var_2, target_csv_path={"extract-specs": True}, input_fn=var_0
    )


@pytest.mark.xfail(strict=True)
def test_4():
    var_5 = cli_.handle_extract_property_prices(
        input_fn=lambda *args, **kwargs: 'C3R/zP"@{8u;o>3\nxu', output_fn=str
    )
    assert var_5 == 1
    cli_.handle_manage_property_data_sources(
        input_fn=var_5, output_fn=["1=(o[9WR\r", 9]
    )


@pytest.mark.xfail(strict=True)
def test_5():
    cli_.handle_extract_property_prices(
        source_csv_path=[-1391.81, ",((=U;}~ ", -1033],
        input_fn=tuple,
        output_fn=lambda *args, **kwargs: "3",
    )


def test_6():
    var_3 = cli_.handle_extract_property_prices()
    assert var_3 == 0


def test_7():
    var_0 = cli_.handle_import_csv_data(input_fn=cli_.handle_extract_property_locations)
    assert var_0 == 1
    cli_.build_parser()
    var_29 = cli_.handle_import_csv_data()
    assert var_29 == 0
    cli_.build_parser()
    cli_.build_parser()


@pytest.mark.xfail(strict=True)
def test_8():
    cli_.handle_extract_property_specifications(
        source_csv_path=10, target_csv_path=None
    )


def test_9():
    var_3 = cli_.handle_extract_property_specifications(target_csv_path=())
    assert var_3 == 0


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = lambda *args, **kwargs: False
    cli_.handle_manage_property_data_sources(
        manager=complex(-1236.8431, 2730.10245), output_fn=var_0, target_csv_path=[]
    )


@pytest.mark.xfail(strict=True)
def test_11():
    cli_.handle_manage_property_data_sources(
        target_csv_path=b'^\x87d\xfer"\x8f!\xad\x19\xd7.\x11\x1d\xdd\x15\x03\xac'
    )


def test_12():
    cli_.build_parser()


def test_13():
    var_5 = cli_.handle_extract_property_locations(output_fn={})
    assert var_5 == 0


def test_14():
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0


@pytest.mark.xfail(strict=True)
def test_15():
    cli_.handle_manage_property_data_sources(input_fn=True)


@pytest.mark.xfail(strict=True)
def test_16():
    cli_.build_parser()
    cli_.handle_extract_property_locations(input_fn={})


@pytest.mark.xfail(strict=True)
def test_17():
    cli_.handle_extract_property_specifications(
        target_csv_path=b"\xf5Ue9\x9b\t\xe2|\xb5\xc4\xf8\x7f\xed\x98\xe6\xe2",
        input_fn=lambda *args, **kwargs: "d0#\n;Y<\\Y6e7^FRENE ",
    )
