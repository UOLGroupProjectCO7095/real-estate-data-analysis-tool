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


@pytest.mark.xfail(strict=True)
def test_0():
    var_7 = cli_.handle_import_csv_data()
    assert var_7 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_1():
    var_0 = lambda *args, **kwargs: "Error: "
    cli_.handle_run_automated_collection(target_csv_path=var_0, output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_2():
    var_0 = cli_.build_parser
    cli_.handle_run_automated_collection(manager=var_0)


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = lambda *args, **kwargs: "S@b{c0r"
    var_1 = cli_.handle_extract_property_prices(source_csv_path=1.0, input_fn=var_0)
    assert var_1 == 1
    var_2 = cli_.handle_import_csv_data(target_csv_path=var_0)
    assert var_2 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_4():
    cli_.handle_manage_property_data_sources(input_fn=[], output_fn=None)


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = bytes
    var_1 = cli_.handle_import_csv_data(output_fn=var_0)
    assert var_1 == 0
    cli_.handle_manage_property_data_sources(input_fn=var_0)


def test_6():
    cli_.build_parser()


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0
    cli_.handle_import_csv_data(target_csv_path=("realestate", True))
    var_2 = lambda *args, **kwargs: "Error:|extract-prices"
    cli_.handle_extract_property_prices(input_fn=var_0, output_fn=var_2)


@pytest.mark.xfail(strict=True)
def test_8():
    cli_.build_parser()
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    cli_.handle_extract_property_prices(output_fn=())
    cli_.build_parser()
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    cli_.handle_extract_property_prices()
    cli_.handle_extract_property_prices(input_fn="]?*3:[_y3ny`\rDHI0ni")


@pytest.mark.xfail(strict=True)
def test_9():
    var_1 = cli_.handle_import_csv_data(output_fn=dict)
    assert var_1 == 0
    cli_.handle_manage_property_data_sources(
        manager=(False, "^I]g{@m#(", False), input_fn=hash, target_csv_path=False
    )


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = cli_.handle_manage_property_data_sources(
        target_csv_path=(
            "Extract and report prices without writing changes to CSV.",
            -2187.78,
            1815,
        )
    )
    assert var_0 == 0
    cli_.handle_run_automated_collection(target_csv_path=var_0)


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = lambda *args, **kwargs: "S@b{c0r"
    var_2 = cli_.handle_import_csv_data(target_csv_path=var_0)
    assert var_2 == 0
    var_3 = cli_.build_parser()
    cli_.build_parser()
    var_41 = cli_.handle_import_csv_data(input_fn=var_0, output_fn=var_0)
    assert var_41 == 1
    cli_.handle_import_csv_data(input_fn=var_3)


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = lambda *args, **kwargs: "S@b{c0r"
    var_1 = cli_.handle_extract_property_prices(source_csv_path=1.0, input_fn=var_0)
    assert var_1 == 1
    var_2 = cli_.handle_import_csv_data(input_fn=var_0, output_fn=repr)
    assert var_2 == 1
    cli_.build_parser()
    cli_.build_parser()
    cli_.handle_run_automated_collection()
