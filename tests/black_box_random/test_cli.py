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
        x = 101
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
    _pynguin_random.seed(101)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(101)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0


def test_1():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0


def test_2():
    cli_.build_parser()


def test_3():
    var_0 = lambda *args, **kwargs: -954
    var_1 = cli_.handle_extract_property_locations(output_fn=var_0)
    assert var_1 == 0


def test_4():
    var_0 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_0 == 0


def test_5():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0


def test_6():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors()
    assert var_6 == 0
    var_7 = lambda *args, **kwargs: -954
    var_8 = cli_.handle_extract_property_locations(output_fn=var_7)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_schedule(target_csv_path=var_1)
    assert var_9 == 0


def test_7():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(target_csv_path=var_2)
    assert var_3 == 0


def test_8():
    var_0 = lambda *args, **kwargs: -954
    var_1 = cli_.handle_extract_property_locations(output_fn=var_0)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_schedule()
    assert var_3 == 0


def test_9():
    cli_.build_parser()
    var_1 = lambda *args, **kwargs: '"T?'
    var_2 = cli_.handle_import_csv_data(input_fn=var_1)
    assert var_2 == 1


def test_10():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_5 = lambda *args, **kwargs: '"T?'
    var_6 = cli_.handle_import_csv_data(input_fn=var_5)
    assert var_6 == 1
    var_7 = lambda *args, **kwargs: -954
    var_8 = cli_.handle_extract_property_locations(output_fn=var_7)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_schedule()
    assert var_10 == 0
    var_11 = lambda *args, **kwargs: -954
    var_12 = cli_.handle_extract_property_locations(output_fn=var_11)
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_errors()
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_15 == 0
    var_16 = cli_.handle_import_csv_data(output_fn=var_7)
    assert var_16 == 0


def test_11():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: -954
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_schedule()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_errors()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_locations()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_prices(target_csv_path=var_10)
    assert var_11 == 0
    cli_.build_parser()
    var_13 = lambda *args, **kwargs: '"T?'
    var_14 = cli_.handle_import_csv_data(input_fn=var_13)
    assert var_14 == 1
    var_15 = lambda *args, **kwargs: -954
    var_16 = cli_.handle_extract_property_locations(output_fn=var_15)
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_schedule(scheduler=set())
    assert var_18 == 0


def test_12():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path=var_5)
    assert var_6 == 0
    var_7 = lambda *args, **kwargs: -954
    var_8 = cli_.handle_extract_property_locations(output_fn=var_7)
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_9 == 0
    var_10 = cli_.handle_manage_collection_errors()
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_locations()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_12 == 0
    cli_.build_parser()
    var_14 = lambda *args, **kwargs: '"T?'
    var_15 = cli_.handle_import_csv_data(input_fn=var_14)
    assert var_15 == 1
    cli_.build_parser()


def test_13():
    var_0 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_0 == 0
    cli_.build_parser()
    var_2 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors()
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_locations()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_5 == 0
    var_6 = cli_.handle_manage_collection_errors()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_locations()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(target_csv_path=var_7)
    assert var_8 == 0
    var_9 = lambda *args, **kwargs: -954
    var_10 = cli_.handle_extract_property_locations(output_fn=var_9)
    assert var_10 == 0
    var_11 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_11 == 0
    var_12 = cli_.handle_manage_collection_schedule()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications(
        output_fn={"validation_error": "6EitemsE, duplicates_skipped="}
    )
    assert var_13 == 0


def test_14():
    cli_.build_parser()
    var_1 = lambda *args, **kwargs: '"T?'
    var_2 = cli_.handle_import_csv_data(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = lambda *args, **kwargs: -954
    var_7 = cli_.handle_extract_property_locations(output_fn=var_6)
    assert var_7 == 0
    var_8 = lambda *args, **kwargs: -954
    var_9 = cli_.handle_extract_property_locations(output_fn=var_8)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_schedule()
    assert var_11 == 0
    var_12 = cli_.handle_import_csv_data()
    assert var_12 == 0


def test_15():
    cli_.build_parser()
    var_1 = cli_.handle_import_csv_data(output_fn="VqW`V\t\tcc,mV`")
    assert var_1 == 0


def test_16():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=1263.63, target_csv_path=()
    )
    assert var_0 == 0


def test_17():
    var_0 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_0 == 0
    var_1 = lambda *args, **kwargs: -954
    var_2 = cli_.handle_extract_property_locations(output_fn=var_1)
    assert var_2 == 0
    cli_.build_parser()
    cli_.build_parser()
    var_5 = cli_.handle_import_csv_data(output_fn="VqW`V\t\tcc,mV`")
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_6 == 0
    cli_.build_parser()


