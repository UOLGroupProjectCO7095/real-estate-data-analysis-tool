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
        x = 1797629071071541800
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
    _pynguin_random.seed(1797629071071541800)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797629071071541800)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )


def test_1():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0


def test_2():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = str
    var_4 = cli_.handle_extract_property_specifications(
        target_csv_path=var_3, output_fn=var_3
    )
    assert var_4 == 0


def test_3():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_2 == 0


def test_4():
    cli_.build_parser()


def test_5():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    cli_.build_parser()


def test_6():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_0)
    assert var_2 == 0


def test_7():
    var_0 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, history_manager=var_0
    )
    assert var_1 == 0


def test_8():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications()
    assert var_7 == 0
    var_8 = str
    var_9 = cli_.handle_extract_property_specifications(
        target_csv_path=var_8, output_fn=var_8
    )
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path=var_10)
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    cli_.build_parser()
    var_16 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_17 = cli_.handle_manage_property_data_sources(
        output_fn=var_16, history_manager=var_16
    )
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_manage_collection_errors(error_manager=None)
    assert var_19 == 0


def test_9():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )


def test_10():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path=var_6)
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=var_7)
    assert var_9 == 0


def test_11():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(target_csv_path=var_2)
    assert var_3 == 0
    cli_.build_parser()
    cli_.build_parser()


def test_12():
    var_0 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, history_manager=var_0
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path=var_6)
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(target_csv_path=var_8)
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(input_fn=var_0)
    assert var_12 == 1


def test_13():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_0)
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "^30E#t9"
    var_4 = cli_.handle_manage_property_data_sources(
        output_fn=var_3, history_manager=var_3
    )
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path=var_6)
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = str
    var_14 = cli_.handle_extract_property_specifications(
        target_csv_path=var_13, output_fn=var_13
    )
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications()
    assert var_16 == 0
    cli_.build_parser()
    var_18 = cli_.handle_extract_property_locations()
    assert var_18 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_specifications()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(target_csv_path=var_20)
    assert var_21 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_24 = cli_.handle_manage_property_data_sources()
    assert var_24 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.build_parser()


def test_14():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = str
    var_8 = cli_.handle_extract_property_specifications(
        target_csv_path=var_7, output_fn=var_7
    )
    assert var_8 == 0
    cli_.build_parser()
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_11 = cli_.handle_extract_property_specifications()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path=var_11)
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(target_csv_path=var_13)
    assert var_15 == 0
    cli_.build_parser()


def test_15():
    var_0 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )


def test_16():
    var_0 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )


def test_17():
    var_0 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, history_manager=var_0
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(target_csv_path=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path=var_5)
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(source_csv_path=var_0, output_fn=var_0)
    assert var_12 == 0


def test_18():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_0)
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_5 = cli_.handle_extract_property_specifications()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path=var_8)
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = str
    var_14 = cli_.handle_extract_property_specifications(
        target_csv_path=var_13, output_fn=var_13
    )
    assert var_14 == 0
    var_15 = lambda *args, **kwargs: "^30E#t9"
    var_16 = cli_.handle_manage_property_data_sources(
        output_fn=var_15, history_manager=var_15
    )
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    cli_.build_parser()
    var_21 = cli_.handle_extract_property_specifications(
        source_csv_path=None, target_csv_path=None
    )
    assert var_21 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )


def test_19():
    var_0 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, history_manager=var_0
    )
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path=var_6)
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path="mLf `dW")
    assert var_9 == 0


def test_20():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_1 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path=var_4)
    assert var_5 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_locations()
    assert var_8 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path=var_9)
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(source_csv_path="\tRSLQ0y_D_H")
    assert var_13 == 0


def test_21():
    var_0 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )


def test_22():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = str
    var_6 = cli_.handle_extract_property_specifications(
        target_csv_path=var_5, output_fn=var_5
    )
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path=var_10)
    assert var_11 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_14 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_15 = cli_.handle_manage_property_data_sources(
        output_fn=var_14, history_manager=var_14
    )
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(target_csv_path=var_18)
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_specifications()
    assert var_22 == 0
    cli_.build_parser()
    var_24 = cli_.handle_extract_property_prices()
    assert var_24 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )


