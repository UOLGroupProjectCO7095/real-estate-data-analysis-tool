# ==============================================================================
# File: test/black_box/test_cli.py
# Purpose: Pynguin black-box random tests (--algorithm RANDOM) for src/cli.py.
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
import src.cli

cli_ = sys.modules["src.cli"]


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
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0


def test_1():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()


def test_2():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    cli_.build_parser()
    var_3 = lambda *args, **kwargs: "--storage"
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1


def test_3():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_8 == 1


def test_4():
    cli_.build_parser()


def test_5():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_3 = str
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1


def test_6():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_10 == 0
    cli_.build_parser()
    var_12 = lambda *args, **kwargs: "--storage"
    var_13 = cli_.handle_import_csv_data(input_fn=var_12)
    assert var_13 == 1
    var_14 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_14 == 0
    cli_.build_parser()
    var_16 = cli_.handle_import_csv_data(input_fn=var_12)
    assert var_16 == 1
    cli_.build_parser()


def test_7():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_8 == 1
    var_9 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_9 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_12 = str
    var_13 = cli_.handle_import_csv_data(input_fn=var_12)
    assert var_13 == 1
    var_14 = cli_.handle_extract_property_prices()
    assert var_14 == 0


def test_8():
    var_0 = cli_.handle_import_csv_data(target_csv_path=[])
    assert var_0 == 0


def test_9():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    var_2 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_5 = str
    var_6 = cli_.handle_import_csv_data(input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_manage_property_data_sources(target_csv_path=var_6)
    assert var_9 == 0


def test_10():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_8 == 1
    var_9 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_10 == 0
    cli_.build_parser()
    var_12 = lambda *args, **kwargs: "--storage"
    var_13 = cli_.handle_import_csv_data(input_fn=var_12)
    assert var_13 == 1
    var_14 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_14 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_17 = cli_.handle_import_csv_data()
    assert var_17 == 0


def test_11():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    var_2 = cli_.handle_import_csv_data(target_csv_path=[])
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices()
    assert var_5 == 0


def test_12():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_3 = str
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_import_csv_data(target_csv_path=[])
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(input_fn=var_3, output_fn=var_3)
    assert var_6 == 1


def test_13():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    var_2 = cli_.handle_import_csv_data(target_csv_path=[])
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_import_csv_data(target_csv_path=[])
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_9 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_12 = str
    var_13 = cli_.handle_import_csv_data(input_fn=var_12)
    assert var_13 == 1
    var_14 = cli_.handle_import_csv_data(target_csv_path=[])
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(input_fn=var_12, output_fn=var_12)
    assert var_15 == 1
    var_16 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_16 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_19 = str
    var_20 = cli_.handle_import_csv_data(input_fn=var_19)
    assert var_20 == 1
    var_21 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_23 == 0
    cli_.build_parser()
    var_25 = lambda *args, **kwargs: "--storage"
    var_26 = cli_.handle_import_csv_data(input_fn=var_25)
    assert var_26 == 1
    var_27 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_27 == 0
    cli_.build_parser()
    var_29 = cli_.handle_import_csv_data(input_fn=var_25)
    assert var_29 == 1
    cli_.build_parser()
    var_31 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_32 == 0
    cli_.build_parser()
    var_34 = lambda *args, **kwargs: "--storage"
    var_35 = cli_.handle_import_csv_data(input_fn=var_34)
    assert var_35 == 1
    var_36 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_36 == 0
    var_37 = cli_.handle_import_csv_data()
    assert var_37 == 0


def test_14():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    var_2 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_4 == 0
    cli_.build_parser()
    var_6 = lambda *args, **kwargs: "--storage"
    var_7 = cli_.handle_import_csv_data(input_fn=var_6)
    assert var_7 == 1
    var_8 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_8 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_11 = str
    var_12 = cli_.handle_import_csv_data(input_fn=var_11)
    assert var_12 == 1
    var_13 = cli_.handle_import_csv_data(target_csv_path=[])
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(input_fn=var_11, output_fn=var_11)
    assert var_14 == 1
    cli_.build_parser()
    var_16 = cli_.handle_import_csv_data(target_csv_path=[])
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(target_csv_path={})
    assert var_17 == 0


@pytest.mark.xfail(strict=True)
def test_15():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_3 = str
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1
    cli_.handle_run_automated_collection(target_csv_path=2215.95, output_fn=var_3)


@pytest.mark.xfail(strict=True)
def test_16():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_3 == 0
    cli_.build_parser()
    var_5 = lambda *args, **kwargs: "--storage"
    var_6 = cli_.handle_import_csv_data(input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_import_csv_data(input_fn=var_5)
    assert var_9 == 1
    var_10 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_10 == 0
    cli_.build_parser()
    var_12 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_12 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_15 = str
    var_16 = cli_.handle_import_csv_data(input_fn=var_15)
    assert var_16 == 1
    var_17 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_18 == 0
    cli_.build_parser()
    var_20 = lambda *args, **kwargs: "--storage"
    var_21 = cli_.handle_import_csv_data(input_fn=var_20)
    assert var_21 == 1
    var_22 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_22 == 0
    cli_.handle_manage_property_data_sources(input_fn=var_20, output_fn=var_12)


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = cli_.handle_import_csv_data(target_csv_path=[])
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_3 == 0
    cli_.build_parser()
    var_5 = lambda *args, **kwargs: "--storage"
    var_6 = cli_.handle_import_csv_data(input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_import_csv_data(input_fn=var_5)
    assert var_9 == 1
    cli_.handle_extract_property_prices(target_csv_path=var_1, input_fn=var_5)


@pytest.mark.xfail(strict=True)
def test_18():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_8 == 1
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_19():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.build_parser()
    var_3 = lambda *args, **kwargs: "--storage"
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_9 == 0
    cli_.build_parser()
    var_11 = lambda *args, **kwargs: "--storage"
    var_12 = cli_.handle_import_csv_data(input_fn=var_11)
    assert var_12 == 1
    var_13 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_13 == 0
    cli_.build_parser()
    var_15 = cli_.handle_import_csv_data(input_fn=var_11)
    assert var_15 == 1
    var_16 = cli_.handle_extract_property_prices(
        source_csv_path=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_16 == 0
    cli_.handle_import_csv_data(target_csv_path=var_8, input_fn=var_3, output_fn=var_2)
