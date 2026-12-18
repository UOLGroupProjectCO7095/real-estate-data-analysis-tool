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
        x = 1797615187054777600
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
    _pynguin_random.seed(1797615187054777600)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797615187054777600)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0


def test_1():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0


def test_2():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0


def test_3():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_3 == 0


def test_4():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = lambda *args, **kwargs: "\\B3$r0C%"
    var_2 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_2 == 1


def test_5():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0


def test_6():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn=var_0)
    assert var_1 == 0


def test_7():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    cli_.build_parser()


def test_8():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(output_fn=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_8 == 0
    var_9 = lambda *args, **kwargs: "\\B3$r0C%"
    var_10 = cli_.handle_extract_property_specifications(input_fn=var_9)
    assert var_10 == 1
    var_11 = cli_.handle_extract_property_locations()
    assert var_11 == 0


def test_9():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "\\B3$r0C%"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_6 == 0


def test_10():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn=var_0)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_16 == 0
    var_17 = lambda *args, **kwargs: "\\B3$r0C%"
    var_18 = cli_.handle_extract_property_specifications(input_fn=var_17)
    assert var_18 == 1
    var_19 = cli_.handle_manage_property_data_sources(
        manager=b"E\xa2\xfeI\xf3\x8f;\x8a\xd3&\xdc\x97_\x00 \xf5", output_fn=var_17
    )
    assert var_19 == 0


def test_11():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn=var_0)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "\\B3$r0C%"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    var_10 = lambda *args, **kwargs: "\\B3$r0C%"
    var_11 = cli_.handle_extract_property_specifications(input_fn=var_10)
    assert var_11 == 1
    var_12 = cli_.handle_extract_property_locations()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_13 == 0
    cli_.build_parser()


def test_12():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_1 == 0


