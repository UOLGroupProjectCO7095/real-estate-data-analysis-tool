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
        x = 1797626002485002600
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
    _pynguin_random.seed(1797626002485002600)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797626002485002600)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.mark.xfail(strict=True)
def test_0():
    cli_.handle_run_automated_collection()


def test_1():
    var_0 = cli_.handle_manage_collection_errors
    var_1 = cli_.handle_manage_collection_schedule(scheduler=var_0)
    assert var_1 == 0
    var_7 = cli_.handle_extract_property_specifications(target_csv_path=var_1)
    assert var_7 == 0
    var_8 = cli_.handle_extract_property_prices(
        source_csv_path=var_1,
        output_fn={
            "leicester": 1.0,
            "                  PROPERTY PRICE EXTRACTION REPORT                  ": "6.2.%d-%m-%Y.http",
            "sat": -1525.91,
        },
    )
    assert var_8 == 0


def test_2():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = cli_.handle_extract_property_specifications(target_csv_path=1690.13)
    assert var_0 == 0
    var_1 = cli_.handle_extract_property_prices(source_csv_path=None)
    assert var_1 == 0
    var_2 = object
    cli_.handle_extract_property_locations(target_csv_path=1278, input_fn=var_2)


def test_4():
    var_11 = cli_.handle_extract_property_specifications(
        input_fn=repr, output_fn=lambda *args, **kwargs: "] 6last_retried_at6261"
    )
    assert var_11 == 1
    var_12 = cli_.handle_extract_property_specifications
    var_13 = cli_.handle_extract_property_locations(
        input_fn=lambda *args, **kwargs: "^-;", output_fn=var_12
    )
    assert var_13 == 1
    var_14 = cli_.handle_manage_collection_schedule()
    assert var_14 == 0


def test_5():
    var_11 = cli_.handle_extract_property_specifications(
        input_fn=repr, output_fn=lambda *args, **kwargs: "] 6last_retried_at6261"
    )
    assert var_11 == 1


@pytest.mark.xfail(strict=True)
def test_6():
    var_11 = cli_.handle_extract_property_specifications(
        target_csv_path=('}))`(Ek+o"Drq', ">FS~5/N4H5?B}", 96),
        output_fn=lambda *args, **kwargs: "5h):",
    )
    assert var_11 == 0
    var_12 = cli_.handle_extract_property_specifications
    var_13 = cli_.handle_import_csv_data(
        input_fn=lambda *args, **kwargs: "6.2", output_fn=var_12
    )
    assert var_13 == 1
    cli_.handle_extract_property_specifications(target_csv_path=var_12, input_fn=var_12)


def test_7():
    var_11 = cli_.handle_extract_property_specifications()
    assert var_11 == 0


def test_8():
    var_9 = cli_.handle_manage_collection_schedule()
    assert var_9 == 0


def test_9():
    var_9 = cli_.handle_manage_collection_schedule(
        manager=True,
        scheduler=b"m\x1d\xc3e\xf2k\xdd\xba\x00\xe9\xfc\xbc<^\xb7\x14",
        target_csv_path=1,
    )
    assert var_9 == 0


@pytest.mark.xfail(strict=True)
def test_10():
    cli_.handle_manage_collection_errors(error_manager=[], input_fn=bytes)


def test_11():
    var_48 = cli_.handle_manage_collection_errors(
        manager={
            "Missing required schedule field(s): ": 1085.02,
            "\n  1. Display schedules & next scheduled collection time\n  2. Set a new collection schedule (dates & time)\n  3. Start due scheduled collection(s) now\n  4. Run a specific schedule immediately\n  5. Remove a collection schedule\n  6. Return to main menu\n": True,
            "Metadata:    ": 1448.98,
        }
    )
    assert var_48 == 0


def test_12():
    cli_.build_parser()


def test_13():
    var_5 = cli_.handle_import_csv_data(output_fn=())
    assert var_5 == 0


def test_14():
    var_0 = cli_.handle_extract_property_locations(source_csv_path="|d}'")
    assert var_0 == 0


@pytest.mark.xfail(strict=True)
def test_15():
    cli_.build_parser()
    var_9 = cli_.handle_manage_property_data_sources()
    assert var_9 == 0
    var_14 = lambda *args, **kwargs: "j7B]Z;*FEHVOm-_"
    var_15 = cli_.handle_extract_property_specifications(
        input_fn=var_14, output_fn=var_14
    )
    assert var_15 == 1
    var_13 = cli_.handle_extract_property_locations()
    assert var_13 == 0
    var_11 = cli_.handle_manage_collection_errors(error_manager=set())
    assert var_11 == 0
    cli_.handle_run_automated_collection(output_fn=b"L\xb8\xb2\x98t\x0c")


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = cli_.handle_extract_property_specifications()
    assert var_0 == 0
    var_13 = cli_.handle_extract_property_specifications
    cli_.handle_manage_property_data_sources(manager=var_13, input_fn=var_13)


@pytest.mark.xfail(strict=True)
def test_17():
    cli_.build_parser()
    var_35 = cli_.build_parser()
    var_36 = cli_.handle_manage_collection_errors(manager=var_35)
    assert var_36 == 0
    var_38 = cli_.handle_manage_collection_errors(
        error_manager=[False, 'n\r\rwc\x0b6E>"WIoXEM']
    )
    assert var_38 == 0
    var_57 = str
    cli_.handle_manage_property_data_sources(
        manager=var_35,
        output_fn=var_57,
        target_csv_path=var_36,
        scheduler=var_57,
        error_manager=b"~]\xdedc}0\x95\xdbA\x8f\xa4v\xe0b\xdc",
    )


@pytest.mark.xfail(strict=True)
def test_18():
    cli_.handle_manage_collection_schedule(manager=".5/(I", input_fn=int)


@pytest.mark.xfail(strict=True)
def test_19():
    cli_.handle_run_automated_collection(
        manager=complex(-2290.4788094, -2104.1437642), input_fn=hash
    )


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = cli_.handle_manage_collection_errors
    var_1 = cli_.handle_manage_collection_schedule(scheduler=var_0)
    assert var_1 == 0
    var_7 = cli_.handle_extract_property_specifications(target_csv_path=var_1)
    assert var_7 == 0
    cli_.handle_extract_property_prices(
        input_fn=var_0, output_fn=cli_.handle_extract_property_locations
    )


@pytest.mark.xfail(strict=True)
def test_21():
    cli_.handle_import_csv_data(target_csv_path={1581}, input_fn=float)


@pytest.mark.xfail(strict=True)
def test_22():
    var_11 = cli_.handle_extract_property_specifications()
    assert var_11 == 0
    var_12 = repr
    var_13 = cli_.handle_extract_property_prices(input_fn=var_12)
    assert var_13 == 1
    cli_.handle_run_automated_collection(manager=var_13)


@pytest.mark.xfail(strict=True)
def test_23():
    var_11 = cli_.handle_extract_property_specifications(
        input_fn=repr, output_fn=lambda *args, **kwargs: "] 6last_retried_at6261"
    )
    assert var_11 == 1
    var_12 = cli_.handle_extract_property_specifications
    var_13 = cli_.handle_import_csv_data(target_csv_path=var_12, input_fn=var_12)
    assert var_13 == 1
    var_14 = cli_.handle_extract_property_specifications(
        target_csv_path=var_11, output_fn=var_12
    )
    assert var_14 == 0
    cli_.handle_run_automated_collection(manager=var_13, target_csv_path=[])
