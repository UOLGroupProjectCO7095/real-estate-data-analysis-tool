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
        x = 1798235083852053700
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
    _pynguin_random.seed(1798235083852053700)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1798235083852053700)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.mark.xfail(strict=True)
def test_0():
    cli_.handle_import_csv_data(input_fn=())


def test_1():
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )


@pytest.mark.xfail(strict=True)
def test_2():
    cli_.handle_run_automated_collection(history_manager=())


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = repr
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_1 = cli_.handle_extract_property_prices(
        source_csv_path=complex(-10.026, 1803.8722),
        target_csv_path=None,
        input_fn=var_0,
    )
    assert var_1 == 1
    cli_.handle_run_automated_collection(output_fn=())


def test_4():
    var_4 = cli_.handle_extract_property_prices(output_fn=50.0)
    assert var_4 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_7 = cli_.handle_manage_collection_errors(manager=b"\xaf>ws\x80h}D")
    assert var_7 == 0


def test_5():
    var_12 = cli_.handle_manage_property_data_sources(
        output_fn=cli_.handle_extract_property_locations
    )
    assert var_12 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    cli_.build_parser()


def test_6():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_locations(output_fn=set())
    assert var_1 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )


def test_7():
    var_8 = cli_.handle_extract_property_specifications(output_fn=float)
    assert var_8 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )


def test_8():
    var_7 = cli_.handle_manage_collection_errors(manager=(), output_fn=str)
    assert var_7 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )


def test_9():
    var_12 = cli_.handle_manage_collection_errors(
        manager=complex(1880.61985, 1744.0415)
    )
    assert var_12 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )


@pytest.mark.xfail(strict=True)
def test_10():
    cli_.handle_manage_collection_errors(error_manager={"NG": -2394.62}, input_fn=int)


def test_11():
    var_0 = cli_.handle_view_collection_history(history_manager=True)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager=b"\xaf>ws\x80h}D")
    assert var_1 == 0


def test_12():
    var_0 = cli_.handle_extract_property_specifications()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_1 = bool
    var_2 = cli_.handle_import_csv_data(output_fn=var_1)
    assert var_2 == 0
    var_6 = cli_.handle_manage_property_data_sources(
        manager=var_0,
        error_manager="condo<--identifier<Each stored schedule must be a JSON object.",
        history_manager=var_2,
    )
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(output_fn=50.0)
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data
    var_9 = cli_.handle_view_collection_history(output_fn=var_8)
    assert var_9 == 0


@pytest.mark.xfail(strict=True)
def test_13():
    var_9 = cli_.handle_extract_property_locations(
        source_csv_path="RCjF=b[\rM\t", target_csv_path=[True]
    )
    assert var_9 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_10 = cli_.handle_manage_property_data_sources(manager=var_9)
    assert var_10 == 0
    var_11 = cli_.handle_view_collection_history
    cli_.handle_view_collection_history(history_manager=var_11, input_fn=var_11)


@pytest.mark.xfail(strict=True)
def test_14():
    cli_.handle_manage_property_data_sources(
        input_fn=cli_.handle_view_collection_history
    )


def test_15():
    cli_.build_parser()


def test_16():
    var_6 = cli_.handle_import_csv_data(
        input_fn=lambda *args, **kwargs: "V 3D<c[l;H0h[P ct"
    )
    assert var_6 == 1
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = cli_.handle_import_csv_data(
        input_fn=lambda *args, **kwargs: "Filter history by activity type (default: all)..Missing or unrecognized specification(s): ",
        output_fn=cli_.handle_extract_property_locations,
    )
    assert var_0 == 1
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    cli_.handle_run_automated_collection(manager=var_0)


@pytest.mark.xfail(strict=True)
def test_18():
    cli_.handle_run_automated_collection(input_fn=-1813)


@pytest.mark.xfail(strict=True)
def test_19():
    var_8 = cli_.build_parser()
    var_22 = cli_.handle_extract_property_prices(target_csv_path=set())
    assert var_22 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_9 = cli_.handle_import_csv_data(output_fn=1899)
    assert var_9 == 0
    cli_.build_parser()
    var_13 = cli_.handle_extract_property_prices(target_csv_path=var_8)
    assert var_13 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_14 = cli_.handle_view_collection_history()
    assert var_14 == 0
    cli_.handle_manage_collection_schedule(
        input_fn={
            ")": 2,
            "Expected datetime or string, got ": "bV_< q`4U2c`c-DlY",
            "Destination CSV path (default: ": "Rf)F",
        }
    )


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = cli_.handle_run_automated_collection
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_1 = cli_.handle_import_csv_data(output_fn=var_0)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices()
    assert var_2 == 0
    var_4 = cli_.handle_manage_collection_schedule(manager=var_0, target_csv_path=var_0)
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_manage_collection_schedule(
        scheduler=b"S\xb52\xde\xab\xbf\x17\xf6_"
    )
    assert var_7 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_8 = cli_.handle_manage_collection_errors(input_fn=var_0)
    assert var_8 == 0
    cli_.handle_run_automated_collection(input_fn=var_0, output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_21():
    var_0 = tuple
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_1 = cli_.handle_manage_collection_schedule(output_fn=var_0)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices()
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "-UwBnSY4Bu*K4HAa"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    cli_.handle_run_automated_collection(input_fn=None)


@pytest.mark.xfail(strict=True)
def test_22():
    var_14 = cli_.handle_import_csv_data(output_fn=-903)
    assert var_14 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_15 = lambda *args, **kwargs: "\r+](Wx*9"
    cli_.handle_manage_property_data_sources(
        input_fn=var_15, target_csv_path=complex(1682.232, 3805.497018), scheduler=None
    )


@pytest.mark.xfail(strict=True)
def test_23():
    cli_.handle_extract_property_prices(input_fn=0.9)


@pytest.mark.xfail(strict=True)
def test_24():
    var_11 = abs
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    cli_.handle_manage_property_data_sources(
        output_fn=var_11, scheduler=var_11, history_manager=var_11
    )


@pytest.mark.xfail(strict=True)
def test_25():
    cli_.handle_extract_property_specifications(
        source_csv_path={}, output_fn=cli_.handle_extract_property_prices
    )


@pytest.mark.xfail(strict=True)
def test_26():
    cli_.handle_extract_property_specifications(input_fn=())


@pytest.mark.xfail(strict=True)
def test_27():
    var_0 = repr
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    cli_.handle_extract_property_prices(
        source_csv_path=-355,
        target_csv_path=var_0,
        input_fn=lambda *args, **kwargs: "$LK",
    )


def test_28():
    var_10 = repr
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_11 = cli_.handle_extract_property_locations(input_fn=var_10)
    assert var_11 == 1


@pytest.mark.xfail(strict=True)
def test_29():
    repr
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    cli_.handle_extract_property_locations(input_fn=complex(161.0, 1422.7))


@pytest.mark.xfail(strict=True)
def test_30():
    repr
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    var_51 = lambda *args, **kwargs: "-UwBnSY4Bu*K4HAa"
    var_52 = cli_.handle_extract_property_specifications(input_fn=var_51)
    assert var_52 == 1
    cli_.handle_run_automated_collection(input_fn=None)


def test_31():
    var_10 = repr
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    cli_.build_parser()
    var_13 = cli_.handle_manage_property_data_sources(manager=var_10)
    assert var_13 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