def test_13():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_4 == 0
    var_5 = lambda *args, **kwargs: "\\B3$r0C%"
    var_6 = cli_.handle_extract_property_specifications(input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_10 == 0
    var_11 = lambda *args, **kwargs: "\\B3$r0C%"
    var_12 = cli_.handle_extract_property_specifications(input_fn=var_11)
    assert var_12 == 1
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations(output_fn=var_18)
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_locations()
    assert var_20 == 0
    var_21 = cli_.handle_import_csv_data()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_22 == 0
    cli_.build_parser()
    var_24 = cli_.handle_extract_property_locations()
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_locations()
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_locations(output_fn=var_25)
    assert var_26 == 0
    cli_.build_parser()


def test_14():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(output_fn=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_6 == 0
    var_7 = lambda *args, **kwargs: "\\B3$r0C%"
    var_8 = cli_.handle_extract_property_specifications(input_fn=var_7)
    assert var_8 == 1
    var_9 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_11 == 0
    var_12 = lambda *args, **kwargs: "\\B3$r0C%"
    var_13 = cli_.handle_extract_property_specifications(input_fn=var_12)
    assert var_13 == 1
    var_14 = cli_.handle_extract_property_locations()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(output_fn=var_17)
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_21 == 0
    cli_.build_parser()
    var_23 = cli_.handle_extract_property_locations()
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_locations()
    assert var_26 == 0
    var_27 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_27 == 0
    cli_.build_parser()


def test_15():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_import_csv_data()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(
        source_csv_path=var_13,
        output_fn="town house6Enter source ID or name to update: 6No property records found in CSV file.",
    )
    assert var_14 == 0


def test_16():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn=var_0)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "\\B3$r0C%"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_6 == 0
    var_7 = cli_.handle_import_csv_data()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_8 == 0
    var_9 = lambda *args, **kwargs: "\\B3$r0C%"
    var_10 = cli_.handle_extract_property_specifications(input_fn=var_9)
    assert var_10 == 1
    var_11 = cli_.handle_extract_property_locations()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_12 == 0
    var_13 = cli_.handle_import_csv_data()
    assert var_13 == 0
    var_14 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data(target_csv_path=var_2, output_fn=var_15)
    assert var_16 == 0


def test_17():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_import_csv_data()
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations(output_fn=var_9)
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0


def test_18():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "\\B3$r0C%"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_6 == 0
    var_7 = cli_.handle_import_csv_data()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_12 == 0
    var_13 = lambda *args, **kwargs: "\\B3$r0C%"
    var_14 = cli_.handle_extract_property_specifications(input_fn=var_13)
    assert var_14 == 1
    var_15 = cli_.handle_extract_property_locations()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(output_fn=var_17)
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_21 == 0
    cli_.build_parser()
    var_23 = cli_.handle_import_csv_data()
    assert var_23 == 0


def test_19():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0
    cli_.build_parser()


def test_20():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_import_csv_data()
    assert var_2 == 0


def test_21():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = lambda *args, **kwargs: "\\B3$r0C%"
    var_2 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_7 == 1


def test_22():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations()
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_12 == 0
    var_13 = lambda *args, **kwargs: "\\B3$r0C%"
    var_14 = cli_.handle_extract_property_specifications(input_fn=var_13)
    assert var_14 == 1
    var_15 = cli_.handle_extract_property_locations()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_17 == 0
    var_18 = lambda *args, **kwargs: "\\B3$r0C%"
    var_19 = cli_.handle_extract_property_specifications(input_fn=var_18)
    assert var_19 == 1
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    cli_.build_parser()
    var_22 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_22 == 0
    var_23 = lambda *args, **kwargs: "\\B3$r0C%"
    var_24 = cli_.handle_extract_property_specifications(input_fn=var_23)
    assert var_24 == 1
    var_25 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_locations()
    assert var_27 == 0
    var_28 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_specifications(input_fn=var_23)
    assert var_29 == 1
    var_30 = cli_.handle_import_csv_data()
    assert var_30 == 0
    var_31 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_specifications(target_csv_path=var_18)
    assert var_32 == 0


def test_23():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_1 == 0


def test_24():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0


def test_25():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = lambda *args, **kwargs: "\\B3$r0C%"
    var_2 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations(
        target_csv_path=var_5, output_fn=var_1
    )
    assert var_7 == 0


def test_26():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_1 == 0
    var_2 = cli_.handle_import_csv_data()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(output_fn=var_8)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_12 == 0
    cli_.build_parser()
    cli_.build_parser()


def test_27():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations
    var_8 = cli_.handle_extract_property_prices(output_fn=var_7)
    assert var_8 == 0


def test_28():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations
    var_8 = cli_.handle_extract_property_prices(output_fn=var_7)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_12 == 0
    var_13 = cli_.handle_import_csv_data()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_14 == 0
    var_15 = lambda *args, **kwargs: "\\B3$r0C%"
    var_16 = cli_.handle_extract_property_specifications(input_fn=var_15)
    assert var_16 == 1
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_19 == 0
    var_20 = lambda *args, **kwargs: "\\B3$r0C%"
    var_21 = cli_.handle_extract_property_specifications(input_fn=var_20)
    assert var_21 == 1
    var_22 = cli_.handle_extract_property_locations()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_locations(output_fn=var_22)
    assert var_23 == 0
    var_24 = cli_.handle_import_csv_data()
    assert var_24 == 0
    cli_.build_parser()
    var_26 = cli_.handle_extract_property_locations(
        target_csv_path=var_24, output_fn=var_20
    )
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_locations()
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_locations(output_fn=var_28)
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_locations()
    assert var_30 == 0
    var_31 = cli_.handle_import_csv_data()
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_32 == 0
    cli_.build_parser()
    var_34 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_34 == 0
    cli_.build_parser()


def test_29():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_import_csv_data()
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    cli_.build_parser()
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_import_csv_data()
    assert var_18 == 0
    var_19 = cli_.handle_manage_property_data_sources()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_20 == 0
    var_21 = lambda *args, **kwargs: "\\B3$r0C%"
    var_22 = cli_.handle_extract_property_specifications(input_fn=var_21)
    assert var_22 == 1
    var_23 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_23 == 0
    var_24 = lambda *args, **kwargs: "\\B3$r0C%"
    var_25 = cli_.handle_extract_property_specifications(input_fn=var_24)
    assert var_25 == 1
    var_26 = cli_.handle_extract_property_locations()
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_locations(output_fn=var_26)
    assert var_27 == 0
    var_28 = cli_.handle_import_csv_data()
    assert var_28 == 0
    cli_.build_parser()
    var_30 = cli_.handle_extract_property_locations(
        target_csv_path=var_28, output_fn=var_24
    )
    assert var_30 == 0
    var_31 = cli_.handle_extract_property_specifications(input_fn=var_21)
    assert var_31 == 1


def test_30():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations()
    assert var_12 == 0
    var_13 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_13 == 0
    var_14 = lambda *args, **kwargs: [-797.59]
    var_15 = cli_.handle_extract_property_prices(output_fn=var_14)
    assert var_15 == 0


def test_31():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "\\B3$r0C%"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(output_fn=var_7)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    var_10 = lambda *args, **kwargs: "\\B3$r0C%"
    var_11 = cli_.handle_extract_property_specifications(input_fn=var_10)
    assert var_11 == 1
    var_12 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications(input_fn=var_10)
    assert var_16 == 1
    var_17 = cli_.handle_manage_property_data_sources(manager=var_9)
    assert var_17 == 0


def test_32():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = str
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_0, output_fn=var_1)
    assert var_2 == 0


