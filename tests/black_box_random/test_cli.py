# ==============================================================================
# File: test/black_box/test_cli.py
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
        x = 1798235100692126100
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
    _pynguin_random.seed(1798235100692126100)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1798235100692126100)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )


def test_1():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0


def test_2():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0


def test_3():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager=var_4)
    assert var_6 == 0


def test_4():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager=var_5)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = tuple
    var_13 = cli_.handle_view_collection_history(history_manager=var_12)
    assert var_13 == 0


def test_5():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0


def test_6():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0


def test_7():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager=var_11)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_import_csv_data()
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_schedule(scheduler=var_18)
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_import_csv_data()
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_schedule(scheduler=var_26)
    assert var_29 == 0
    var_30 = cli_.handle_import_csv_data()
    assert var_30 == 0
    var_31 = cli_.handle_manage_property_data_sources(
        error_manager=var_27, history_manager=True
    )
    assert var_31 == 0


def test_8():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_schedule(scheduler=var_11)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_import_csv_data()
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_schedule(scheduler=var_19)
    assert var_22 == 0
    var_23 = cli_.handle_import_csv_data()
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_import_csv_data()
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_errors(manager=var_28)
    assert var_30 == 0
    var_31 = cli_.handle_import_csv_data(target_csv_path=var_17)
    assert var_31 == 0


def test_9():
    var_0 = cli_.handle_manage_collection_schedule(manager={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )


def test_10():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_schedule(manager={})
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_schedule(
        scheduler=var_0, target_csv_path=var_0
    )
    assert var_4 == 0


def test_11():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors()
    assert var_7 == 0


def test_12():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    cli_.build_parser()


def test_13():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_schedule(manager={})
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_schedule(
        scheduler=var_2, target_csv_path=var_2
    )
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_schedule(scheduler=var_11)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_schedule(manager={})
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    cli_.build_parser()
    var_22 = cli_.handle_import_csv_data
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_23 = cli_.handle_import_csv_data(target_csv_path=-1, output_fn=var_22)
    assert var_23 == 0


def test_14():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager=var_4)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_schedule(scheduler=var_11)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_schedule(manager={})
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_schedule(
        scheduler=var_16, target_csv_path=var_16
    )
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_import_csv_data()
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_27 == 0
    var_28 = cli_.handle_import_csv_data()
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_31 == 0
    var_32 = cli_.handle_manage_collection_errors()
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_35 == 0
    var_36 = cli_.handle_import_csv_data()
    assert var_36 == 0
    var_37 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_37 == 0
    var_38 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_38 == 0
    var_39 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_39 == 0
    var_40 = cli_.handle_manage_collection_schedule(scheduler=var_37)
    assert var_40 == 0
    var_41 = cli_.handle_import_csv_data()
    assert var_41 == 0
    var_42 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_42 == 0
    var_43 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_43 == 0
    var_44 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_44 == 0
    var_45 = cli_.handle_import_csv_data()
    assert var_45 == 0
    cli_.build_parser()
    var_47 = cli_.handle_manage_collection_schedule(manager={})
    assert var_47 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_48 = cli_.handle_manage_property_data_sources()
    assert var_48 == 0


def test_15():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_schedule(manager={})
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_schedule(manager={})
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(
        scheduler=var_3, target_csv_path=var_3
    )
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors()
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_import_csv_data()
    assert var_19 == 0
    cli_.build_parser()
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_22 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_import_csv_data()
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_errors(manager=var_25)
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_30 == 0
    var_31 = cli_.handle_import_csv_data()
    assert var_31 == 0
    var_32 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_schedule(scheduler=var_32)
    assert var_35 == 0
    var_36 = cli_.handle_import_csv_data()
    assert var_36 == 0
    var_37 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_37 == 0
    var_38 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_38 == 0
    var_39 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_39 == 0
    var_40 = cli_.handle_import_csv_data()
    assert var_40 == 0
    var_41 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_41 == 0
    var_42 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_42 == 0
    var_43 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_43 == 0
    var_44 = cli_.handle_manage_collection_schedule(scheduler=var_41)
    assert var_44 == 0
    var_45 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_45 == 0
    var_46 = cli_.handle_import_csv_data()
    assert var_46 == 0