@pytest.mark.xfail(strict=True)
def test_18():
    cli_.handle_extract_property_specifications(
        source_csv_path=complex(346.2432, 876.0), target_csv_path=None
    )


@pytest.mark.xfail(strict=True)
def test_19():
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_21():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors()
    assert var_2 == 0
    var_3 = object
    cli_.handle_extract_property_specifications(
        source_csv_path=var_3, target_csv_path=var_0, input_fn=True, output_fn=var_1
    )


@pytest.mark.xfail(strict=True)
def test_22():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    var_2 = lambda *args, **kwargs: -954
    var_3 = cli_.handle_extract_property_locations(output_fn=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_4 == 0
    cli_.build_parser()
    cli_.handle_run_automated_collection(target_csv_path={-3760})


@pytest.mark.xfail(strict=True)
def test_23():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_3 == 0
    cli_.handle_extract_property_locations(
        target_csv_path=["3", -1789.7], input_fn=var_1
    )


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = cli_.build_parser()
    var_1 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors()
    assert var_3 == 0
    var_4 = lambda *args, **kwargs: -954
    var_5 = cli_.handle_extract_property_locations(output_fn=var_4)
    assert var_5 == 0
    cli_.handle_extract_property_locations(source_csv_path=var_0)


@pytest.mark.xfail(strict=True)
def test_25():
    var_0 = cli_.handle_manage_collection_errors
    cli_.handle_manage_collection_errors(
        error_manager={"bedroom_count": 1000000.0, "ID": False},
        input_fn=var_0,
        output_fn=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_26():
    var_0 = cli_.build_parser()
    var_1 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_2 == 0
    var_3 = cli_.handle_manage_collection_errors()
    assert var_3 == 0
    var_4 = lambda *args, **kwargs: -954
    var_5 = cli_.handle_extract_property_locations(output_fn=var_4)
    assert var_5 == 0
    cli_.handle_extract_property_specifications(
        source_csv_path=b"\xdd\xc1\xda\xff\xb6\x89\x82\xc4",
        target_csv_path=None,
        input_fn=var_0,
        output_fn=var_4,
    )


@pytest.mark.xfail(strict=True)
def test_27():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_3 == 0
    var_4 = lambda *args, **kwargs: -954
    var_5 = cli_.handle_extract_property_locations(output_fn=var_4)
    assert var_5 == 0
    cli_.handle_extract_property_locations(input_fn=var_4)


@pytest.mark.xfail(strict=True)
def test_28():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    cli_.build_parser()
    var_3 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors
    cli_.handle_manage_property_data_sources(input_fn="", error_manager=var_4)


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_2 == 0
    var_3 = lambda *args, **kwargs: -954
    var_4 = cli_.handle_extract_property_locations(output_fn=var_3)
    assert var_4 == 0
    cli_.handle_manage_property_data_sources(input_fn=var_3, error_manager=var_3)


@pytest.mark.xfail(strict=True)
def test_30():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_locations()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(target_csv_path=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_7 == 0
    var_8 = lambda *args, **kwargs: -954
    var_9 = cli_.handle_extract_property_locations(output_fn=var_8)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_10 == 0
    cli_.build_parser()
    var_12 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_errors()
    assert var_13 == 0
    cli_.handle_manage_property_data_sources(
        input_fn={"edinburgh": True, "):": "P", "store_true": "("}
    )


@pytest.mark.xfail(strict=True)
def test_31():
    cli_.build_parser()
    var_1 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_prices(target_csv_path=var_8)
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_10 == 0
    var_11 = lambda *args, **kwargs: -954
    var_12 = cli_.handle_extract_property_locations(output_fn=var_11)
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_13 == 0
    var_14 = cli_.handle_manage_collection_schedule()
    assert var_14 == 0
    var_15 = lambda *args, **kwargs: -954
    var_16 = cli_.handle_extract_property_locations(output_fn=var_15)
    assert var_16 == 0
    cli_.handle_import_csv_data(target_csv_path=var_15, input_fn=10.0, output_fn=True)


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_1 == 0
    var_2 = cli_.handle_manage_collection_errors()
    assert var_2 == 0
    var_3 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_errors()
    assert var_4 == 0
    var_5 = cli_.handle_extract_property_locations()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_prices(target_csv_path=var_5)
    assert var_6 == 0
    var_7 = lambda *args, **kwargs: -954
    var_8 = cli_.handle_extract_property_locations(output_fn=var_7)
    assert var_8 == 0
    cli_.build_parser()
    var_10 = cli_.build_parser()
    var_11 = lambda *args, **kwargs: '"T?'
    var_12 = cli_.handle_import_csv_data(input_fn=var_11)
    assert var_12 == 1
    var_13 = lambda *args, **kwargs: -954
    var_14 = cli_.handle_extract_property_locations(output_fn=var_13)
    assert var_14 == 0
    var_15 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_15 == 0
    var_16 = cli_.handle_manage_collection_schedule()
    assert var_16 == 0
    var_17 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_17 == 0
    var_18 = cli_.handle_manage_collection_errors()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_locations()
    assert var_19 == 0
    cli_.handle_manage_property_data_sources(
        input_fn=var_10,
        output_fn=var_7,
        target_csv_path=var_6,
        scheduler=var_5,
        error_manager=(-298, ""),
    )


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    var_2 = lambda *args, **kwargs: -954
    var_3 = cli_.handle_extract_property_locations(output_fn=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_4 == 0
    cli_.build_parser()
    var_6 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_6 == 0
    var_7 = cli_.handle_manage_collection_errors()
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_locations()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_9 == 0
    var_10 = lambda *args, **kwargs: -954
    var_11 = cli_.handle_extract_property_locations(output_fn=var_10)
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_12 == 0
    var_13 = cli_.handle_manage_collection_schedule()
    assert var_13 == 0
    cli_.handle_run_automated_collection(
        target_csv_path=-2003, output_fn=b"zQ\xf1\xde^\xb2\xfd\x9a\x94}\xb7-\xc8R"
    )


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_0 == 0
    var_1 = cli_.handle_manage_collection_errors()
    assert var_1 == 0
    var_2 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_2 == 0
    cli_.build_parser()
    var_4 = lambda *args, **kwargs: '"T?'
    var_5 = cli_.handle_import_csv_data(input_fn=var_4)
    assert var_5 == 1
    var_6 = lambda *args, **kwargs: -954
    var_7 = cli_.handle_extract_property_locations(output_fn=var_6)
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_8 == 0
    var_9 = cli_.handle_manage_collection_schedule()
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations()
    assert var_12 == 0
    var_13 = lambda *args, **kwargs: -954
    var_14 = cli_.handle_extract_property_locations(output_fn=var_13)
    assert var_14 == 0
    cli_.build_parser()
    var_16 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_errors()
    assert var_17 == 0
    var_18 = cli_.handle_extract_property_locations()
    assert var_18 == 0
    var_19 = cli_.handle_extract_property_prices(target_csv_path=var_18)
    assert var_19 == 0
    var_20 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_20 == 0
    cli_.handle_run_automated_collection(manager=set(), input_fn="SAKl")


@pytest.mark.xfail(strict=True)
def test_35():
    cli_.build_parser()
    var_1 = lambda *args, **kwargs: '"T?'
    var_2 = cli_.handle_import_csv_data(input_fn=var_1)
    assert var_2 == 1
    var_3 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_3 == 0
    var_4 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_errors()
    assert var_5 == 0
    var_6 = cli_.handle_extract_property_locations()
    assert var_6 == 0
    var_7 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_7 == 0
    var_8 = cli_.handle_manage_collection_errors()
    assert var_8 == 0
    var_9 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_9 == 0
    var_10 = cli_.handle_extract_property_prices(output_fn=-652)
    assert var_10 == 0
    var_11 = cli_.handle_manage_collection_errors()
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_locations()
    assert var_12 == 0
    var_13 = cli_.handle_extract_property_prices(target_csv_path=var_12)
    assert var_13 == 0
    var_14 = lambda *args, **kwargs: -954
    var_15 = cli_.handle_extract_property_locations(output_fn=var_14)
    assert var_15 == 0
    var_16 = cli_.handle_extract_property_specifications(
        target_csv_path=-1097, output_fn=complex(972.54, -68.9)
    )
    assert var_16 == 0
    var_17 = cli_.handle_manage_collection_schedule()
    assert var_17 == 0
    cli_.build_parser()
    var_19 = lambda *args, **kwargs: -954
    var_20 = cli_.handle_extract_property_locations(output_fn=var_19)
    assert var_20 == 0
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = bytes
    var_1 = lambda *args, **kwargs: "Updated source 'h6h2h5"
    cli_.handle_extract_property_specifications(target_csv_path=var_0, input_fn=var_1)
