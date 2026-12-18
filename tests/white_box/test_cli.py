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
        x = 1797611971259961300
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
    _pynguin_random.seed(1797611971259961300)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797611971259961300)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.mark.xfail(strict=True)
def test_0():
    cli_.handle_import_csv_data(input_fn=int)


def test_1():
    var_31 = cli_.handle_import_csv_data()
    assert var_31 == 0


@pytest.mark.xfail(strict=True)
def test_2():
    var_0 = set
    var_16 = cli_.handle_import_csv_data(input_fn=var_0)
    assert var_16 == 1
    cli_.handle_run_automated_collection(manager=var_16, target_csv_path=[False, 1100])


def test_3():
    var_1 = cli_.handle_extract_property_prices()
    assert var_1 == 0


def test_4():
    var_0 = set
    var_16 = cli_.handle_import_csv_data(input_fn=var_0)
    assert var_16 == 1
    var_24 = cli_.handle_extract_property_locations(source_csv_path="I]*>\\54xz{:Jp492")
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(input_fn=str)
    assert var_25 == 1


def test_5():
    var_1 = cli_.handle_extract_property_prices(target_csv_path={})
    assert var_1 == 0
    var_23 = cli_.handle_extract_property_locations(
        target_csv_path=None, input_fn=lambda *args, **kwargs: "CHu'9TSf5"
    )
    assert var_23 == 1


@pytest.mark.xfail(strict=True)
def test_6():
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    cli_.handle_extract_property_locations(input_fn=-578)


def test_7():
    var_33 = cli_.handle_manage_property_data_sources()
    assert var_33 == 0


@pytest.mark.xfail(strict=True)
def test_8():
    cli_.build_parser()
    var_1 = cli_.handle_manage_property_data_sources(manager={"notts"})
    assert var_1 == 0
    var_2 = lambda *args, **kwargs: []
    var_3 = cli_.handle_extract_property_prices(target_csv_path=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    cli_.handle_extract_property_locations(
        input_fn={
            "Leeds": "name\ufeffInvalid CSV file: missing required column(s): \ufeff, new="
        }
    )


def test_9():
    cli_.build_parser()


def test_10():
    var_0 = set
    var_16 = cli_.handle_import_csv_data(input_fn=var_0)
    assert var_16 == 1


@pytest.mark.xfail(strict=True)
def test_11():
    cli_.handle_extract_property_prices(input_fn=bytes)


@pytest.mark.xfail(strict=True)
def test_12():
    cli_.handle_manage_property_data_sources(output_fn=object, target_csv_path=True)


@pytest.mark.xfail(strict=True)
def test_13():
    cli_.handle_run_automated_collection(
        target_csv_path="^7ODW=", input_fn=abs, output_fn=complex
    )


def test_14():
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=(False,), input_fn=lambda *args, **kwargs: "s/\x0cqrOW8%4rV'l"
    )
    assert var_1 == 1


@pytest.mark.xfail(strict=True)
def test_15():
    cli_.handle_manage_property_data_sources(input_fn=cli_.handle_import_csv_data)


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = str
    cli_.handle_extract_property_prices(
        source_csv_path={}, target_csv_path=var_0, input_fn=var_0
    )


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = str
    var_1 = cli_.handle_extract_property_prices(output_fn=var_0)
    assert var_1 == 0
    var_22 = cli_.handle_extract_property_prices(target_csv_path=1844)
    assert var_22 == 0
    cli_.handle_extract_property_locations(target_csv_path=-125.32, input_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_18():
    cli_.handle_extract_property_prices(
        source_csv_path=(), input_fn=lambda *args, **kwargs: "", output_fn=int
    )