def test_16():
    var_0 = cli_.handle_manage_collection_schedule(manager={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule(scheduler=var_7)
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager=var_16)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    cli_.build_parser()
    var_24 = cli_.handle_import_csv_data(target_csv_path=[])
    assert var_24 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )


def test_17():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_schedule(scheduler=var_5)
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule(manager={})
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_import_csv_data()
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_schedule(scheduler=var_15)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_25 == 0
    var_26 = cli_.handle_import_csv_data()
    assert var_26 == 0
    cli_.build_parser()
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_29 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_30 == 0
    var_31 = cli_.handle_import_csv_data()
    assert var_31 == 0
    var_32 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_33 == 0
    var_34 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_errors()
    assert var_35 == 0
    var_36 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_36 == 0
    var_37 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_37 == 0
    var_38 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_38 == 0
    var_39 = cli_.handle_manage_collection_schedule(manager={})
    assert var_39 == 0
    var_40 = cli_.handle_manage_collection_schedule(
        scheduler=var_36, target_csv_path=var_36
    )
    assert var_40 == 0
    var_41 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_41 == 0
    var_42 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_42 == 0
    var_43 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_43 == 0
    var_44 = cli_.handle_import_csv_data()
    assert var_44 == 0
    var_45 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_45 == 0
    var_46 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_46 == 0
    var_47 = cli_.handle_manage_collection_errors(manager=var_45)
    assert var_47 == 0
    var_48 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_48 == 0
    var_49 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_49 == 0
    var_50 = cli_.handle_view_collection_history()
    assert var_50 == 0


def test_18():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_schedule(manager={})
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_schedule(
        scheduler=var_0, target_csv_path=var_0
    )
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_schedule(manager={})
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors()
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_import_csv_data()
    assert var_17 == 0
    cli_.build_parser()
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_errors(manager=var_23)
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_import_csv_data()
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_schedule(scheduler=var_30)
    assert var_33 == 0
    var_34 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_35 == 0
    var_36 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_36 == 0
    var_37 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_37 == 0
    var_38 = cli_.handle_import_csv_data()
    assert var_38 == 0
    var_39 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_39 == 0
    var_40 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_40 == 0
    var_41 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_41 == 0
    var_42 = cli_.handle_manage_collection_schedule(scheduler=var_39)
    assert var_42 == 0
    var_43 = cli_.handle_import_csv_data()
    assert var_43 == 0
    var_44 = cli_.handle_extract_property_locations()
    assert var_44 == 0


def test_19():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = hash
    var_9 = cli_.handle_manage_collection_schedule(
        manager=[
            "raw_text Sheffield Cardiff Endpoint URL (http/https) or feed path (for csv_feed).",
            1917,
            493.01,
        ],
        output_fn=var_8,
    )
    assert var_9 == 0


def test_20():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors()
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_schedule(manager={})
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_schedule(scheduler=var_13)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_schedule(scheduler=var_23)
    assert var_26 == 0
    var_27 = cli_.handle_import_csv_data()
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_30 == 0
    var_31 = cli_.handle_import_csv_data()
    assert var_31 == 0
    cli_.build_parser()
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_34 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_35 == 0
    var_36 = cli_.handle_manage_collection_schedule(manager={})
    assert var_36 == 0
    var_37 = cli_.handle_manage_collection_schedule(
        scheduler=var_33, target_csv_path=var_33
    )
    assert var_37 == 0
    var_38 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_38 == 0
    var_39 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_39 == 0
    var_40 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_40 == 0
    var_41 = cli_.handle_import_csv_data()
    assert var_41 == 0
    var_42 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_42 == 0
    var_43 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_43 == 0
    var_44 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_44 == 0
    var_45 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_45 == 0
    var_46 = cli_.handle_import_csv_data()
    assert var_46 == 0
    var_47 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_47 == 0
    var_48 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_48 == 0
    var_49 = cli_.handle_manage_collection_errors(manager=var_47)
    assert var_49 == 0
    var_50 = hash
    var_51 = cli_.handle_manage_collection_errors(output_fn=var_50)
    assert var_51 == 0