def test_23():
    var_0 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(target_csv_path=var_3)
    assert var_4 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    var_11 = str
    var_12 = cli_.handle_extract_property_specifications(
        target_csv_path=var_11, output_fn=var_11
    )
    assert var_12 == 0
    cli_.build_parser()
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_15 = cli_.handle_extract_property_specifications()
    assert var_15 == 0
    cli_.build_parser()


def test_24():
    var_0 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, history_manager=var_0
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    cli_.build_parser()
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(target_csv_path=var_7)
    assert var_8 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_11 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_11 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_12 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_specifications()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(target_csv_path=var_17)
    assert var_19 == 0
    var_20 = cli_.handle_view_collection_history(output_fn=var_0)
    assert var_20 == 0


def test_25():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = str
    var_4 = cli_.handle_extract_property_specifications(
        target_csv_path=var_3, output_fn=var_3
    )
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path=var_8)
    assert var_9 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_12 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_13 = cli_.handle_manage_property_data_sources(
        output_fn=var_12, history_manager=var_12
    )
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_specifications()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(target_csv_path=var_15)
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources(
        error_manager=var_3, history_manager=var_12
    )
    assert var_17 == 0


def test_26():
    var_0 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, history_manager=var_0
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    cli_.build_parser()
    var_5 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_5 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_6 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path=var_8)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications()
    assert var_13 == 0
    var_14 = str
    var_15 = cli_.handle_extract_property_specifications(
        target_csv_path=var_14, output_fn=var_14
    )
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(target_csv_path=var_5)
    assert var_17 == 0


def test_27():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = lambda *args, **kwargs: "^30E#t9"
    var_3 = cli_.handle_manage_property_data_sources(
        output_fn=var_2, history_manager=var_2
    )
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_schedule(scheduler={})
    assert var_4 == 0


def test_28():
    var_0 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(target_csv_path=var_3)
    assert var_4 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path=var_7)
    assert var_9 == 0
    var_10 = lambda *args, **kwargs: "^30E#t9"
    var_11 = cli_.handle_manage_property_data_sources(
        output_fn=var_10, history_manager=var_10
    )
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications()
    assert var_13 == 0
    var_14 = lambda *args, **kwargs: "^30E#t9"
    var_15 = cli_.handle_manage_property_data_sources(
        output_fn=var_14, history_manager=var_14
    )
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_schedule(scheduler={})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_17 == 0
    cli_.build_parser()
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_specifications()
    assert var_21 == 0
    cli_.build_parser()
    var_23 = cli_.handle_manage_property_data_sources()
    assert var_23 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_24 = cli_.handle_extract_property_specifications()
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(target_csv_path=var_24)
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_prices(output_fn=var_10)
    assert var_26 == 0


def test_29():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_0)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0


def test_30():
    var_0 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, history_manager=var_0
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_schedule()
    assert var_2 == 0


def test_31():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_3 == 0
    cli_.build_parser()


def test_32():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_0)
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path=var_4)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(target_csv_path=var_12)
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications(target_csv_path="U\x0cz=")
    assert var_14 == 0


def test_33():
    var_0 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(target_csv_path=var_3)
    assert var_4 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()


def test_34():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path=var_4)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_6 == 0
    cli_.build_parser()
    cli_.build_parser()


def test_35():
    var_0 = tuple
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, scheduler=var_0, error_manager=var_0, history_manager=var_0
    )
    assert var_1 == 0


def test_36():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path=var_3)
    assert var_5 == 0
    var_6 = int
    var_7 = cli_.handle_manage_collection_schedule(target_csv_path=var_6)
    assert var_7 == 0


def test_37():
    var_0 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(target_csv_path=var_3)
    assert var_4 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_locations()
    assert var_8 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path=var_10)
    assert var_11 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_15 = cli_.handle_extract_property_specifications()
    assert var_15 == 0
    cli_.build_parser()
    var_17 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_17 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(target_csv_path=var_19)
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_specifications()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(target_csv_path=var_22)
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_24 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_27 = cli_.handle_manage_property_data_sources()
    assert var_27 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_28 = cli_.handle_manage_property_data_sources()
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_specifications()
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_prices(target_csv_path=var_29)
    assert var_30 == 0
    var_31 = cli_.handle_manage_property_data_sources()
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_specifications()
    assert var_32 == 0
    var_33 = lambda *args, **kwargs: "^30E#t9"
    var_34 = cli_.handle_manage_property_data_sources(
        output_fn=var_33, history_manager=var_33
    )
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_schedule(scheduler={})
    assert var_35 == 0
    var_36 = cli_.handle_import_csv_data()
    assert var_36 == 0


