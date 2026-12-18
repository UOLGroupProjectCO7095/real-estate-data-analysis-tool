# ==============================================================================
# File: test/white_box/test_cli.py
# Purpose: Pynguin white-box branch-coverage tests (--algorithm DYNAMOSA) for src/cli.py.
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
import src.cli

cli_ = sys.modules["src.cli"]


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
    var_30 = cli_.handle_import_csv_data(
        input_fn=cli_.handle_run_automated_collection, output_fn=bytes
    )
    assert var_30 == 0


def test_1():
    var_30 = cli_.handle_import_csv_data(
        target_csv_path={
            "web_scraper": False,
            "Extract and report records without writing to Data/properties.csv.": -1001.46,
        },
        input_fn=str,
    )
    assert var_30 == 1


@pytest.mark.xfail(strict=True)
def test_2():
    cli_.handle_run_automated_collection(manager=(), input_fn=set())


def test_3():
    var_33 = cli_.handle_manage_property_data_sources(
        target_csv_path="nDescription (optional): nn"
    )
    assert var_33 == 0


def test_4():
    var_1 = cli_.handle_manage_property_data_sources
    var_2 = cli_.handle_import_csv_data(input_fn=var_1)
    assert var_2 == 1
    var_53 = cli_.handle_manage_property_data_sources()
    assert var_53 == 0
    cli_.build_parser()


@pytest.mark.xfail(strict=True)
def test_5():
    cli_.build_parser()
    var_1 = cli_.handle_manage_property_data_sources
    var_2 = cli_.handle_import_csv_data(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(
        target_csv_path=b"\xb6\xc8\xa2'\xbdcQ\\\x1b\x17\x01\xf1N"
    )
    assert var_4 == 0
    cli_.handle_manage_property_data_sources()
    cli_.handle_manage_property_data_sources()
    cli_.handle_import_csv_data()
    cli_.build_parser()
    cli_.build_parser()
    var_23 = cli_.handle_import_csv_data()
    cli_.handle_manage_property_data_sources(input_fn=var_23)


def test_6():
    cli_.build_parser()


@pytest.mark.xfail(strict=True)
def test_7():
    cli_.handle_import_csv_data(target_csv_path=-93, input_fn=dict)