def test_21():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors()
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_schedule(manager={})
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_schedule(
        scheduler=var_8, target_csv_path=var_8
    )
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data()
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_schedule(scheduler=var_17)
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_specifications()
    assert var_21 == 0


def test_22():
    var_0 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )


def test_23():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_schedule(scheduler=var_5)
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_import_csv_data()
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager=var_15)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_22 == 0
    var_23 = cli_.handle_import_csv_data()
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_schedule(scheduler=var_24)
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_30 == 0
    var_31 = cli_.handle_import_csv_data()
    assert var_31 == 0
    var_32 = cli_.handle_manage_collection_schedule(manager={})
    assert var_32 == 0
    var_33 = cli_.handle_import_csv_data()
    assert var_33 == 0


def test_24():
    var_0 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_schedule(manager={})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_schedule(
        scheduler=var_1, target_csv_path=var_1
    )
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_schedule(manager={})
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data()
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager=var_17)
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_22 == 0
    var_23 = cli_.handle_import_csv_data()
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_errors()
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_30 == 0
    var_31 = cli_.handle_import_csv_data()
    assert var_31 == 0
    var_32 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_schedule(scheduler=var_32)
    assert var_35 == 0
    var_36 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_36 == 0
    var_37 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_37 == 0
    var_38 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_38 == 0
    var_39 = cli_.handle_import_csv_data()
    assert var_39 == 0
    cli_.build_parser()
    var_41 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_41 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_42 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_42 == 0
    var_43 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_43 == 0
    var_44 = cli_.handle_import_csv_data()
    assert var_44 == 0
    var_45 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_45 == 0
    var_46 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_46 == 0
    var_47 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_47 == 0
    var_48 = cli_.handle_manage_collection_schedule(scheduler=var_45)
    assert var_48 == 0
    var_49 = cli_.handle_import_csv_data()
    assert var_49 == 0
    var_50 = cli_.handle_extract_property_specifications()
    assert var_50 == 0


def test_25():
    var_0 = cli_.handle_manage_collection_schedule(manager={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_schedule(manager={})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_schedule(
        scheduler=var_1, target_csv_path=var_1
    )
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_schedule(scheduler=var_10)
    assert var_13 == 0
    var_14 = cli_.handle_import_csv_data()
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_import_csv_data()
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors()
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_27 == 0
    var_28 = cli_.handle_import_csv_data()
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager=var_29)
    assert var_31 == 0
    var_32 = cli_.handle_manage_collection_errors()
    assert var_32 == 0


def test_26():
    var_0 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )


def test_27():
    var_0 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_schedule(manager={})
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager=var_6)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = set
    var_13 = cli_.handle_manage_collection_schedule(output_fn=var_12)
    assert var_13 == 0


def test_28():
    var_0 = cli_.handle_manage_collection_schedule(manager={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_schedule(scheduler=var_11)
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_import_csv_data()
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors(manager=var_20)
    assert var_22 == 0
    var_23 = bool
    var_24 = cli_.handle_import_csv_data(output_fn=var_23)
    assert var_24 == 0


def test_29():
    var_0 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )


def test_30():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data()
    assert var_16 == 0
    cli_.build_parser()
    var_18 = cli_.handle_manage_collection_schedule(manager={})
    assert var_18 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors()
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_29 == 0
    var_30 = cli_.handle_import_csv_data()
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager=var_31)
    assert var_33 == 0
    var_34 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_errors(
        manager=var_15, target_csv_path={"\r>yQwjJ2RAosc", True, 95}
    )
    assert var_35 == 0