def test_33():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    var_8 = lambda *args, **kwargs: "\\B3$r0C%"
    var_9 = cli_.handle_extract_property_specifications(input_fn=var_8)
    assert var_9 == 1
    var_10 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_11 == 0
    var_12 = lambda *args, **kwargs: "\\B3$r0C%"
    var_13 = cli_.handle_extract_property_specifications(input_fn=var_12)
    assert var_13 == 1
    var_14 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_specifications(input_fn=var_12)
    assert var_18 == 1
    var_19 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_locations()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(output_fn=var_20)
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_locations()
    assert var_22 == 0
    var_23 = cli_.handle_import_csv_data()
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_24 == 0
    cli_.build_parser()
    var_26 = cli_.handle_extract_property_locations
    var_27 = cli_.handle_extract_property_prices(output_fn=var_26)
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_28 == 0
    var_29 = cli_.handle_import_csv_data()
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_30 == 0
    var_31 = lambda *args, **kwargs: "\\B3$r0C%"
    var_32 = cli_.handle_extract_property_specifications(input_fn=var_31)
    assert var_32 == 1
    var_33 = cli_.handle_extract_property_locations()
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_34 == 0
    var_35 = cli_.handle_import_csv_data()
    assert var_35 == 0
    var_36 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_36 == 0
    var_37 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_37 == 0
    var_38 = cli_.handle_extract_property_locations()
    assert var_38 == 0
    var_39 = cli_.handle_import_csv_data()
    assert var_39 == 0
    var_40 = cli_.handle_extract_property_locations()
    assert var_40 == 0
    var_41 = str
    var_42 = cli_.handle_extract_property_prices(
        target_csv_path=var_40, output_fn=var_41
    )
    assert var_42 == 0
    var_43 = cli_.handle_extract_property_specifications(target_csv_path=var_13)
    assert var_43 == 0


def test_34():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = lambda *args, **kwargs: "\\B3$r0C%"
    var_2 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations(
        target_csv_path=var_5, output_fn=var_1
    )
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    cli_.build_parser()


def test_35():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_import_csv_data()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    var_8 = lambda *args, **kwargs: "\\B3$r0C%"
    var_9 = cli_.handle_extract_property_specifications(input_fn=var_8)
    assert var_9 == 1
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    var_13 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations(target_csv_path=var_12)
    assert var_19 == 0


