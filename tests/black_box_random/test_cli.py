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
        x = 1797611996221054700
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
    _pynguin_random.seed(1797611996221054700)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797611996221054700)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0


def test_1():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0


def test_2():
    var_0 = cli_.handle_extract_property_prices()
    assert var_0 == 0


def test_3():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()


def test_4():
    var_0 = cli_.handle_extract_property_prices()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    cli_.build_parser()


def test_5():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(output_fn={})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(output_fn={})
    assert var_7 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()


def test_6():
    cli_.build_parser()


def test_7():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0


def test_8():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(output_fn={})
    assert var_6 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_9 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(output_fn={})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(output_fn={})
    assert var_13 == 0
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices()
    assert var_17 == 0
    cli_.build_parser()


def test_9():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(output_fn={})
    assert var_5 == 0
    cli_.build_parser()
    cli_.build_parser()


def test_10():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices()
    assert var_3 == 0
    var_4 = int
    var_5 = cli_.handle_import_csv_data(output_fn=var_4)
    assert var_5 == 0


def test_11():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(output_fn={})
    assert var_3 == 0
    cli_.build_parser()
    var_5 = cli_.handle_extract_property_prices()
    assert var_5 == 0
    var_6 = int
    var_7 = cli_.handle_import_csv_data(output_fn=var_6)
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(output_fn={})
    assert var_10 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_13 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(output_fn={})
    assert var_14 == 0
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(output_fn={})
    assert var_18 == 0
    cli_.build_parser()
    var_20 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(output_fn={})
    assert var_24 == 0
    cli_.build_parser()
    var_26 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_prices(output_fn={})
    assert var_27 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()


def test_12():
    var_0 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_1 = cli_.handle_import_csv_data(output_fn=var_0)
    assert var_1 == 0


def test_13():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(output_fn={})
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_extract_property_prices()
    assert var_9 == 0
    var_10 = int
    var_11 = cli_.handle_import_csv_data(output_fn=var_10)
    assert var_11 == 0
    cli_.build_parser()


def test_14():
    var_0 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_1 = cli_.handle_import_csv_data(output_fn=var_0)
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(output_fn={})
    assert var_5 == 0
    cli_.build_parser()
    var_7 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(output_fn={})
    assert var_8 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_11 = cli_.handle_extract_property_prices()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(output_fn={})
    assert var_14 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_17 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(output_fn={})
    assert var_18 == 0
    cli_.build_parser()
    var_20 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(output_fn={})
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(output_fn={})
    assert var_23 == 0
    cli_.build_parser()
    var_25 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_prices()
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_prices(output_fn={})
    assert var_28 == 0
    cli_.build_parser()
    var_30 = cli_.handle_extract_property_prices()
    assert var_30 == 0
    var_31 = int
    var_32 = cli_.handle_import_csv_data(output_fn=var_31)
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_33 == 0
    cli_.build_parser()


def test_15():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_prices()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(output_fn={})
    assert var_3 == 0
    var_4 = cli_.build_parser()
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_4
    )
    assert var_6 == 0


def test_16():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices()
    assert var_3 == 0
    var_4 = int
    var_5 = cli_.handle_import_csv_data(output_fn=var_4)
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(output_fn={})
    assert var_8 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_12 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(output_fn={})
    assert var_13 == 0
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(output_fn={})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(output_fn={})
    assert var_19 == 0
    cli_.build_parser()
    var_21 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(output_fn={})
    assert var_22 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_25 = cli_.handle_import_csv_data(output_fn=var_4)
    assert var_25 == 0


def test_17():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_4 = cli_.handle_import_csv_data(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(output_fn={})
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(output_fn={})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices()
    assert var_13 == 0
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_prices()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(output_fn={})
    assert var_17 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_21 = cli_.handle_extract_property_prices()
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(output_fn={})
    assert var_23 == 0
    var_24 = cli_.build_parser()
    cli_.build_parser()
    var_26 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_24
    )
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_locations(output_fn=False)
    assert var_27 == 0


def test_18():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(output_fn={})
    assert var_5 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_8 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_9 = cli_.handle_import_csv_data(output_fn=var_8)
    assert var_9 == 0
    cli_.build_parser()