def test_31():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0


def test_32():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager=var_5)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_import_csv_data()
    assert var_17 == 0
    cli_.build_parser()
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors()
    assert var_26 == 0
    cli_.build_parser()


def test_33():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager=var_12)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_schedule(target_csv_path=[-1635.13])
    assert var_15 == 0


def test_34():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_import_csv_data()
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager=var_14)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0


def test_35():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule(scheduler=var_7)
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0


def test_36():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_schedule(manager={})
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_import_csv_data()
    assert var_17 == 0
    cli_.build_parser()
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_schedule(scheduler=var_23)
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_29 == 0
    var_30 = cli_.handle_import_csv_data()
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_31 == 0
    var_32 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_33 == 0
    var_34 = cli_.handle_manage_collection_schedule(scheduler=var_31)
    assert var_34 == 0
    var_35 = cli_.handle_import_csv_data()
    assert var_35 == 0
    var_36 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_36 == 0
    var_37 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_37 == 0
    var_38 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_38 == 0
    var_39 = cli_.handle_manage_collection_schedule(manager={})
    assert var_39 == 0
    var_40 = cli_.handle_manage_collection_schedule(
        scheduler=var_36, target_csv_path=var_36
    )
    assert var_40 == 0
    var_41 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_41 == 0
    var_42 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_42 == 0
    var_43 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_43 == 0
    var_44 = cli_.handle_import_csv_data()
    assert var_44 == 0
    var_45 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_45 == 0
    var_46 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_46 == 0
    var_47 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_47 == 0
    var_48 = cli_.handle_manage_collection_errors()
    assert var_48 == 0
    var_49 = cli_.handle_manage_collection_schedule(
        manager=var_45, target_csv_path=var_46
    )
    assert var_49 == 0


def test_37():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_schedule(scheduler=var_9)
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data()
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_schedule(scheduler=var_17)
    assert var_20 == 0
    var_21 = cli_.handle_import_csv_data()
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_import_csv_data()
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors()
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_schedule(manager={})
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_31 == 0
    var_32 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_35 == 0
    var_36 = cli_.handle_import_csv_data()
    assert var_36 == 0
    var_37 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_37 == 0
    var_38 = cli_.handle_extract_property_specifications()
    assert var_38 == 0
    var_39 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_39 == 0
    var_40 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_40 == 0
    var_41 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_41 == 0
    var_42 = cli_.handle_import_csv_data()
    assert var_42 == 0
    var_43 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_43 == 0
    var_44 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_44 == 0
    var_45 = cli_.handle_manage_collection_errors(manager=var_43)
    assert var_45 == 0
    var_46 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_46 == 0
    var_47 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_47 == 0
    var_48 = cli_.handle_manage_property_data_sources(history_manager=True)
    assert var_48 == 0


def test_38():
    var_0 = cli_.handle_manage_collection_errors()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )


def test_39():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule(manager={})
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_schedule(
        scheduler=var_7, target_csv_path=var_7
    )
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors()
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data()
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager=var_17)
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_21 == 0
    cli_.build_parser()


def test_40():
    var_0 = cli_.handle_import_csv_data(target_csv_path={}, output_fn=b"\x1f\x8b")
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )


def test_41():
    var_0 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(target_csv_path=var_0)
    assert var_1 == 0


def test_42():
    cli_.build_parser()


def test_43():
    var_0 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    cli_.build_parser()
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_schedule(scheduler=var_10)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_14 == 0
    cli_.build_parser()


def test_44():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_schedule(scheduler=var_11)
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_import_csv_data()
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_schedule(scheduler=var_20)
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_import_csv_data()
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors()
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_specifications(target_csv_path=var_0)
    assert var_32 == 0