def test_38():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_3 == 0
    cli_.build_parser()
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = lambda *args, **kwargs: "^30E#t9"
    var_8 = cli_.handle_manage_property_data_sources(
        output_fn=var_7, history_manager=var_7
    )
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_schedule(scheduler={})
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule(output_fn=var_7)
    assert var_10 == 0


def test_39():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path=var_3)
    assert var_5 == 0
    var_6 = int
    var_7 = cli_.handle_manage_collection_schedule(target_csv_path=var_6)
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_extract_property_locations()
    assert var_9 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(target_csv_path=var_14)
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(target_csv_path=var_17)
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_19 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_23 = cli_.handle_extract_property_specifications()
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(target_csv_path=var_23)
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices()
    assert var_25 == 0


def test_40():
    var_0 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_view_collection_history()
    assert var_2 == 0


def test_41():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = lambda *args, **kwargs: "^30E#t9"
    var_3 = cli_.handle_manage_property_data_sources(
        output_fn=var_2, history_manager=var_2
    )
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_schedule(scheduler={})
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path=var_6)
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_8 == 0
    cli_.build_parser()
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(target_csv_path=var_12)
    assert var_13 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_locations()
    assert var_16 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_17 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_specifications()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(target_csv_path=var_19)
    assert var_21 == 0
    var_22 = lambda *args, **kwargs: "^30E#t9"
    var_23 = cli_.handle_manage_property_data_sources(
        output_fn=var_22, history_manager=var_22
    )
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_locations()
    assert var_25 == 0
    var_26 = cli_.handle_manage_property_data_sources()
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_specifications()
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_prices(target_csv_path=var_27)
    assert var_28 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_32 = cli_.handle_extract_property_locations(
        target_csv_path=var_17, output_fn=var_22
    )
    assert var_32 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )


def test_42():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_0)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path=var_5)
    assert var_6 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_9 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_9 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = lambda *args, **kwargs: "^30E#t9"
    var_12 = cli_.handle_manage_property_data_sources(
        output_fn=var_11, history_manager=var_11
    )
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_16 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(target_csv_path=var_19)
    assert var_20 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_24 = cli_.handle_manage_property_data_sources()
    assert var_24 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_25 = cli_.handle_extract_property_specifications()
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_prices(target_csv_path=var_25)
    assert var_26 == 0
    var_27 = cli_.handle_manage_property_data_sources()
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_specifications()
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_prices(target_csv_path=var_28)
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_30 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()


def test_43():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path=var_4)
    assert var_5 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(target_csv_path=var_9)
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(target_csv_path=var_12)
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_14 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_18 = cli_.handle_extract_property_specifications()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(target_csv_path=var_17)
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_23 == 0
    cli_.build_parser()
    var_25 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_25 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_26 = cli_.handle_extract_property_locations()
    assert var_26 == 0
    var_27 = cli_.handle_view_collection_history()
    assert var_27 == 0
    var_28 = lambda *args, **kwargs: "^30E#t9"
    var_29 = cli_.handle_manage_property_data_sources(
        output_fn=var_28, history_manager=var_28
    )
    assert var_29 == 0
    var_30 = cli_.handle_manage_collection_schedule()
    assert var_30 == 0
    var_31 = cli_.handle_view_collection_history(output_fn=var_28)
    assert var_31 == 0


