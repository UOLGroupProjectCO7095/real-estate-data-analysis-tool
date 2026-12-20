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
        x = 1797629053892818600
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
    _pynguin_random.seed(1797629053892818600)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797629053892818600)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.mark.xfail(strict=True)
def test_0():
    var_0 = cli_.handle_manage_collection_schedule(scheduler=194)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    cli_.handle_import_csv_data(input_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_1():
    cli_.handle_manage_collection_schedule(
        manager={"Invalid file type '": "R]S;\r*G6f", "glasgow": 50.0},
        scheduler=[],
        input_fn=cli_.handle_import_csv_data,
    )


@pytest.mark.xfail(strict=True)
def test_2():
    cli_.handle_run_automated_collection()


@pytest.mark.xfail(strict=True)
def test_3():
    cli_.handle_manage_collection_schedule(
        input_fn=cli_.handle_extract_property_prices,
        output_fn=cli_.handle_view_collection_history,
    )


@pytest.mark.xfail(strict=True)
def test_4():
    var_7 = cli_.handle_manage_collection_errors(error_manager=False)
    assert var_7 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_8 = cli_.handle_view_collection_history()
    assert var_8 == 0
    cli_.handle_extract_property_locations(
        source_csv_path=2305, target_csv_path=complex(-71.448792, 1775.627)
    )


def test_5():
    var_0 = cli_.handle_manage_collection_schedule(scheduler=False)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_11 = cli_.handle_extract_property_locations(
        output_fn=complex(-3322.7412197, 1715.7)
    )
    assert var_11 == 0
    var_12 = cli_.handle_manage_property_data_sources()
    assert var_12 == 0


@pytest.mark.xfail(strict=True)
def test_6():
    var_0 = cli_.handle_manage_collection_schedule()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    cli_.handle_extract_property_specifications(source_csv_path=complex(221.0, 846.2))


def test_7():
    var_0 = cli_.handle_extract_property_specifications(output_fn=())
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0


def test_8():
    var_0 = cli_.handle_manage_collection_schedule(scheduler=194)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )


def test_9():
    var_0 = cli_.handle_manage_collection_schedule(
        manager=set(),
        target_csv_path="-YF'n9",
        output_fn=lambda *args, **kwargs: [10.0, 1146],
    )
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )


@pytest.mark.xfail(strict=True)
def test_10():
    cli_.handle_manage_collection_schedule(input_fn=b"f")


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path={"monthly_rent": 1864, "": -237}
    )
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_1 = cli_.handle_manage_collection_schedule()
    assert var_1 == 0
    var_2 = lambda *args, **kwargs: [True, 667]
    cli_.handle_manage_collection_errors(
        manager=var_2, target_csv_path=var_2, input_fn=var_2
    )


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = cli_.handle_extract_property_prices(
        output_fn=lambda *args, **kwargs: ["Timestamp (ISO)      : "]
    )
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_1 = cli_.handle_manage_collection_schedule()
    assert var_1 == 0
    var_2 = lambda *args, **kwargs: [True, 667]
    var_3 = cli_.handle_manage_collection_errors(output_fn=var_2)
    assert var_3 == 0
    cli_.handle_manage_property_data_sources(
        target_csv_path=var_3, scheduler=var_2, history_manager=var_2
    )


@pytest.mark.xfail(strict=True)
def test_13():
    cli_.handle_view_collection_history(
        history_manager=b"\xba\xc5(C\xca\x13", input_fn=True
    )


@pytest.mark.xfail(strict=True)
def test_14():
    var_0 = cli_.handle_extract_property_specifications(output_fn=())
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_1 = cli_.handle_view_collection_history
    var_2 = lambda *args, **kwargs: []
    cli_.handle_manage_property_data_sources(
        manager=True,
        input_fn=var_1,
        output_fn=var_2,
        target_csv_path=complex(926.37, 1038.3790389),
        history_manager=var_1,
    )


def test_15():
    var_4 = cli_.handle_manage_property_data_sources()
    assert var_4 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )


def test_16():
    var_0 = cli_.handle_extract_property_specifications(output_fn=())
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_5 = cli_.build_parser()
    var_6 = lambda *args, **kwargs: 151
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_7 = cli_.handle_manage_property_data_sources(
        scheduler=var_5, error_manager=var_6, history_manager=var_6
    )
    assert var_7 == 0


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = cli_.handle_extract_property_specifications(output_fn=())
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    cli_.handle_manage_property_data_sources(
        target_csv_path=b"\xb8nl\x13\xe1\nb\x0e\xdf\x0e+J\xd2\x81S\x10\x8a",
        scheduler="meZ",
        history_manager=var_0,
    )


def test_18():
    cli_.build_parser()


@pytest.mark.xfail(strict=True)
def test_19():
    cli_.build_parser()
    cli_.handle_extract_property_prices(input_fn=dict)


def test_20():
    var_0 = cli_.handle_manage_collection_schedule(
        manager=("FnNQIa^re)96.$:J\\", -2876.4, True),
        scheduler=True,
        target_csv_path={-962, 807, 79.92},
    )
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )


def test_21():
    var_0 = cli_.handle_manage_collection_schedule(scheduler=194)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_8 = lambda *args, **kwargs: -1
    var_9 = cli_.handle_import_csv_data(input_fn=var_8)
    assert var_9 == 1


@pytest.mark.xfail(strict=True)
def test_22():
    var_0 = cli_.handle_manage_collection_schedule(scheduler=194)
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_8 = lambda *args, **kwargs: -1
    var_9 = cli_.handle_import_csv_data(input_fn=var_8)
    assert var_9 == 1
    cli_.handle_extract_property_locations(target_csv_path=var_9, input_fn=var_8)


@pytest.mark.xfail(strict=True)
def test_23():
    var_0 = cli_.handle_extract_property_locations()
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    var_33 = cli_.handle_manage_property_data_sources()
    assert var_33 == 0
    var_1 = cli_.handle_extract_property_locations()
    assert var_1 == 0
    var_2 = set
    var_3 = cli_.handle_import_csv_data(output_fn=var_2)
    assert var_3 == 0
    var_4 = cli_.handle_manage_collection_schedule(
        manager={"Collection timed out while waiting for '": 104, "--no-components": 2},
        target_csv_path=b"\x00?r\x9e,_\xf9@\xc2x@\xdc",
        output_fn=var_2,
    )
    assert var_4 == 0
    var_5 = cli_.handle_manage_collection_schedule()
    assert var_5 == 0
    var_6 = cli_.handle_manage_property_data_sources(manager=var_0, scheduler=var_0)
    assert var_6 == 0
    cli_.build_parser()
    cli_.handle_extract_property_specifications(input_fn=var_2)


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = cli_.handle_manage_collection_schedule(
        manager=set(),
        target_csv_path="-YF'n9",
        output_fn=lambda *args, **kwargs: [10.0, 1146],
    )
    assert var_0 == 0
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    cli_.handle_run_automated_collection(history_manager="5,#Ao=B7:~;p-*")


@pytest.mark.xfail(strict=True)
def test_25():
    var_0 = object
    assert cli_.VALID_ACTIVITY_TYPES == frozenset(
        {"error_retry", "csv_import", "automated_collection", "scheduled_collection"}
    )
    cli_.handle_run_automated_collection(
        manager={
            ".properties_": False,
            "Glasgow": 1969.34,
            "Extract and report locations without writing changes to CSV.": 1572,
        },
        target_csv_path=-3620.47,
        input_fn=var_0,
    )
