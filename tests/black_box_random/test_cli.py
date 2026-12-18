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
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0


def test_1():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()


def test_2():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    cli_.build_parser()
    var_3 = lambda *args, **kwargs: "--storage"
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1


def test_3():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_8 == 1


def test_4():
    cli_.build_parser()


def test_5():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_3 = str
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1


def test_6():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_10 == 0
    cli_.build_parser()
    var_12 = lambda *args, **kwargs: "--storage"
    var_13 = cli_.handle_import_csv_data(input_fn=var_12)
    assert var_13 == 1
    var_14 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_14 == 0
    cli_.build_parser()
    var_16 = cli_.handle_import_csv_data(input_fn=var_12)
    assert var_16 == 1
    cli_.build_parser()


def test_7():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_8 == 1
    var_9 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_9 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_12 = str
    var_13 = cli_.handle_import_csv_data(input_fn=var_12)
    assert var_13 == 1
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0


def test_8():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_8 == 1
    var_9 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_11 == 0
    cli_.build_parser()
    var_13 = lambda *args, **kwargs: "--storage"
    var_14 = cli_.handle_import_csv_data(input_fn=var_13)
    assert var_14 == 1
    cli_.build_parser()
    cli_.build_parser()


def test_9():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0


def test_10():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    var_2 = cli_.handle_import_csv_data()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_4 == 0
    cli_.build_parser()
    var_6 = lambda *args, **kwargs: "--storage"
    var_7 = cli_.handle_import_csv_data(input_fn=var_6)
    assert var_7 == 1
    cli_.build_parser()


def test_11():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    cli_.build_parser()
    var_3 = lambda *args, **kwargs: "--storage"
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1
    cli_.build_parser()
    var_6 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_8 == 0
    cli_.build_parser()
    var_10 = lambda *args, **kwargs: "--storage"
    var_11 = cli_.handle_import_csv_data(input_fn=var_10)
    assert var_11 == 1
    var_12 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_12 == 0
    cli_.build_parser()
    var_14 = cli_.handle_import_csv_data(input_fn=var_10)
    assert var_14 == 1
    var_15 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_15 == 0
    cli_.build_parser()
    cli_.build_parser()


def test_12():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_8 == 1
    cli_.build_parser()
    var_10 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_10 == 0
    cli_.build_parser()
    cli_.build_parser()


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_3 = str
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1
    cli_.handle_run_automated_collection(target_csv_path=2215.95, output_fn=var_3)


@pytest.mark.xfail(strict=True)
def test_14():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: "--storage"
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_8 == 1
    cli_.handle_manage_property_data_sources(manager={}, input_fn=var_6)


@pytest.mark.xfail(strict=True)
def test_15():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_3 = str
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_9 == 0
    cli_.build_parser()
    var_11 = lambda *args, **kwargs: "--storage"
    var_12 = cli_.handle_import_csv_data(input_fn=var_11)
    assert var_12 == 1
    var_13 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_13 == 0
    cli_.build_parser()
    var_15 = cli_.handle_import_csv_data(input_fn=var_11)
    assert var_15 == 1
    var_16 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_16 == 0
    cli_.build_parser()
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    cli_.build_parser()
    var_3 = lambda *args, **kwargs: "--storage"
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1
    cli_.build_parser()
    cli_.handle_manage_property_data_sources(
        output_fn=complex(601.231871, 2203.8), target_csv_path={'G"9'}
    )


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_3 = str
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_7 == 0
    cli_.build_parser()
    var_9 = lambda *args, **kwargs: "--storage"
    var_10 = cli_.handle_import_csv_data(input_fn=var_9)
    assert var_10 == 1
    var_11 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_13 == 0
    cli_.build_parser()
    var_15 = lambda *args, **kwargs: "--storage"
    var_16 = cli_.handle_import_csv_data(input_fn=var_15)
    assert var_16 == 1
    var_17 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_17 == 0
    cli_.build_parser()
    var_19 = cli_.handle_import_csv_data(input_fn=var_15)
    assert var_19 == 1
    cli_.build_parser()
    cli_.handle_run_automated_collection(manager=None, target_csv_path=var_3)


@pytest.mark.xfail(strict=True)
def test_18():
    var_0 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_0 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_3 = str
    var_4 = cli_.handle_import_csv_data(input_fn=var_3)
    assert var_4 == 1
    cli_.handle_run_automated_collection(manager=var_3, input_fn=set())


@pytest.mark.xfail(strict=True)
def test_19():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_4 == 0
    cli_.build_parser()
    var_6 = lambda *args, **kwargs: "--storage"
    var_7 = cli_.handle_import_csv_data(input_fn=var_6)
    assert var_7 == 1
    var_8 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_8 == 0
    cli_.build_parser()
    var_10 = cli_.handle_import_csv_data(input_fn=var_6)
    assert var_10 == 1
    var_11 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources(
        manager=(530.66, "]\x0cbYEP5y*0SqK'aX")
    )
    assert var_12 == 0
    cli_.build_parser()
    var_14 = lambda *args, **kwargs: "--storage"
    var_15 = cli_.handle_import_csv_data(input_fn=var_14)
    assert var_15 == 1
    cli_.build_parser()
    var_17 = lambda *args, **kwargs: True
    cli_.handle_run_automated_collection(manager=var_17)