@pytest.mark.xfail(strict=True)
def test_44():
    cli_.handle_extract_property_specifications(source_csv_path=[True, 5, -1962.4])


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = str
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.handle_import_csv_data(target_csv_path={}, input_fn=-1376.31, output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = lambda *args, **kwargs: []
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.handle_run_automated_collection(
        manager={True, -97},
        target_csv_path=var_0,
        history_manager=[0, 1559.39, "Total Records      : 0data-listing-url"],
    )


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.handle_extract_property_locations(source_csv_path=var_0)


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = str
    cli_.handle_run_automated_collection(output_fn=var_1)


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = str
    var_10 = cli_.handle_extract_property_specifications(
        target_csv_path=var_9, output_fn=var_9
    )
    assert var_10 == 0
    cli_.handle_manage_property_data_sources(
        output_fn=var_9, target_csv_path={}, error_manager=193
    )


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = dict
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.handle_manage_property_data_sources(input_fn=var_0, output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_51():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    cli_.handle_run_automated_collection(
        output_fn=b"\xcc\xb5\xd5\xdd\x9aQ\xf9\xd9|j\xfd< \xe7\xef\xfe1"
    )


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path=var_4)
    assert var_5 == 0
    cli_.handle_run_automated_collection(history_manager=None)


@pytest.mark.xfail(strict=True)
def test_53():
    cli_.build_parser()
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(target_csv_path=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = lambda *args, **kwargs: []
    cli_.handle_manage_property_data_sources(
        output_fn={}, target_csv_path=var_1, history_manager=var_5
    )


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = str
    var_4 = cli_.handle_extract_property_specifications(
        target_csv_path=var_3, output_fn=var_3
    )
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(target_csv_path=var_7)
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    cli_.build_parser()
    cli_.handle_import_csv_data(target_csv_path="D5.!V\n>e%Rv", input_fn=var_8)


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.handle_run_automated_collection(target_csv_path=complex(-660.0, -2489.58148))


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = str
    var_4 = cli_.handle_extract_property_specifications(
        target_csv_path=var_3, output_fn=var_3
    )
    assert var_4 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_57():
    cli_.build_parser()
    var_1 = bytes
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.handle_manage_collection_errors(output_fn=var_1)


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = str
    var_6 = cli_.handle_extract_property_specifications(
        target_csv_path=var_5, output_fn=var_5
    )
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(target_csv_path=var_9)
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    cli_.handle_extract_property_specifications(source_csv_path=var_0)


@pytest.mark.xfail(strict=True)
def test_59():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    cli_.build_parser()
    var_3 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_4 = cli_.handle_manage_property_data_sources(
        output_fn=var_3, history_manager=var_3
    )
    assert var_4 == 0
    cli_.handle_run_automated_collection(history_manager=var_3)


@pytest.mark.xfail(strict=True)
def test_60():
    var_0 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.build_parser()
    var_2 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_2 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path=var_6)
    assert var_7 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.handle_manage_property_data_sources(
        input_fn=var_1,
        output_fn={"remove": -802, "realestate": 10.0, "Total Extracted      : ": 1112},
        history_manager=var_2,
    )


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, history_manager=var_0
    )
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path=var_4)
    assert var_5 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = str
    var_14 = cli_.handle_extract_property_specifications(
        target_csv_path=var_13, output_fn=var_13
    )
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(target_csv_path=var_15)
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_18 == 0
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_specifications()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(target_csv_path=var_21)
    assert var_22 == 0
    cli_.handle_manage_collection_errors(output_fn={-520.94, True, 3311})


@pytest.mark.xfail(strict=True)
def test_62():
    var_0 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, history_manager=var_0
    )
    assert var_1 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_63():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path=var_5)
    assert var_6 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_9 = cli_.handle_import_csv_data
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.handle_extract_property_locations(
        source_csv_path=var_4, input_fn=var_9, output_fn=var_4
    )


@pytest.mark.xfail(strict=True)
def test_64():
    var_0 = bytes
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.handle_manage_collection_errors(output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_65():
    cli_.build_parser()
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = str
    var_5 = cli_.handle_extract_property_specifications(
        target_csv_path=var_4, output_fn=var_4
    )
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(target_csv_path=var_7)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path=var_11)
    assert var_12 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_15 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    cli_.build_parser()
    cli_.handle_run_automated_collection(manager=var_4)


@pytest.mark.xfail(strict=True)
def test_66():
    var_0 = lambda *args, **kwargs: "^30E#t9"
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources(
        output_fn=var_0, history_manager=var_0
    )
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    cli_.handle_extract_property_prices(input_fn=2164.99)


