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
        x = 1797622238882515800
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
    _pynguin_random.seed(1797622238882515800)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797622238882515800)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0


def test_1():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0


def test_2():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_1 == 0


def test_3():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_4 == 0
    var_5 = lambda *args, **kwargs: " :$\x0c/n"
    var_6 = cli_.handle_extract_property_locations(input_fn=var_5)
    assert var_6 == 1


def test_4():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0


def test_5():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_6 == 0
    var_7 = lambda *args, **kwargs: " :$\x0c/n"
    var_8 = cli_.handle_extract_property_locations(input_fn=var_7)
    assert var_8 == 1
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices()
    assert var_12 == 0


def test_6():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_4 == 0
    var_5 = lambda *args, **kwargs: " :$\x0c/n"
    var_6 = cli_.handle_extract_property_locations(input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_schedule()
    assert var_18 == 0


def test_7():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_5 == 0
    var_6 = lambda *args, **kwargs: " :$\x0c/n"
    var_7 = cli_.handle_extract_property_locations(input_fn=var_6)
    assert var_7 == 1
    cli_.build_parser()


def test_8():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_5 == 0
    var_6 = lambda *args, **kwargs: " :$\x0c/n"
    var_7 = cli_.handle_extract_property_locations(input_fn=var_6)
    assert var_7 == 1
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources(
        manager=complex(-291.89198, 573.03)
    )
    assert var_16 == 0


def test_9():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0


def test_10():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_1 == 0
    var_2 = complex
    var_3 = cli_.handle_import_csv_data(target_csv_path=var_0, output_fn=var_2)
    assert var_3 == 0


def test_11():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_14 == 0
    var_15 = lambda *args, **kwargs: " :$\x0c/n"
    var_16 = cli_.handle_extract_property_locations(input_fn=var_15)
    assert var_16 == 1
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications()
    assert var_18 == 0
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_specifications()
    assert var_21 == 0
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    var_23 = cli_.handle_manage_property_data_sources()
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_24 == 0
    var_25 = lambda *args, **kwargs: " :$\x0c/n"
    var_26 = cli_.handle_extract_property_locations(input_fn=var_25)
    assert var_26 == 1
    var_27 = cli_.build_parser()
    var_28 = cli_.handle_manage_property_data_sources()
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_locations(
        target_csv_path=-1, output_fn=var_27
    )
    assert var_29 == 0


def test_12():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_4 == 0
    var_5 = lambda *args, **kwargs: " :$\x0c/n"
    var_6 = cli_.handle_extract_property_locations(input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = lambda *args, **kwargs: " :$\x0c/n"
    var_14 = cli_.handle_extract_property_locations(input_fn=var_13)
    assert var_14 == 1
    cli_.build_parser()
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications(
        output_fn=[1130.24, " \x0c", "d[xo,fPa7wil,_\x0b"]
    )
    assert var_19 == 0


def test_13():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_1 == 0
    var_2 = complex
    var_3 = cli_.handle_import_csv_data(target_csv_path=var_0, output_fn=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_11 == 0
    var_12 = lambda *args, **kwargs: " :$\x0c/n"
    var_13 = cli_.handle_extract_property_locations(input_fn=var_12)
    assert var_13 == 1
    cli_.build_parser()
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_specifications()
    assert var_23 == 0
    var_24 = cli_.handle_manage_property_data_sources()
    assert var_24 == 0
    var_25 = cli_.handle_manage_property_data_sources()
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_26 == 0
    var_27 = lambda *args, **kwargs: " :$\x0c/n"
    var_28 = cli_.handle_extract_property_locations(input_fn=var_27)
    assert var_28 == 1
    var_29 = cli_.handle_manage_property_data_sources()
    assert var_29 == 0
    var_30 = cli_.handle_manage_property_data_sources()
    assert var_30 == 0
    var_31 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_31 == 0
    var_32 = cli_.handle_manage_property_data_sources()
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_specifications()
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_locations()
    assert var_34 == 0
    var_35 = cli_.handle_manage_collection_schedule(
        manager=None, scheduler=-739.33, target_csv_path={60, 1, 50.0}
    )
    assert var_35 == 0


def test_14():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = lambda *args, **kwargs: " :$\x0c/n"
    var_14 = cli_.handle_extract_property_locations(input_fn=var_13)
    assert var_14 == 1
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_20 == 0
    var_21 = lambda *args, **kwargs: " :$\x0c/n"
    var_22 = cli_.handle_extract_property_locations(input_fn=var_21)
    assert var_22 == 1
    cli_.build_parser()
    var_24 = cli_.handle_manage_property_data_sources()
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_25 == 0
    var_26 = complex
    var_27 = cli_.handle_import_csv_data(target_csv_path=var_24, output_fn=var_26)
    assert var_27 == 0
    var_28 = cli_.handle_manage_property_data_sources()
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_29 == 0
    var_30 = cli_.handle_manage_property_data_sources()
    assert var_30 == 0
    var_31 = cli_.handle_manage_property_data_sources()
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_specifications()
    assert var_32 == 0
    var_33 = cli_.handle_manage_property_data_sources()
    assert var_33 == 0
    var_34 = cli_.handle_manage_property_data_sources()
    assert var_34 == 0
    var_35 = cli_.handle_import_csv_data()
    assert var_35 == 0


def test_15():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_5 == 0
    var_6 = lambda *args, **kwargs: " :$\x0c/n"
    var_7 = cli_.handle_extract_property_locations(input_fn=var_6)
    assert var_7 == 1
    cli_.build_parser()
    var_9 = cli_.handle_extract_property_locations(target_csv_path=var_1)
    assert var_9 == 0


def test_16():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = lambda *args, **kwargs: " :$\x0c/n"
    var_14 = cli_.handle_extract_property_locations(input_fn=var_13)
    assert var_14 == 1
    var_15 = cli_.handle_import_csv_data(input_fn=var_13)
    assert var_15 == 1


def test_17():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_2 == 0
    var_3 = complex
    var_4 = cli_.handle_import_csv_data(target_csv_path=var_1, output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_17 == 0
    var_18 = lambda *args, **kwargs: " :$\x0c/n"
    var_19 = cli_.handle_extract_property_locations(input_fn=var_18)
    assert var_19 == 1
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_specifications()
    assert var_22 == 0
    var_23 = cli_.handle_manage_property_data_sources()
    assert var_23 == 0
    var_24 = cli_.handle_manage_property_data_sources()
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_25 == 0
    var_26 = lambda *args, **kwargs: " :$\x0c/n"
    var_27 = cli_.handle_extract_property_locations(input_fn=var_26)
    assert var_27 == 1
    cli_.build_parser()
    cli_.build_parser()


def test_18():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_19 == 0
    var_20 = lambda *args, **kwargs: " :$\x0c/n"
    var_21 = cli_.handle_extract_property_locations(input_fn=var_20)
    assert var_21 == 1
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    var_23 = cli_.handle_manage_property_data_sources()
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_specifications()
    assert var_24 == 0
    var_25 = cli_.handle_manage_property_data_sources()
    assert var_25 == 0
    var_26 = cli_.handle_manage_property_data_sources()
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_27 == 0
    var_28 = lambda *args, **kwargs: " :$\x0c/n"
    var_29 = cli_.handle_extract_property_locations(input_fn=var_28)
    assert var_29 == 1
    cli_.build_parser()
    cli_.build_parser()


def test_19():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_5 == 0
    var_6 = lambda *args, **kwargs: " :$\x0c/n"
    var_7 = cli_.handle_extract_property_locations(input_fn=var_6)
    assert var_7 == 1
    cli_.build_parser()
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_specifications()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_locations()
    assert var_23 == 0
    var_24 = cli_.handle_import_csv_data()
    assert var_24 == 0


def test_20():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(scheduler=var_0)
    assert var_4 == 0


def test_21():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_4 == 0
    var_5 = lambda *args, **kwargs: " :$\x0c/n"
    var_6 = cli_.handle_extract_property_locations(input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = lambda *args, **kwargs: " :$\x0c/n"
    var_14 = cli_.handle_extract_property_locations(input_fn=var_13)
    assert var_14 == 1
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_prices(
        target_csv_path=var_5, output_fn=-294.14
    )
    assert var_16 == 0


def test_22():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(scheduler=var_0)
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = complex
    var_10 = cli_.handle_import_csv_data(target_csv_path=var_6, output_fn=var_9)
    assert var_10 == 0


def test_23():
    cli_.build_parser()


def test_24():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_6 == 0
    var_7 = lambda *args, **kwargs: " :$\x0c/n"
    var_8 = cli_.handle_extract_property_locations(input_fn=var_7)
    assert var_8 == 1
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_schedule()
    assert var_13 == 0


def test_25():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_1 == 0
    var_2 = complex
    var_3 = cli_.handle_import_csv_data(target_csv_path=var_0, output_fn=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations()
    assert var_15 == 0
    cli_.build_parser()
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_22 == 0
    var_23 = lambda *args, **kwargs: " :$\x0c/n"
    var_24 = cli_.handle_extract_property_locations(input_fn=var_23)
    assert var_24 == 1
    cli_.build_parser()
    var_26 = cli_.handle_manage_property_data_sources()
    assert var_26 == 0
    var_27 = cli_.handle_manage_property_data_sources()
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_specifications()
    assert var_28 == 0
    var_29 = cli_.handle_manage_property_data_sources()
    assert var_29 == 0
    var_30 = cli_.handle_manage_property_data_sources()
    assert var_30 == 0
    var_31 = cli_.handle_manage_property_data_sources(scheduler=var_27)
    assert var_31 == 0
    var_32 = cli_.handle_manage_property_data_sources()
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_prices(target_csv_path=var_7, output_fn=var_2)
    assert var_34 == 0


def test_26():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_4 == 0
    var_5 = lambda *args, **kwargs: " :$\x0c/n"
    var_6 = cli_.handle_extract_property_locations(input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_8 == 0
    var_9 = complex
    var_10 = cli_.handle_import_csv_data(target_csv_path=var_7, output_fn=var_9)
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources(scheduler=var_11)
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    cli_.build_parser()


def test_27():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(scheduler=var_0)
    assert var_4 == 0
    var_5 = hash
    var_6 = cli_.handle_import_csv_data(target_csv_path=var_0, input_fn=var_5)
    assert var_6 == 1


def test_28():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(scheduler=var_0)
    assert var_4 == 0
    cli_.build_parser()
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_17 == 0
    var_18 = lambda *args, **kwargs: " :$\x0c/n"
    var_19 = cli_.handle_extract_property_locations(input_fn=var_18)
    assert var_19 == 1
    cli_.build_parser()


def test_29():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources(scheduler=var_7)
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=var_6)
    assert var_14 == 0


def test_30():
    cli_.build_parser()
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_9 == 0
    var_10 = lambda *args, **kwargs: " :$\x0c/n"
    var_11 = cli_.handle_extract_property_locations(input_fn=var_10)
    assert var_11 == 1
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications()
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources(scheduler=var_12)
    assert var_16 == 0
    var_17 = hash
    var_18 = cli_.handle_import_csv_data(target_csv_path=var_12, input_fn=var_17)
    assert var_18 == 1
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_specifications()
    assert var_21 == 0
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    var_23 = cli_.handle_manage_property_data_sources()
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_24 == 0
    var_25 = lambda *args, **kwargs: " :$\x0c/n"
    var_26 = cli_.handle_extract_property_locations(input_fn=var_25)
    assert var_26 == 1
    cli_.build_parser()
    var_28 = cli_.handle_manage_property_data_sources()
    assert var_28 == 0
    var_29 = cli_.handle_manage_property_data_sources()
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_30 == 0
    var_31 = cli_.handle_manage_property_data_sources()
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_specifications()
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_locations()
    assert var_33 == 0
    var_34 = cli_.handle_manage_property_data_sources()
    assert var_34 == 0
    var_35 = cli_.handle_extract_property_specifications()
    assert var_35 == 0
    var_36 = cli_.handle_manage_property_data_sources()
    assert var_36 == 0
    var_37 = cli_.handle_manage_property_data_sources()
    assert var_37 == 0
    var_38 = cli_.handle_manage_property_data_sources(scheduler=var_34)
    assert var_38 == 0
    var_39 = cli_.handle_manage_property_data_sources()
    assert var_39 == 0
    var_40 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_40 == 0
    var_41 = cli_.handle_manage_property_data_sources()
    assert var_41 == 0
    var_42 = cli_.handle_extract_property_locations(
        target_csv_path=var_32, output_fn=-1734.98
    )
    assert var_42 == 0


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = bool
    cli_.handle_run_automated_collection(
        manager=673, target_csv_path=False, input_fn=var_0, output_fn=var_0
    )


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = list
    cli_.handle_manage_property_data_sources(
        manager=None, input_fn=var_0, target_csv_path=var_0
    )


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = lambda *args, **kwargs: [2506, 24]
    cli_.handle_extract_property_specifications(
        source_csv_path={"Complete Specs       : ", 0},
        target_csv_path=var_0,
        input_fn=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    cli_.handle_extract_property_locations(source_csv_path={1.0, 384.63})


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = lambda *args, **kwargs: " :$\x0c/n"
    var_14 = cli_.handle_extract_property_locations(input_fn=var_13)
    assert var_14 == 1
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    cli_.handle_run_automated_collection(manager=5512, target_csv_path=250)


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_7 == 0
    var_8 = lambda *args, **kwargs: " :$\x0c/n"
    var_9 = cli_.handle_extract_property_locations(input_fn=var_8)
    assert var_9 == 1
    cli_.build_parser()
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications()
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_16 == 0
    var_17 = lambda *args, **kwargs: " :$\x0c/n"
    var_18 = cli_.handle_extract_property_locations(input_fn=var_17)
    assert var_18 == 1
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_specifications()
    assert var_20 == 0
    cli_.handle_run_automated_collection(output_fn=var_8)


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    cli_.handle_run_automated_collection(manager=var_1, output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_19 == 0
    var_20 = lambda *args, **kwargs: " :$\x0c/n"
    var_21 = cli_.handle_extract_property_locations(input_fn=var_20)
    assert var_21 == 1
    cli_.handle_run_automated_collection(output_fn=var_20)


@pytest.mark.xfail(strict=True)
def test_39():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations()
    assert var_9 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_40():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_5 == 0
    var_6 = lambda *args, **kwargs: " :$\x0c/n"
    var_7 = cli_.handle_extract_property_locations(input_fn=var_6)
    assert var_7 == 1
    cli_.build_parser()
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_16 == 0
    var_17 = complex
    var_18 = cli_.handle_import_csv_data(target_csv_path=var_15, output_fn=var_17)
    assert var_18 == 0
    cli_.handle_run_automated_collection(target_csv_path=1802, input_fn=var_15)


@pytest.mark.xfail(strict=True)
def test_41():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = lambda *args, **kwargs: " :$\x0c/n"
    var_14 = cli_.handle_extract_property_locations(input_fn=var_13)
    assert var_14 == 1
    cli_.build_parser()
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_20 == 0
    var_21 = lambda *args, **kwargs: " :$\x0c/n"
    var_22 = cli_.handle_extract_property_locations(input_fn=var_21)
    assert var_22 == 1
    var_23 = cli_.handle_manage_property_data_sources()
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_24 == 0
    var_25 = cli_.handle_manage_property_data_sources()
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_26 == 0
    var_27 = complex
    var_28 = cli_.handle_import_csv_data(target_csv_path=var_25, output_fn=var_27)
    assert var_28 == 0
    var_29 = cli_.handle_manage_property_data_sources()
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_specifications()
    assert var_30 == 0
    var_31 = cli_.handle_manage_property_data_sources()
    assert var_31 == 0
    var_32 = cli_.handle_manage_property_data_sources()
    assert var_32 == 0
    var_33 = cli_.handle_manage_property_data_sources()
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_specifications()
    assert var_34 == 0
    cli_.handle_manage_property_data_sources(output_fn="D7N_GZS7oP/y'\r")


@pytest.mark.xfail(strict=True)
def test_42():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_2 == 0
    var_3 = complex
    var_4 = cli_.handle_import_csv_data(target_csv_path=var_1, output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_9 == 0
    var_10 = lambda *args, **kwargs: " :$\x0c/n"
    var_11 = cli_.handle_extract_property_locations(input_fn=var_10)
    assert var_11 == 1
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_17 == 0
    var_18 = lambda *args, **kwargs: " :$\x0c/n"
    var_19 = cli_.handle_extract_property_locations(input_fn=var_18)
    assert var_19 == 1
    cli_.build_parser()
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_22 == 0
    var_23 = cli_.handle_manage_property_data_sources()
    assert var_23 == 0
    var_24 = cli_.handle_manage_property_data_sources()
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_25 == 0
    var_26 = cli_.handle_manage_property_data_sources()
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_specifications()
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_locations()
    assert var_28 == 0
    cli_.handle_manage_property_data_sources(input_fn=var_18, output_fn={})


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_specifications()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_18 == 0
    var_19 = lambda *args, **kwargs: " :$\x0c/n"
    var_20 = cli_.handle_extract_property_locations(input_fn=var_19)
    assert var_20 == 1
    cli_.build_parser()
    cli_.handle_run_automated_collection(target_csv_path=True, output_fn=var_19)


@pytest.mark.xfail(strict=True)
def test_44():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_4 == 0
    var_5 = lambda *args, **kwargs: " :$\x0c/n"
    var_6 = cli_.handle_extract_property_locations(input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_12 == 0
    var_13 = lambda *args, **kwargs: " :$\x0c/n"
    var_14 = cli_.handle_extract_property_locations(input_fn=var_13)
    assert var_14 == 1
    cli_.build_parser()
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_18 == 0
    cli_.handle_manage_collection_schedule(input_fn=complex(-309.0669, 2716.59))


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = complex
    cli_.handle_extract_property_prices(input_fn=var_0, output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_6 == 0
    var_7 = complex
    var_8 = cli_.handle_import_csv_data(target_csv_path=var_5, output_fn=var_7)
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_14 == 0
    var_15 = lambda *args, **kwargs: " :$\x0c/n"
    var_16 = cli_.handle_extract_property_locations(input_fn=var_15)
    assert var_16 == 1
    var_17 = cli_.build_parser()
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    cli_.handle_manage_collection_schedule(
        manager=["-+--Metadata:    ", True],
        scheduler=var_7,
        target_csv_path=var_17,
        input_fn=var_7,
    )


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_7 == 0
    var_8 = lambda *args, **kwargs: " :$\x0c/n"
    var_9 = cli_.handle_extract_property_locations(input_fn=var_8)
    assert var_9 == 1
    cli_.build_parser()
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_specifications()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications()
    assert var_18 == 0
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources(scheduler=var_17)
    assert var_21 == 0
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_23 == 0
    cli_.build_parser()
    var_25 = cli_.handle_manage_property_data_sources()
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_26 == 0
    var_27 = complex
    var_28 = cli_.handle_import_csv_data(target_csv_path=var_25, output_fn=var_27)
    assert var_28 == 0
    var_29 = cli_.handle_manage_property_data_sources()
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_specifications()
    assert var_30 == 0
    var_31 = cli_.handle_manage_property_data_sources()
    assert var_31 == 0
    var_32 = cli_.handle_manage_property_data_sources()
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_33 == 0
    var_34 = lambda *args, **kwargs: " :$\x0c/n"
    var_35 = cli_.handle_extract_property_locations(input_fn=var_34)
    assert var_35 == 1
    cli_.handle_manage_property_data_sources(
        manager=var_12, output_fn=var_8, target_csv_path=var_34
    )


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(scheduler=var_0)
    assert var_4 == 0
    cli_.build_parser()
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_11 == 0
    var_12 = lambda *args, **kwargs: " :$\x0c/n"
    var_13 = cli_.handle_extract_property_locations(input_fn=var_12)
    assert var_13 == 1
    cli_.build_parser()
    var_15 = cli_.handle_manage_property_data_sources()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_18 == 0
    var_19 = complex
    var_20 = cli_.handle_import_csv_data(target_csv_path=var_17, output_fn=var_19)
    assert var_20 == 0
    cli_.handle_run_automated_collection(output_fn=var_12)


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations()
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources(scheduler=var_8)
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_14 == 0
    var_15 = complex
    var_16 = cli_.handle_import_csv_data(target_csv_path=var_13, output_fn=var_15)
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_18 == 0
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_specifications()
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_23 == 0
    var_24 = lambda *args, **kwargs: " :$\x0c/n"
    var_25 = cli_.handle_extract_property_locations(input_fn=var_24)
    assert var_25 == 1
    cli_.handle_run_automated_collection(
        manager=None, input_fn=var_12, output_fn=var_15
    )


@pytest.mark.xfail(strict=True)
def test_50():
    cli_.build_parser()
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_10 == 0
    var_11 = lambda *args, **kwargs: " :$\x0c/n"
    var_12 = cli_.handle_extract_property_locations(input_fn=var_11)
    assert var_12 == 1
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_specifications()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_18 == 0
    var_19 = lambda *args, **kwargs: " :$\x0c/n"
    var_20 = cli_.handle_extract_property_locations(input_fn=var_19)
    assert var_20 == 1
    cli_.build_parser()
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    var_23 = cli_.handle_manage_property_data_sources()
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_24 == 0
    var_25 = cli_.handle_manage_property_data_sources()
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_specifications()
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_locations()
    assert var_27 == 0
    cli_.handle_manage_collection_schedule(
        manager=var_7, input_fn="Malformed CSV syntax in '.sunday"
    )


@pytest.mark.xfail(strict=True)
def test_51():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_1 == 0
    cli_.handle_extract_property_locations(source_csv_path=(-1457.7, -1833.44, True))


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_manage_property_data_sources()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_specifications()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources(scheduler=var_6)
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources(scheduler=var_11)
    assert var_15 == 0
    var_16 = hash
    var_17 = cli_.handle_import_csv_data(target_csv_path=var_11, input_fn=var_16)
    assert var_17 == 1
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_specifications()
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_22 == 0
    cli_.handle_run_automated_collection(input_fn=var_18)


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_specifications()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    var_5 = cli_.handle_manage_property_data_sources()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources(scheduler=var_2)
    assert var_6 == 0
    var_7 = hash
    var_8 = cli_.handle_import_csv_data(target_csv_path=var_2, input_fn=var_7)
    assert var_8 == 1
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    cli_.build_parser()
    var_11 = cli_.handle_manage_property_data_sources()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources()
    assert var_13 == 0
    var_14 = cli_.handle_manage_property_data_sources()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_15 == 0
    var_16 = lambda *args, **kwargs: " :$\x0c/n"
    var_17 = cli_.handle_extract_property_locations(input_fn=var_16)
    assert var_17 == 1
    var_18 = cli_.handle_manage_property_data_sources()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_specifications()
    assert var_19 == 0
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_manage_property_data_sources()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_23 == 0
    var_24 = complex
    var_25 = cli_.handle_import_csv_data(target_csv_path=var_22, output_fn=var_24)
    assert var_25 == 0
    var_26 = cli_.handle_manage_property_data_sources()
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_specifications()
    assert var_27 == 0
    var_28 = cli_.handle_manage_property_data_sources()
    assert var_28 == 0
    var_29 = cli_.handle_manage_property_data_sources()
    assert var_29 == 0
    var_30 = cli_.handle_manage_property_data_sources(scheduler=var_26)
    assert var_30 == 0
    var_31 = cli_.handle_manage_property_data_sources()
    assert var_31 == 0
    var_32 = cli_.handle_manage_property_data_sources()
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_specifications()
    assert var_33 == 0
    var_34 = cli_.handle_manage_property_data_sources()
    assert var_34 == 0
    var_35 = cli_.handle_manage_property_data_sources()
    assert var_35 == 0
    var_36 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_36 == 0
    var_37 = lambda *args, **kwargs: " :$\x0c/n"
    var_38 = cli_.handle_extract_property_locations(input_fn=var_37)
    assert var_38 == 1
    cli_.build_parser()
    var_40 = cli_.handle_manage_property_data_sources()
    assert var_40 == 0
    var_41 = cli_.handle_manage_property_data_sources()
    assert var_41 == 0
    var_42 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_42 == 0
    var_43 = cli_.handle_manage_property_data_sources()
    assert var_43 == 0
    var_44 = cli_.handle_extract_property_specifications()
    assert var_44 == 0
    var_45 = cli_.handle_extract_property_locations()
    assert var_45 == 0
    cli_.handle_extract_property_specifications(source_csv_path=var_32, input_fn=var_16)


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = cli_.handle_manage_property_data_sources()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_specifications()
    assert var_1 == 0
    var_2 = cli_.handle_manage_property_data_sources()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(scheduler=var_0)
    assert var_4 == 0
    var_5 = hash
    var_6 = cli_.handle_import_csv_data(target_csv_path=var_0, input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_manage_property_data_sources()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_11 == 0
    var_12 = lambda *args, **kwargs: " :$\x0c/n"
    var_13 = cli_.handle_extract_property_locations(input_fn=var_12)
    assert var_13 == 1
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
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_manage_property_data_sources()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_specifications(output_fn=[])
    assert var_21 == 0
    var_22 = lambda *args, **kwargs: " :$\x0c/n"
    var_23 = cli_.handle_extract_property_locations(input_fn=var_22)
    assert var_23 == 1
    cli_.build_parser()
    cli_.build_parser()
    cli_.handle_run_automated_collection()