def test_19():
    cli_.build_parser()
    var_1 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_2 = cli_.handle_import_csv_data(output_fn=var_1)
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(output_fn={})
    assert var_4 == 0
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_prices()
    assert var_6 == 0
    var_7 = int
    var_8 = cli_.handle_import_csv_data(output_fn=var_7)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(output_fn={})
    assert var_11 == 0
    cli_.build_parser()
    var_13 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(output_fn={})
    assert var_14 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_17 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(output_fn={})
    assert var_18 == 0
    cli_.build_parser()
    var_20 = cli_.handle_extract_property_prices()
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(output_fn={})
    assert var_22 == 0
    cli_.build_parser()


def test_20():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(output_fn={})
    assert var_4 == 0
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(output_fn={})
    assert var_10 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_13 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_14 = cli_.handle_import_csv_data(output_fn=var_13)
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(output_fn={})
    assert var_16 == 0
    cli_.build_parser()
    var_18 = cli_.handle_extract_property_prices()
    assert var_18 == 0
    var_19 = int
    var_20 = cli_.handle_import_csv_data(output_fn=var_19)
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices()
    assert var_21 == 0


def test_21():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(output_fn={})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(output_fn={})
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices()
    assert var_9 == 0
    cli_.build_parser()
    var_11 = cli_.handle_extract_property_prices()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(output_fn={})
    assert var_13 == 0
    var_14 = cli_.build_parser()
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_14
    )
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(output_fn={})
    assert var_19 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_22 = repr
    var_23 = cli_.handle_extract_property_locations(target_csv_path=var_22)
    assert var_23 == 0


def test_22():
    var_0 = cli_.handle_extract_property_locations(target_csv_path=[])
    assert var_0 == 0


def test_23():
    var_0 = cli_.handle_extract_property_prices(source_csv_path=-115.56)
    assert var_0 == 0


def test_24():
    var_0 = cli_.handle_extract_property_prices(source_csv_path=set())
    assert var_0 == 0


def test_25():
    var_0 = cli_.handle_extract_property_prices(source_csv_path=set())
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_locations(target_csv_path=[])
    assert var_4 == 0
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(output_fn={})
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(output_fn={})
    assert var_13 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_17 = cli_.handle_extract_property_prices()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(output_fn={})
    assert var_19 == 0
    var_20 = cli_.build_parser()
    cli_.build_parser()
    var_22 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_20
    )
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(output_fn={})
    assert var_24 == 0
    cli_.build_parser()
    var_26 = cli_.handle_extract_property_prices()
    assert var_26 == 0
    var_27 = int
    var_28 = cli_.handle_import_csv_data(output_fn=var_27)
    assert var_28 == 0
    var_29 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_30 = cli_.handle_import_csv_data(output_fn=var_29)
    assert var_30 == 0
    var_31 = cli_.handle_import_csv_data()
    assert var_31 == 0


def test_26():
    var_0 = cli_.handle_extract_property_prices()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    var_5 = int
    var_6 = cli_.handle_import_csv_data(output_fn=var_5)
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[])
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(output_fn={})
    assert var_10 == 0
    cli_.build_parser()
    var_12 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(output_fn={})
    assert var_13 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_17 = cli_.handle_extract_property_prices()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(output_fn={})
    assert var_19 == 0
    var_20 = cli_.build_parser()
    cli_.build_parser()
    var_22 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_20
    )
    assert var_22 == 0
    var_23 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_24 = cli_.handle_import_csv_data(output_fn=var_23)
    assert var_24 == 0
    cli_.build_parser()
    var_26 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_prices(output_fn={})
    assert var_27 == 0
    cli_.build_parser()
    var_29 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_29 == 0
    var_30 = cli_.handle_extract_property_prices()
    assert var_30 == 0
    var_31 = cli_.handle_extract_property_prices()
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_32 == 0
    var_33 = cli_.handle_extract_property_prices(output_fn={})
    assert var_33 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_36 = cli_.handle_extract_property_prices()
    assert var_36 == 0


def test_27():
    var_0 = cli_.handle_extract_property_prices(source_csv_path=set())
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=var_0)
    assert var_1 == 0