@pytest.mark.xfail(strict=True)
def test_67():
    var_0 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_3 == 0
    cli_.build_parser()
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications()
    assert var_7 == 0
    var_8 = str
    var_9 = cli_.handle_extract_property_specifications(
        target_csv_path=var_8, output_fn=var_8
    )
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(target_csv_path=var_13)
    assert var_14 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_18 = cli_.handle_extract_property_specifications()
    assert var_18 == 0
    cli_.build_parser()
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_68():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = lambda *args, **kwargs: "^30E#t9"
    var_3 = cli_.handle_manage_property_data_sources(
        output_fn=var_2, history_manager=var_2
    )
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_schedule(scheduler={})
    assert var_4 == 0
    cli_.handle_manage_property_data_sources(
        manager=var_3,
        input_fn=(1.0, 2, -3623.32),
        output_fn=None,
        target_csv_path=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = str
    var_4 = cli_.handle_extract_property_specifications(
        target_csv_path=var_3, output_fn=var_3
    )
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications()
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_9 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(target_csv_path=var_12)
    assert var_13 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_17 = cli_.handle_extract_property_specifications()
    assert var_17 == 0
    var_18 = lambda *args, **kwargs: "^30E#t9"
    var_19 = cli_.handle_manage_property_data_sources(
        output_fn=var_18, history_manager=var_18
    )
    assert var_19 == 0
    var_20 = cli_.handle_manage_collection_schedule(scheduler={})
    assert var_20 == 0
    var_21 = lambda *args, **kwargs: "^30E#t9"
    var_22 = cli_.handle_manage_property_data_sources(
        output_fn=var_21, history_manager=var_21
    )
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_23 == 0
    cli_.build_parser()
    var_25 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_25 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.handle_run_automated_collection(target_csv_path=var_19)


@pytest.mark.xfail(strict=True)
def test_70():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path=var_3)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path=var_8)
    assert var_9 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    var_15 = str
    var_16 = cli_.handle_extract_property_specifications(
        target_csv_path=var_15, output_fn=var_15
    )
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_18 == 0
    var_19 = lambda *args, **kwargs: "^30E#t9"
    var_20 = cli_.handle_manage_property_data_sources(
        output_fn=var_19, history_manager=var_19
    )
    assert var_20 == 0
    cli_.handle_extract_property_specifications(source_csv_path=var_6)


@pytest.mark.xfail(strict=True)
def test_71():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(target_csv_path=var_2)
    assert var_3 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(target_csv_path=var_9)
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(target_csv_path=var_11)
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(
        target_csv_path=complex(1194.87, -2385.44366)
    )
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    var_20 = str
    var_21 = cli_.handle_extract_property_specifications(
        target_csv_path=var_20, output_fn=var_20
    )
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_22 == 0
    var_23 = cli_.handle_manage_property_data_sources()
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_specifications()
    assert var_24 == 0
    cli_.handle_manage_collection_errors(
        error_manager={
            "Invalid collection time '": "Select an option (1-14):",
            "\n    Identify available property specification sources (bedrooms, bathrooms, property_type)\n    from dedicated fields, nested specification dictionaries, or descriptive text fields.\n    ": ":)\n\\\\-,vC#\n$",
            "occurred_at": -435,
        },
        input_fn=var_10,
    )


@pytest.mark.xfail(strict=True)
def test_72():
    cli_.handle_view_collection_history(output_fn=complex(-2482.3012, -1453.7091802))


@pytest.mark.xfail(strict=True)
def test_73():
    cli_.handle_view_collection_history(input_fn=b"\xf7`\xe8W\x96W0\x04b7\x84\xf7\x86{")


@pytest.mark.xfail(strict=True)
def test_74():
    var_0 = lambda *args, **kwargs: 1344
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    cli_.handle_manage_collection_schedule(input_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_75():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path=var_3)
    assert var_5 == 0
    var_6 = int
    var_7 = cli_.handle_manage_collection_schedule(target_csv_path=var_6)
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path=var_11)
    assert var_12 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_locations()
    assert var_16 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(target_csv_path=var_18)
    assert var_19 == 0
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_specifications()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(target_csv_path=var_21)
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_23 == 0
    var_24 = cli_.build_parser()
    cli_.build_parser()
    var_26 = cli_.handle_manage_property_data_sources()
    assert var_26 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_27 = cli_.handle_extract_property_specifications()
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_prices(target_csv_path=var_27)
    assert var_28 == 0
    cli_.handle_extract_property_locations(
        source_csv_path=var_24, target_csv_path=var_0, output_fn=var_6
    )