def test_36():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = str
    var_2 = cli_.handle_extract_property_prices(target_csv_path=var_0, output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_3 == 0
    var_4 = lambda *args, **kwargs: "\\B3$r0C%"
    var_5 = cli_.handle_extract_property_specifications(input_fn=var_4)
    assert var_5 == 1
    var_6 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations()
    assert var_8 == 0
    var_9 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications(input_fn=var_4)
    assert var_10 == 1
    cli_.build_parser()


def test_37():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0
    cli_.build_parser()
    var_2 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_4 == 0
    var_5 = lambda *args, **kwargs: "\\B3$r0C%"
    var_6 = cli_.handle_extract_property_specifications(input_fn=var_5)
    assert var_6 == 1
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    var_10 = lambda *args, **kwargs: "\\B3$r0C%"
    var_11 = cli_.handle_extract_property_specifications(input_fn=var_10)
    assert var_11 == 1
    var_12 = cli_.handle_extract_property_locations()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_14 == 0
    var_15 = lambda *args, **kwargs: "\\B3$r0C%"
    var_16 = cli_.handle_extract_property_specifications(input_fn=var_15)
    assert var_16 == 1
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(output_fn=var_17)
    assert var_18 == 0
    var_19 = cli_.handle_import_csv_data()
    assert var_19 == 0
    cli_.build_parser()
    var_21 = cli_.handle_extract_property_locations(
        target_csv_path=var_19, output_fn=var_15
    )
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(
        source_csv_path=True, target_csv_path=var_13
    )
    assert var_23 == 0


def test_38():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "\\B3$r0C%"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    var_8 = lambda *args, **kwargs: "\\B3$r0C%"
    var_9 = cli_.handle_extract_property_specifications(input_fn=var_8)
    assert var_9 == 1
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(output_fn=var_12)
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_18 == 0
    cli_.build_parser()


def test_39():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = lambda *args, **kwargs: "\\B3$r0C%"
    var_2 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations(
        target_csv_path=var_5, output_fn=var_1
    )
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations()
    assert var_8 == 0


def test_40():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(output_fn=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_locations
    var_9 = cli_.handle_extract_property_prices(output_fn=var_8)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(output_fn=var_0)
    assert var_11 == 0


@pytest.mark.xfail(strict=True)
def test_41():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = hash
    cli_.handle_extract_property_specifications(input_fn=[], output_fn=var_2)


@pytest.mark.xfail(strict=True)
def test_42():
    cli_.handle_extract_property_locations(
        source_csv_path={"\n": 981, "Invalid CSV file '": "two1  [1bham1brighton"},
        input_fn=b"\xc8t",
    )


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_1 == 0
    var_2 = cli_.handle_import_csv_data()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = lambda *args, **kwargs: "' was not found."
    cli_.handle_extract_property_locations(
        source_csv_path=b".F\xa2\xdfh\xb3c\xd7\xf8\x84", input_fn=var_4, output_fn=var_4
    )


@pytest.mark.xfail(strict=True)
def test_44():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_3 == 0
    cli_.handle_run_automated_collection(target_csv_path=(False,))


@pytest.mark.xfail(strict=True)
def test_45():
    cli_.handle_run_automated_collection(
        manager=True, target_csv_path=True, input_fn={}
    )


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = set
    cli_.handle_extract_property_locations(input_fn=-1, output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_1 == 0
    var_2 = lambda *args, **kwargs: "\\B3$r0C%"
    var_3 = cli_.handle_extract_property_specifications(input_fn=var_2)
    assert var_3 == 1
    var_4 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(output_fn=var_5)
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations(output_fn=var_9)
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations()
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_13 == 0
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_18 == 0
    var_19 = object
    cli_.handle_manage_property_data_sources(output_fn=var_19)


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(output_fn=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(output_fn=var_5)
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    cli_.build_parser()
    var_11 = cli_.handle_extract_property_locations()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations()
    assert var_14 == 0
    var_15 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_16 == 0
    var_17 = lambda *args, **kwargs: "\\B3$r0C%"
    var_18 = cli_.handle_extract_property_specifications(input_fn=var_17)
    assert var_18 == 1
    var_19 = cli_.handle_import_csv_data()
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_21 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    var_10 = lambda *args, **kwargs: "\\B3$r0C%"
    var_11 = cli_.handle_extract_property_specifications(input_fn=var_10)
    assert var_11 == 1
    var_12 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_12 == 0
    var_13 = cli_.handle_import_csv_data()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_14 == 0
    var_15 = lambda *args, **kwargs: "\\B3$r0C%"
    var_16 = cli_.handle_extract_property_specifications(input_fn=var_15)
    assert var_16 == 1
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_18 == 0
    var_19 = cli_.handle_import_csv_data()
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_locations(output_fn=var_21)
    assert var_22 == 0
    cli_.handle_run_automated_collection(output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_import_csv_data()
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    var_10 = lambda *args, **kwargs: "\\B3$r0C%"
    var_11 = cli_.handle_extract_property_specifications(input_fn=var_10)
    assert var_11 == 1
    var_12 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations()
    assert var_16 == 0
    var_17 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_17 == 0
    var_18 = cli_.handle_import_csv_data()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_locations(output_fn=var_19)
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_23 == 0
    var_24 = lambda *args, **kwargs: "\\B3$r0C%"
    var_25 = cli_.handle_extract_property_specifications(input_fn=var_24)
    assert var_25 == 1
    var_26 = cli_.handle_extract_property_locations()
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_27 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_51():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(output_fn=var_5)
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    cli_.build_parser()
    var_11 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_13 == 0
    var_14 = lambda *args, **kwargs: "\\B3$r0C%"
    var_15 = cli_.handle_extract_property_specifications(input_fn=var_14)
    assert var_15 == 1
    var_16 = cli_.handle_extract_property_locations()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_18 == 0
    var_19 = lambda *args, **kwargs: "\\B3$r0C%"
    var_20 = cli_.handle_extract_property_specifications(input_fn=var_19)
    assert var_20 == 1
    var_21 = cli_.handle_import_csv_data()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_locations()
    assert var_24 == 0
    var_25 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_25 == 0
    cli_.handle_extract_property_locations(
        input_fn=complex(-4353.2520367, 2329.1), output_fn=var_14
    )


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn=var_0)
    assert var_1 == 0
    var_2 = cli_.handle_import_csv_data()
    assert var_2 == 0
    var_3 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    var_6 = lambda *args, **kwargs: "\\B3$r0C%"
    var_7 = cli_.handle_extract_property_specifications(input_fn=var_6)
    assert var_7 == 1
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    cli_.handle_manage_property_data_sources(output_fn=False)


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_3 == 0
    cli_.handle_extract_property_locations(source_csv_path=var_2)


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(output_fn=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data()
    assert var_9 == 0
    var_10 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_13 == 0
    var_14 = lambda *args, **kwargs: "\\B3$r0C%"
    var_15 = cli_.handle_extract_property_specifications(input_fn=var_14)
    assert var_15 == 1
    var_16 = cli_.handle_extract_property_locations()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_17 == 0
    var_18 = cli_.handle_import_csv_data()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_locations()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(output_fn=var_20)
    assert var_21 == 0
    cli_.handle_manage_property_data_sources(
        input_fn=b'\xbfV"2\xc0\xff\x89', target_csv_path=var_12
    )


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_4 == 0
    cli_.handle_run_automated_collection(target_csv_path=var_3, input_fn=False)


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_4 == 0
    cli_.handle_import_csv_data(input_fn=var_4)


@pytest.mark.xfail(strict=True)
def test_57():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "\\B3$r0C%"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_6 == 0
    var_7 = cli_.handle_import_csv_data()
    assert var_7 == 0
    var_8 = cli_.build_parser()
    var_9 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_13 == 0
    var_14 = cli_.handle_import_csv_data()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(output_fn=var_15)
    assert var_16 == 0
    cli_.handle_extract_property_locations(source_csv_path=var_8, target_csv_path=set())


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = set
    cli_.handle_extract_property_specifications(input_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_59():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = lambda *args, **kwargs: "\\B3$r0C%"
    var_2 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_7 == 1
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(output_fn=var_11)
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0
    var_14 = cli_.handle_import_csv_data()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_15 == 0
    cli_.build_parser()
    var_17 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations()
    assert var_18 == 0
    var_19 = cli_.handle_import_csv_data()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_locations()
    assert var_24 == 0
    var_25 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_25 == 0
    cli_.handle_extract_property_prices(
        source_csv_path=var_17, target_csv_path=2041.35, input_fn=var_1, output_fn=var_1
    )


@pytest.mark.xfail(strict=True)
def test_60():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    var_10 = lambda *args, **kwargs: "\\B3$r0C%"
    var_11 = cli_.handle_extract_property_specifications(input_fn=var_10)
    assert var_11 == 1
    var_12 = cli_.handle_extract_property_locations()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_17 == 0
    var_18 = lambda *args, **kwargs: "\\B3$r0C%"
    var_19 = cli_.handle_extract_property_specifications(input_fn=var_18)
    assert var_19 == 1
    cli_.handle_import_csv_data(input_fn=var_1, output_fn=var_10)


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations()
    assert var_9 == 0
    var_10 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data()
    assert var_11 == 0
    cli_.build_parser()
    var_13 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_13 == 0
    var_14 = lambda *args, **kwargs: "\\B3$r0C%"
    var_15 = cli_.handle_extract_property_specifications(input_fn=var_14)
    assert var_15 == 1
    var_16 = cli_.handle_extract_property_locations()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations(output_fn=var_16)
    assert var_17 == 0
    var_18 = cli_.handle_import_csv_data()
    assert var_18 == 0
    cli_.build_parser()
    var_20 = cli_.handle_extract_property_locations(
        target_csv_path=var_18, output_fn=var_14
    )
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_23 == 0
    var_24 = lambda *args, **kwargs: "\\B3$r0C%"
    var_25 = cli_.handle_extract_property_specifications(input_fn=var_24)
    assert var_25 == 1
    var_26 = cli_.handle_extract_property_locations()
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_27 == 0
    var_28 = cli_.handle_import_csv_data()
    assert var_28 == 0
    var_29 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_29 == 0
    var_30 = cli_.handle_import_csv_data()
    assert var_30 == 0
    var_31 = cli_.handle_extract_property_locations()
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_32 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_62():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = lambda *args, **kwargs: "\\B3$r0C%"
    var_2 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations(
        target_csv_path=var_5, output_fn=var_1
    )
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    cli_.build_parser()
    var_10 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_10 == 0
    var_11 = lambda *args, **kwargs: "\\B3$r0C%"
    var_12 = cli_.handle_extract_property_specifications(input_fn=var_11)
    assert var_12 == 1
    var_13 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_specifications(input_fn=var_11)
    assert var_17 == 1
    var_18 = cli_.handle_extract_property_locations()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_19 == 0
    cli_.handle_run_automated_collection(input_fn=var_14)


@pytest.mark.xfail(strict=True)
def test_63():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = lambda *args, **kwargs: "\\B3$r0C%"
    var_2 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations(
        target_csv_path=var_5, output_fn=var_1
    )
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0
    var_14 = cli_.handle_import_csv_data()
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(output_fn=var_17)
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_21 == 0
    cli_.build_parser()
    var_23 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_24 == 0
    var_25 = lambda *args, **kwargs: "\\B3$r0C%"
    var_26 = cli_.handle_extract_property_specifications(input_fn=var_25)
    assert var_26 == 1
    var_27 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_locations()
    assert var_29 == 0
    var_30 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_30 == 0
    var_31 = cli_.handle_extract_property_specifications(input_fn=var_25)
    assert var_31 == 1
    var_32 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_33 == 0
    var_34 = cli_.handle_import_csv_data()
    assert var_34 == 0
    var_35 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_35 == 0
    var_36 = lambda *args, **kwargs: "\\B3$r0C%"
    var_37 = cli_.handle_extract_property_specifications(input_fn=var_36)
    assert var_37 == 1
    var_38 = cli_.handle_extract_property_locations()
    assert var_38 == 0
    var_39 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_39 == 0
    var_40 = cli_.handle_import_csv_data()
    assert var_40 == 0
    cli_.build_parser()
    cli_.handle_manage_property_data_sources(target_csv_path=var_2)


@pytest.mark.xfail(strict=True)
def test_64():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_7 == 0
    var_8 = lambda *args, **kwargs: "\\B3$r0C%"
    var_9 = cli_.handle_extract_property_specifications(input_fn=var_8)
    assert var_9 == 1
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(output_fn=var_10)
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    cli_.build_parser()
    var_14 = cli_.handle_extract_property_locations(
        target_csv_path=var_12, output_fn=var_8
    )
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources()
    assert var_21 == 0
    var_22 = cli_.handle_import_csv_data()
    assert var_22 == 0
    var_23 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_locations()
    assert var_26 == 0
    var_27 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_27 == 0
    cli_.handle_extract_property_specifications(
        source_csv_path=False, target_csv_path=2146
    )


@pytest.mark.xfail(strict=True)
def test_65():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_1 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_66():
    cli_.handle_extract_property_specifications(source_csv_path=1000)


@pytest.mark.xfail(strict=True)
def test_67():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_1 == 0
    var_2 = cli_.handle_import_csv_data()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_3 == 0
    cli_.handle_run_automated_collection(target_csv_path=758, output_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_68():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "\\B3$r0C%"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    var_8 = str
    var_9 = cli_.handle_extract_property_prices(target_csv_path=var_7, output_fn=var_8)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(output_fn={True, ""})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations()
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_manage_property_data_sources()
    assert var_16 == 0
    cli_.handle_run_automated_collection(
        manager=1006, target_csv_path=50.0, output_fn=var_3
    )


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(output_fn=var_0)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "\\B3$r0C%"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_9 == 1
    var_10 = cli_.handle_import_csv_data()
    assert var_10 == 0
    var_11 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0
    cli_.build_parser()
    var_14 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_14 == 0
    var_15 = cli_.handle_import_csv_data()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_16 == 0
    var_17 = lambda *args, **kwargs: "\\B3$r0C%"
    var_18 = cli_.handle_extract_property_specifications(input_fn=var_17)
    assert var_18 == 1
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_locations(target_csv_path=[False, 917, -3422])
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_21 == 0
    cli_.handle_extract_property_locations(source_csv_path=var_11)


@pytest.mark.xfail(strict=True)
def test_70():
    var_0 = cli_.handle_import_csv_data()
    assert var_0 == 0
    var_1 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: "\\B3$r0C%"
    var_4 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_4 == 1
    var_5 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    var_8 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications(input_fn=var_3)
    assert var_9 == 1
    var_10 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_10 == 0
    var_11 = lambda *args, **kwargs: "\\B3$r0C%"
    var_12 = cli_.handle_extract_property_specifications(input_fn=var_11)
    assert var_12 == 1
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0
    var_14 = str
    var_15 = cli_.handle_extract_property_prices(
        target_csv_path=var_13, output_fn=var_14
    )
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_locations()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(output_fn=var_17)
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0
    var_20 = cli_.handle_import_csv_data()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_21 == 0
    cli_.build_parser()
    var_23 = cli_.handle_extract_property_locations
    var_24 = cli_.handle_extract_property_prices(output_fn=var_23)
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_locations()
    assert var_26 == 0
    var_27 = cli_.handle_import_csv_data()
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_locations()
    assert var_30 == 0
    var_31 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_31 == 0
    cli_.handle_run_automated_collection(target_csv_path="aA)dS\nfp")


@pytest.mark.xfail(strict=True)
def test_71():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_0 == 0
    var_1 = lambda *args, **kwargs: "\\B3$r0C%"
    var_2 = cli_.handle_extract_property_specifications(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_import_csv_data()
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations(
        target_csv_path=var_5, output_fn=var_1
    )
    assert var_7 == 0
    var_8 = cli_.handle_import_csv_data()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(output_fn=var_10)
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations()
    assert var_12 == 0
    var_13 = cli_.handle_import_csv_data()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_14 == 0
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_locations
    var_17 = cli_.handle_extract_property_prices(output_fn=var_16)
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_locations(output_fn=var_19)
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_locations()
    assert var_23 == 0
    var_24 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_24 == 0
    var_25 = cli_.handle_import_csv_data()
    assert var_25 == 0
    var_26 = cli_.handle_import_csv_data(target_csv_path=-3407.0)
    assert var_26 == 0
    var_27 = cli_.handle_import_csv_data()
    assert var_27 == 0
    cli_.build_parser()
    var_29 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_locations()
    assert var_30 == 0
    var_31 = cli_.handle_extract_property_locations(output_fn=var_30)
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_locations()
    assert var_32 == 0
    var_33 = cli_.handle_import_csv_data()
    assert var_33 == 0
    var_34 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_34 == 0
    cli_.build_parser()
    var_36 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_36 == 0
    var_37 = lambda *args, **kwargs: 525
    cli_.handle_extract_property_specifications(
        target_csv_path=var_37, input_fn={}, output_fn=complex(-2588.662, 1874.03)
    )


@pytest.mark.xfail(strict=True)
def test_72():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations()
    assert var_3 == 0
    var_4 = cli_.handle_import_csv_data()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_locations
    var_8 = cli_.handle_extract_property_prices(output_fn=var_7)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations()
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_locations(output_fn=var_13)
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_15 == 0
    var_16 = lambda *args, **kwargs: "\\B3$r0C%"
    var_17 = cli_.handle_extract_property_specifications(input_fn=var_16)
    assert var_17 == 1
    var_18 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_locations()
    assert var_20 == 0
    var_21 = cli_.handle_manage_property_data_sources(manager=(-2000.49, 10.0))
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_specifications(input_fn=var_16)
    assert var_22 == 1
    var_23 = cli_.handle_extract_property_locations(target_csv_path=None)
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_locations()
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_locations(output_fn=var_24)
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_locations()
    assert var_26 == 0
    var_27 = cli_.handle_import_csv_data()
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_28 == 0
    cli_.build_parser()
    var_30 = cli_.handle_extract_property_locations(target_csv_path=[True, True])
    assert var_30 == 0
    var_31 = lambda *args, **kwargs: "\\B3$r0C%"
    var_32 = cli_.handle_extract_property_specifications(input_fn=var_31)
    assert var_32 == 1
    cli_.handle_extract_property_locations(source_csv_path=var_31)