def test_45():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors()
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_schedule(scheduler=var_13)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    cli_.build_parser()
    var_22 = cli_.handle_manage_collection_schedule(manager={})
    assert var_22 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_errors(
        error_manager=complex(2914.0, 3561.754)
    )
    assert var_25 == 0


def test_46():
    var_0 = cli_.handle_extract_property_specifications()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )


def test_47():
    var_0 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(target_csv_path=var_0)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors()
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors()
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_schedule(scheduler=var_16)
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors()
    assert var_21 == 0


def test_48():
    var_0 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_view_collection_history()
    assert var_1 == 0


def test_49():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data(target_csv_path={}, output_fn=b"\x1f\x8b")
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_9 == 0
    var_10 = cli_.handle_view_collection_history()
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_51():
    var_0 = list
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    cli_.handle_manage_collection_errors(input_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule(scheduler=var_7)
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager=var_16)
    assert var_18 == 0
    cli_.handle_run_automated_collection(output_fn=var_8)


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager=var_4)
    assert var_6 == 0
    var_7 = tuple
    cli_.handle_extract_property_specifications(
        source_csv_path=complex(673.0, 2081.57), input_fn=var_7
    )


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager=var_6)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_schedule(manager={})
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_import_csv_data()
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_schedule(scheduler=var_15)
    assert var_18 == 0
    var_19 = abs
    cli_.handle_view_collection_history(input_fn=var_19, output_fn=var_19)


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_import_csv_data()
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors()
    assert var_17 == 0
    var_18 = list
    cli_.handle_manage_collection_errors(
        manager=var_18, input_fn=None, output_fn=var_18
    )


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    cli_.build_parser()
    var_13 = cli_.handle_manage_collection_schedule(manager={})
    assert var_13 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_import_csv_data()
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors()
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_import_csv_data()
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_schedule(scheduler=var_26)
    assert var_29 == 0
    var_30 = cli_.handle_import_csv_data()
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_35 == 0
    var_36 = cli_.handle_import_csv_data()
    assert var_36 == 0
    var_37 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_37 == 0
    var_38 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_38 == 0
    var_39 = cli_.handle_manage_collection_errors(manager=var_37)
    assert var_39 == 0
    var_40 = cli_.handle_extract_property_specifications
    cli_.handle_extract_property_specifications(
        source_csv_path="httpmReliability mscriptm] ", input_fn=var_40, output_fn=var_0
    )