def test_28():
    var_0 = cli_.handle_extract_property_prices(source_csv_path=set())
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_locations(target_csv_path=var_0)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(output_fn={})
    assert var_4 == 0
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(output_fn={})
    assert var_7 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_10 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(output_fn={})
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data(target_csv_path=True, output_fn={})
    assert var_12 == 0


def test_29():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(output_fn={})
    assert var_7 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_10 = cli_.handle_extract_property_prices()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(output_fn={})
    assert var_12 == 0
    var_13 = cli_.build_parser()
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_13
    )
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(output_fn={})
    assert var_18 == 0
    cli_.build_parser()
    var_20 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(output_fn={})
    assert var_21 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_24 = cli_.handle_import_csv_data()
    assert var_24 == 0


@pytest.mark.xfail(strict=True)
def test_30():
    cli_.handle_import_csv_data(input_fn=[])


@pytest.mark.xfail(strict=True)
def test_31():
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_32():
    cli_.handle_extract_property_locations(source_csv_path=())


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    var_5 = str
    cli_.handle_run_automated_collection(output_fn=var_5)


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(output_fn={})
    assert var_5 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(output_fn={})
    assert var_9 == 0
    cli_.build_parser()
    var_11 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_11 == 0
    cli_.handle_extract_property_locations(source_csv_path=var_9)


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = cli_.handle_extract_property_prices()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(output_fn={})
    assert var_3 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(output_fn={})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(output_fn={})
    assert var_11 == 0
    cli_.build_parser()
    var_13 = int
    cli_.handle_manage_property_data_sources(output_fn=var_13)


@pytest.mark.xfail(strict=True)
def test_36():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(output_fn={})
    assert var_5 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_8 = lambda *args, **kwargs: "Confirm removal of '"
    cli_.handle_manage_property_data_sources(output_fn=var_8, target_csv_path=set())


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.build_parser
    cli_.handle_extract_property_prices(input_fn=var_1)


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(output_fn={})
    assert var_5 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_8 == 0
    cli_.build_parser()
    var_10 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(output_fn={})
    assert var_11 == 0
    cli_.build_parser()
    var_13 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(output_fn={})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(output_fn={})
    assert var_19 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_22 = cli_.handle_extract_property_prices()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(output_fn={})
    assert var_24 == 0
    cli_.build_parser()
    var_26 = cli_.handle_import_csv_data
    cli_.handle_run_automated_collection(output_fn=var_26)


@pytest.mark.xfail(strict=True)
def test_39():
    var_0 = cli_.handle_extract_property_prices()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_5 = int
    cli_.handle_import_csv_data(input_fn=var_5)


@pytest.mark.xfail(strict=True)
def test_40():
    var_0 = cli_.handle_extract_property_prices()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(output_fn={})
    assert var_8 == 0
    cli_.build_parser()
    var_10 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(output_fn={})
    assert var_11 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_14 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(output_fn={})
    assert var_15 == 0
    cli_.build_parser()
    var_17 = cli_.handle_extract_property_prices()
    assert var_17 == 0
    var_18 = list
    cli_.handle_run_automated_collection(target_csv_path=var_18)


@pytest.mark.xfail(strict=True)
def test_41():
    cli_.handle_run_automated_collection(target_csv_path=(-1585, 1194.17))


@pytest.mark.xfail(strict=True)
def test_42():
    var_0 = cli_.handle_extract_property_prices()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(output_fn={})
    assert var_6 == 0
    cli_.build_parser()
    var_8 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_9 = cli_.handle_import_csv_data(output_fn=var_8)
    assert var_9 == 0
    cli_.build_parser()
    var_11 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(output_fn={})
    assert var_13 == 0
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(output_fn={})
    assert var_16 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_19 = cli_.handle_extract_property_prices()
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(output_fn={})
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(output_fn={})
    assert var_24 == 0
    cli_.build_parser()
    var_26 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_prices()
    assert var_27 == 0
    cli_.handle_extract_property_locations(source_csv_path=3310.16)


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    var_5 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_6 = cli_.handle_import_csv_data(output_fn=var_5)
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(output_fn={})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(output_fn={})
    assert var_10 == 0
    cli_.build_parser()
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_44():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = tuple
    cli_.handle_import_csv_data(target_csv_path=var_1, input_fn=None, output_fn=var_1)