@pytest.mark.xfail(strict=True)
def test_76():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "^30E#t9"
    var_4 = cli_.handle_manage_property_data_sources(
        output_fn=var_3, history_manager=var_3
    )
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    cli_.build_parser()
    cli_.handle_import_csv_data(target_csv_path=var_3, input_fn={False, 0.0, True})


@pytest.mark.xfail(strict=True)
def test_77():
    cli_.build_parser()
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(target_csv_path=var_1)
    assert var_3 == 0
    var_4 = tuple
    var_5 = cli_.handle_manage_property_data_sources(
        output_fn=var_4, scheduler=var_4, error_manager=var_4, history_manager=var_4
    )
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = lambda *args, **kwargs: "^30E#t9"
    var_8 = cli_.handle_manage_property_data_sources(
        output_fn=var_7, history_manager=var_7
    )
    assert var_8 == 0
    cli_.handle_view_collection_history(input_fn=var_8, output_fn=var_6)


@pytest.mark.xfail(strict=True)
def test_78():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = str
    var_6 = cli_.handle_extract_property_specifications(
        target_csv_path=var_5, output_fn=var_5
    )
    assert var_6 == 0
    var_7 = tuple
    var_8 = cli_.handle_manage_property_data_sources(
        output_fn=var_7, scheduler=var_7, error_manager=var_7, history_manager=var_7
    )
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path=var_10)
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(target_csv_path=var_17)
    assert var_19 == 0
    var_20 = int
    var_21 = cli_.handle_manage_collection_schedule(target_csv_path=var_20)
    assert var_21 == 0
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_specifications()
    assert var_23 == 0
    var_24 = lambda *args, **kwargs: "^30E#t9"
    var_25 = cli_.handle_manage_property_data_sources(
        output_fn=var_24, history_manager=var_24
    )
    assert var_25 == 0
    var_26 = cli_.handle_manage_collection_schedule(scheduler={})
    assert var_26 == 0
    var_27 = cli_.handle_manage_property_data_sources()
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_specifications()
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_prices(target_csv_path=var_27)
    assert var_29 == 0
    cli_.handle_manage_collection_schedule(manager=var_28, input_fn=var_5, output_fn=())


@pytest.mark.xfail(strict=True)
def test_79():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path=var_5)
    assert var_6 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_10 = tuple
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_11 = cli_.handle_manage_property_data_sources(
        output_fn=var_10, scheduler=var_10, error_manager=var_10, history_manager=var_10
    )
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    var_15 = lambda *args, **kwargs: "^30E#t9"
    var_16 = cli_.handle_manage_property_data_sources(
        output_fn=var_15, history_manager=var_15
    )
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_schedule(scheduler={})
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(target_csv_path=var_18)
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_21 == 0
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_specifications()
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(target_csv_path=var_23)
    assert var_24 == 0
    var_25 = cli_.handle_manage_property_data_sources()
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_specifications()
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_prices(target_csv_path=var_26)
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_specifications(target_csv_path={})
    assert var_28 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_31 = cli_.handle_manage_property_data_sources()
    assert var_31 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_32 = cli_.handle_extract_property_specifications()
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_prices(target_csv_path=var_31)
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_locations(source_csv_path=None)
    assert var_34 == 0
    var_35 = cli_.handle_extract_property_prices()
    assert var_35 == 0
    var_36 = lambda *args, **kwargs: "^30E#t9"
    var_37 = cli_.handle_manage_property_data_sources(
        output_fn=var_36, history_manager=var_36
    )
    assert var_37 == 0
    var_38 = cli_.handle_manage_collection_schedule()
    assert var_38 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_80():
    cli_.handle_manage_property_data_sources(
        target_csv_path=b"$n",
        error_manager=".O]K:<T1*z4ok%",
        history_manager=complex(-2738.9328547, 2973.9054),
    )


@pytest.mark.xfail(strict=True)
def test_81():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "csv_import", "scheduled_collection", "error_retry"}
    )
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_0)
    assert var_2 == 0
    var_3 = float
    cli_.handle_manage_property_data_sources(target_csv_path=var_2, error_manager=var_3)