@pytest.mark.xfail(strict=True)
def test_57():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_import_csv_data()
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager=var_8)
    assert var_10 == 0
    cli_.handle_extract_property_prices(input_fn=-2265.18)


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = cli_.handle_manage_collection_schedule(manager={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_schedule(scheduler=var_5)
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_import_csv_data()
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors()
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_22 == 0
    var_23 = cli_.handle_import_csv_data()
    assert var_23 == 0
    cli_.build_parser()
    var_25 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_25 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_26 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_27 == 0
    var_28 = cli_.handle_import_csv_data()
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_30 == 0
    var_31 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_31 == 0
    var_32 = cli_.handle_manage_collection_schedule(scheduler=var_29)
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    var_34 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_34 == 0
    var_35 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_35 == 0
    var_36 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_36 == 0
    var_37 = cli_.handle_import_csv_data()
    assert var_37 == 0
    var_38 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_38 == 0
    var_39 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_39 == 0
    var_40 = cli_.handle_manage_collection_errors(manager=var_38)
    assert var_40 == 0
    var_41 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_41 == 0
    var_42 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_42 == 0
    var_43 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_43 == 0
    var_44 = cli_.handle_import_csv_data()
    assert var_44 == 0
    var_45 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_45 == 0
    var_46 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_46 == 0
    var_47 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_47 == 0
    var_48 = cli_.handle_manage_collection_schedule(manager={})
    assert var_48 == 0
    var_49 = cli_.handle_manage_collection_schedule(
        scheduler=var_45, target_csv_path=var_45
    )
    assert var_49 == 0
    cli_.handle_extract_property_locations(source_csv_path=var_2)


@pytest.mark.xfail(strict=True)
def test_59():
    var_0 = cli_.handle_extract_property_prices
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    cli_.handle_manage_property_data_sources(
        input_fn=var_0, scheduler=var_0, history_manager=var_0
    )


@pytest.mark.xfail(strict=True)
def test_60():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    cli_.build_parser()
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_import_csv_data()
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager=var_19)
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_schedule(manager={})
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_schedule(
        scheduler=var_24, target_csv_path=var_24
    )
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_31 == 0
    var_32 = cli_.handle_import_csv_data()
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    var_34 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_34 == 0
    var_35 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_35 == 0
    var_36 = cli_.handle_manage_collection_schedule(scheduler=var_33)
    assert var_36 == 0
    var_37 = cli_.handle_manage_collection_schedule(manager={})
    assert var_37 == 0
    var_38 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_38 == 0
    var_39 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_39 == 0
    var_40 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_40 == 0
    var_41 = cli_.handle_import_csv_data()
    assert var_41 == 0
    var_42 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_42 == 0
    var_43 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_43 == 0
    var_44 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_44 == 0
    var_45 = cli_.handle_import_csv_data()
    assert var_45 == 0
    var_46 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_46 == 0
    var_47 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_47 == 0
    var_48 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_48 == 0
    var_49 = cli_.handle_manage_collection_errors()
    assert var_49 == 0
    cli_.handle_extract_property_locations(
        source_csv_path=var_14, target_csv_path=var_15
    )


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors()
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_schedule(scheduler=var_12)
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data()
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_schedule(manager={})
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_schedule(
        scheduler=var_21, target_csv_path=var_21
    )
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_31 == 0
    var_32 = cli_.handle_import_csv_data()
    assert var_32 == 0
    cli_.build_parser()
    cli_.handle_run_automated_collection(target_csv_path=var_23)


@pytest.mark.xfail(strict=True)
def test_62():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_schedule(manager={})
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_schedule(
        scheduler=var_9, target_csv_path=var_9
    )
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_import_csv_data()
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_schedule(scheduler=var_18)
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_schedule(manager={})
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_import_csv_data()
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_errors(manager=var_28)
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    var_34 = cli_.handle_import_csv_data()
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_35 == 0
    var_36 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_36 == 0
    var_37 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_37 == 0
    var_38 = cli_.handle_manage_collection_errors()
    assert var_38 == 0
    var_39 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_39 == 0
    var_40 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_40 == 0
    var_41 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_41 == 0
    var_42 = cli_.handle_import_csv_data()
    assert var_42 == 0
    var_43 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_43 == 0
    var_44 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_44 == 0
    cli_.handle_view_collection_history(input_fn=var_12)


@pytest.mark.xfail(strict=True)
def test_63():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_import_csv_data()
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_schedule(scheduler=var_8)
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_schedule(manager={})
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_schedule(
        scheduler=var_13, target_csv_path=var_13
    )
    assert var_17 == 0
    var_18 = cli_.handle_view_collection_history
    cli_.handle_manage_property_data_sources(input_fn=var_18, output_fn=var_8)


@pytest.mark.xfail(strict=True)
def test_64():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors()
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_schedule(scheduler=var_13)
    assert var_16 == 0
    var_17 = cli_.handle_import_csv_data()
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_schedule(manager={})
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_schedule(
        scheduler=var_18, target_csv_path=var_18
    )
    assert var_22 == 0
    cli_.handle_manage_property_data_sources(
        manager=-1, input_fn=var_7, scheduler={"mcr": True}
    )


@pytest.mark.xfail(strict=True)
def test_65():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors()
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_schedule(manager={})
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_schedule(
        scheduler=var_12, target_csv_path=var_12
    )
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_19 == 0
    cli_.handle_extract_property_specifications(source_csv_path=[])


@pytest.mark.xfail(strict=True)
def test_66():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager=var_5)
    assert var_7 == 0
    var_8 = cli_.handle_run_automated_collection
    cli_.handle_view_collection_history(
        history_manager=-683.98, input_fn=var_8, output_fn=var_8
    )