@pytest.mark.xfail(strict=True)
def test_45():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_prices()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(output_fn={})
    assert var_3 == 0
    var_4 = cli_.build_parser()
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_4
    )
    assert var_6 == 0
    var_7 = cli_.handle_import_csv_data
    cli_.handle_extract_property_locations(input_fn=var_7)


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(output_fn={})
    assert var_7 == 0
    cli_.build_parser()
    var_9 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(output_fn={})
    assert var_10 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_13 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(output_fn={})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices()
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(output_fn={})
    assert var_18 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_21 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(output_fn={})
    assert var_23 == 0
    cli_.build_parser()
    var_25 = cli_.handle_extract_property_prices()
    assert var_25 == 0
    var_26 = int
    var_27 = cli_.handle_import_csv_data(output_fn=var_26)
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_28 == 0
    var_29 = cli_.handle_extract_property_prices(output_fn={})
    assert var_29 == 0
    cli_.build_parser()
    cli_.handle_run_automated_collection(input_fn=-806)


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = cli_.handle_extract_property_prices()
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(output_fn={})
    assert var_8 == 0
    cli_.build_parser()
    var_10 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(output_fn={})
    assert var_11 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_14 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(output_fn={})
    assert var_15 == 0
    cli_.build_parser()
    var_17 = cli_.handle_extract_property_prices()
    assert var_17 == 0
    var_18 = int
    var_19 = cli_.handle_import_csv_data(output_fn=var_18)
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(output_fn={})
    assert var_21 == 0
    cli_.build_parser()
    var_23 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_24 = cli_.handle_import_csv_data(output_fn=var_23)
    assert var_24 == 0
    cli_.build_parser()
    var_26 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_26 == 0
    var_27 = cli_.handle_extract_property_prices(output_fn={})
    assert var_27 == 0
    var_28 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_28 == 0
    cli_.handle_extract_property_locations(source_csv_path=var_23)


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(output_fn={})
    assert var_4 == 0
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(output_fn={})
    assert var_12 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(output_fn={})
    assert var_17 == 0
    cli_.build_parser()
    var_19 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(output_fn={})
    assert var_20 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.handle_run_automated_collection(manager=True, output_fn=var_11)


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_prices()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(output_fn={})
    assert var_8 == 0
    var_9 = cli_.build_parser()
    cli_.build_parser()
    var_11 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_9
    )
    assert var_11 == 0
    cli_.build_parser()
    var_13 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(output_fn={})
    assert var_14 == 0
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_prices()
    assert var_16 == 0
    var_17 = int
    var_18 = cli_.handle_import_csv_data(output_fn=var_17)
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(output_fn={})
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices(output_fn={})
    assert var_22 == 0
    cli_.build_parser()
    cli_.handle_run_automated_collection(input_fn=var_17)


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    var_5 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_6 = cli_.handle_import_csv_data(output_fn=var_5)
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(output_fn={})
    assert var_9 == 0
    cli_.build_parser()
    var_11 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(output_fn={})
    assert var_12 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(output_fn={})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(output_fn={})
    assert var_19 == 0
    cli_.build_parser()
    var_21 = cli_.handle_extract_property_prices()
    assert var_21 == 0
    var_22 = int
    var_23 = cli_.handle_import_csv_data(output_fn=var_22)
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices()
    assert var_24 == 0
    var_25 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_25 == 0
    var_26 = cli_.handle_extract_property_prices(output_fn={})
    assert var_26 == 0
    cli_.build_parser()
    cli_.build_parser()
    cli_.build_parser()
    var_30 = cli_.handle_extract_property_prices()
    assert var_30 == 0
    var_31 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_31 == 0
    var_32 = cli_.handle_extract_property_prices(output_fn={})
    assert var_32 == 0
    var_33 = cli_.build_parser()
    cli_.build_parser()
    var_35 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_33
    )
    assert var_35 == 0
    cli_.handle_extract_property_locations(
        source_csv_path=var_23,
        target_csv_path=b"\xd8\xc7\x98\xc9X\xd7\xa0",
        input_fn=var_32,
        output_fn=var_5,
    )