@pytest.mark.xfail(strict=True)
def test_67():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_schedule(manager={})
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_schedule(
        scheduler=var_10, target_csv_path=var_10
    )
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    cli_.build_parser()
    var_22 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_22 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_23 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_import_csv_data()
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors()
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    var_34 = cli_.handle_import_csv_data()
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_35 == 0
    var_36 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_36 == 0
    var_37 = cli_.handle_manage_collection_errors(manager=var_35)
    assert var_37 == 0
    var_38 = list
    cli_.handle_run_automated_collection(output_fn=var_38)


@pytest.mark.xfail(strict=True)
def test_68():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager=var_4)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    cli_.build_parser()
    var_12 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_12 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_13 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors()
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_22 == 0
    var_23 = cli_.handle_import_csv_data()
    assert var_23 == 0
    var_24 = bytes
    cli_.handle_view_collection_history(input_fn=var_22, output_fn=var_24)


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_schedule(manager={})
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_schedule(manager={})
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule(
        scheduler=var_6, target_csv_path=var_6
    )
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_import_csv_data()
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors()
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_19 == 0
    var_20 = lambda *args, **kwargs: "`-9 8]7MiiH)ic"
    cli_.handle_view_collection_history(input_fn=var_7, output_fn=var_20)


@pytest.mark.xfail(strict=True)
def test_70():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = float
    cli_.handle_extract_property_prices(
        target_csv_path=b"\xa4\x80 \x13\xb66\x02\xf8\xcb\xc5",
        input_fn=var_8,
        output_fn={"bedrooms": "11"},
    )