@pytest.mark.xfail(strict=True)
def test_51():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(output_fn={})
    assert var_3 == 0
    cli_.build_parser()
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(output_fn={})
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_prices()
    assert var_8 == 0
    var_9 = int
    var_10 = cli_.handle_import_csv_data(output_fn=var_9)
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(output_fn={})
    assert var_13 == 0
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(output_fn={})
    assert var_16 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_19 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(output_fn={})
    assert var_20 == 0
    cli_.build_parser()
    var_22 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices()
    assert var_23 == 0
    cli_.handle_extract_property_locations(
        source_csv_path=var_15,
        target_csv_path=var_23,
        input_fn=b"\xf1\xdf\xdf\xed|\xcb\xd8]4\x8f\xa3d\x13\x01\xef\x88\xdc",
        output_fn=var_9,
    )


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(output_fn={})
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_8 == 0
    cli_.handle_manage_property_data_sources(input_fn=544.0)


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn={})
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(output_fn={})
    assert var_5 == 0
    var_6 = cli_.build_parser()
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_6
    )
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(output_fn={})
    assert var_11 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_14 = cli_.handle_extract_property_prices()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices(output_fn={})
    assert var_16 == 0
    cli_.build_parser()
    var_18 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_19 = cli_.handle_import_csv_data(output_fn=var_18)
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_20 == 0
    cli_.build_parser()
    var_22 = repr
    cli_.handle_extract_property_locations(
        source_csv_path=var_18, input_fn=var_18, output_fn=var_22
    )


@pytest.mark.xfail(strict=True)
def test_54():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_prices()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(output_fn={})
    assert var_3 == 0
    var_4 = cli_.build_parser()
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_locations(
        source_csv_path=None, output_fn=var_4
    )
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations(target_csv_path=[])
    assert var_7 == 0
    var_8 = lambda *args, **kwargs: ".csv"
    cli_.handle_extract_property_prices(input_fn=var_8, output_fn=None)


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = cli_.handle_extract_property_prices(source_csv_path=set())
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(output_fn={})
    assert var_3 == 0
    cli_.build_parser()
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(output_fn={})
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(output_fn={})
    assert var_12 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_prices()
    assert var_15 == 0
    var_16 = lambda *args, **kwargs: []
    cli_.handle_extract_property_prices(input_fn=var_16, output_fn=var_16)


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = complex
    cli_.handle_extract_property_prices(input_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_57():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_locations(target_csv_path=[])
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(output_fn={})
    assert var_6 == 0
    cli_.build_parser()
    var_8 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=set())
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(target_csv_path=var_10)
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_13 == 0
    var_14 = cli_.handle_extract_property_prices(output_fn={})
    assert var_14 == 0
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(output_fn={})
    assert var_17 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_20 = cli_.handle_extract_property_prices(source_csv_path=set())
    assert var_20 == 0
    cli_.handle_run_automated_collection(
        target_csv_path=[False, -1714, False], input_fn=True
    )


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn={})
    assert var_2 == 0
    cli_.build_parser()
    var_4 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(output_fn={})
    assert var_5 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_8 = (
        lambda *args, **kwargs: "data-property-typeGdata-bedroomsG; expected one of: "
    )
    var_9 = cli_.handle_import_csv_data(output_fn=var_8)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(source_csv_path=set())
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations(target_csv_path=var_10)
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(output_fn={})
    assert var_13 == 0
    cli_.build_parser()
    var_15 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_prices()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_prices(output_fn={})
    assert var_18 == 0
    cli_.build_parser()
    var_20 = cli_.handle_extract_property_locations(target_csv_path=[])
    assert var_20 == 0
    var_21 = cli_.handle_extract_property_prices(source_csv_path=-115.56)
    assert var_21 == 0
    var_22 = cli_.handle_extract_property_prices()
    assert var_22 == 0
    var_23 = cli_.handle_extract_property_prices(target_csv_path={"h"})
    assert var_23 == 0
    var_24 = cli_.handle_extract_property_prices(output_fn={})
    assert var_24 == 0
    cli_.handle_extract_property_locations(input_fn=var_10)