@pytest.mark.xfail(strict=True)
def test_71():
    var_0 = cli_.handle_manage_property_data_sources
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    cli_.handle_extract_property_locations(target_csv_path=-2619, input_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_72():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_schedule(manager={})
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_schedule(
        scheduler=var_0, target_csv_path=var_0
    )
    assert var_4 == 0
    var_5 = bool
    cli_.handle_manage_collection_schedule(
        scheduler=var_1, input_fn=complex(5311.948068, 4321.637), output_fn=var_5
    )


@pytest.mark.xfail(strict=True)
def test_73():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data()
    assert var_16 == 0
    cli_.build_parser()
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_19 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_schedule(manager={})
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_schedule(
        scheduler=var_18, target_csv_path=var_18
    )
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_26 == 0
    var_27 = cli_.handle_import_csv_data()
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_schedule(scheduler=var_28)
    assert var_31 == 0
    var_32 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_33 == 0
    var_34 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_35 == 0
    cli_.handle_import_csv_data(target_csv_path=[], input_fn=var_0, output_fn=False)


@pytest.mark.xfail(strict=True)
def test_74():
    var_0 = cli_.handle_manage_collection_schedule(manager={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications()
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_schedule(manager={})
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_schedule(
        scheduler=var_14, target_csv_path=var_14
    )
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_schedule(scheduler=var_23)
    assert var_26 == 0
    var_27 = cli_.handle_import_csv_data()
    assert var_27 == 0
    var_28 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_30 == 0
    var_31 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_31 == 0
    var_32 = cli_.handle_import_csv_data()
    assert var_32 == 0
    var_33 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_33 == 0
    var_34 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_34 == 0
    var_35 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_35 == 0
    var_36 = cli_.handle_manage_collection_schedule(scheduler=var_33)
    assert var_36 == 0
    var_37 = cli_.handle_extract_property_specifications
    cli_.handle_run_automated_collection(output_fn=var_37)


@pytest.mark.xfail(strict=True)
def test_75():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager=var_6)
    assert var_8 == 0
    var_9 = cli_.handle_view_collection_history
    cli_.handle_extract_property_specifications(
        source_csv_path=None, input_fn=var_9, output_fn=var_9
    )


@pytest.mark.xfail(strict=True)
def test_76():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager=var_4)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(manager={})
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_schedule(manager={})
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_schedule(
        scheduler=var_8, target_csv_path=var_8
    )
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data()
    assert var_16 == 0
    cli_.build_parser()
    var_18 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_18 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_19 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_20 == 0
    var_21 = cli_.handle_import_csv_data()
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_24 == 0
    var_25 = cli_.handle_manage_collection_schedule(scheduler=var_22)
    assert var_25 == 0
    var_26 = cli_.handle_import_csv_data()
    assert var_26 == 0
    var_27 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_28 == 0
    var_29 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_29 == 0
    var_30 = cli_.handle_import_csv_data()
    assert var_30 == 0
    var_31 = cli_.handle_manage_property_data_sources
    cli_.handle_manage_collection_schedule(
        manager=None, scheduler='2SUF4U{+G~FRp"^', input_fn=var_31
    )


@pytest.mark.xfail(strict=True)
def test_77():
    var_0 = bool
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    cli_.handle_run_automated_collection(
        input_fn=var_0, output_fn=[70, "#&!`1i0[s"], history_manager=var_0
    )


@pytest.mark.xfail(strict=True)
def test_78():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    cli_.build_parser()
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_errors()
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_import_csv_data()
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_specifications()
    assert var_20 == 0
    var_21 = cli_.handle_manage_collection_errors()
    assert var_21 == 0
    var_22 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_22 == 0
    var_23 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_23 == 0
    var_24 = cli_.handle_import_csv_data(target_csv_path={}, output_fn=b"\x1f\x8b")
    assert var_24 == 0
    cli_.handle_manage_property_data_sources(
        manager=complex(-52.9, -1180.2787), output_fn=var_24, scheduler=var_1
    )


@pytest.mark.xfail(strict=True)
def test_79():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_import_csv_data()
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_schedule(scheduler=var_8)
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    cli_.handle_extract_property_specifications(
        source_csv_path=var_0, target_csv_path=var_11
    )


@pytest.mark.xfail(strict=True)
def test_80():
    var_0 = int
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    cli_.handle_manage_property_data_sources(input_fn=var_0, output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_81():
    var_0 = cli_.handle_manage_collection_schedule(manager={}, target_csv_path=3)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule(scheduler=var_7)
    assert var_10 == 0
    cli_.handle_import_csv_data(target_csv_path=var_3, input_fn=var_5)


@pytest.mark.xfail(strict=True)
def test_82():
    var_0 = cli_.handle_manage_collection_errors()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_schedule(scheduler=var_5)
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data(target_csv_path={}, output_fn=b"\x1f\x8b")
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule(target_csv_path='3D-S\r?"k?IU')
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_schedule(manager={648.02, "I~hU>-Y#d$\x0cU"})
    assert var_11 == 0
    cli_.handle_manage_property_data_sources(
        target_csv_path=True, history_manager=complex(-3962.175363, 614.265)
    )


@pytest.mark.xfail(strict=True)
def test_83():
    var_0 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_1 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_schedule(scheduler=var_4)
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_schedule(scheduler=var_13)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    cli_.build_parser()
    var_22 = cli_.handle_manage_collection_errors()
    assert var_22 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    cli_.build_parser()
    var_24 = cli_.handle_manage_collection_errors(manager={"public_records": -2004.17})
    assert var_24 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "scheduled_collection", "automated_collection", "csv_import"}
    )
    var_25 = cli_.handle_extract_property_prices(source_csv_path=True)
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_prices
    cli_.handle_manage_collection_schedule(
        scheduler=b"\x03Q\xcb\xe6\xe6\xe2\x16\x98o",
        target_csv_path=var_17,
        input_fn=var_26,
    )
