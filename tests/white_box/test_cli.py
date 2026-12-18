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
        x = 1797622209445733100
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
    _pynguin_random.seed(1797622209445733100)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797622209445733100)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_1 = cli_.handle_import_csv_data()
    assert var_1 == 0


@pytest.mark.xfail(strict=True)
def test_1():
    cli_.handle_run_automated_collection()


def test_2():
    var_0 = cli_.handle_extract_property_prices(
        target_csv_path={"~", "en suitem(?<![A-Za-z])", -3426.32}
    )
    assert var_0 == 0


@pytest.mark.xfail(strict=True)
def test_3():
    cli_.handle_extract_property_locations(source_csv_path=set())


@pytest.mark.xfail(strict=True)
def test_4():
    var_0 = lambda *args, **kwargs: "u2"
    var_1 = cli_.handle_extract_property_specifications(input_fn=var_0, output_fn=var_0)
    assert var_1 == 1
    cli_.handle_extract_property_specifications(source_csv_path=var_1)


def test_5():
    var_1 = cli_.handle_import_csv_data(input_fn=lambda *args, **kwargs: "  25")
    assert var_1 == 1
    var_5 = bool
    var_6 = cli_.handle_extract_property_specifications(output_fn=var_5)
    assert var_6 == 0


def test_6():
    var_2 = lambda *args, **kwargs: "Pb\tz.`\x0bV~y"
    var_3 = cli_.handle_extract_property_specifications(input_fn=var_2)
    assert var_3 == 1


@pytest.mark.xfail(strict=True)
def test_7():
    cli_.handle_extract_property_specifications(
        input_fn=complex(-466.9691064, -645.289378)
    )


def test_8():
    var_4 = cli_.handle_manage_collection_schedule()
    assert var_4 == 0


def test_9():
    var_4 = cli_.handle_manage_collection_schedule(
        scheduler=[-1726.61], target_csv_path={True, 1068.29, -202}
    )
    assert var_4 == 0


@pytest.mark.xfail(strict=True)
def test_10():
    cli_.handle_manage_collection_schedule(
        input_fn=cli_.handle_extract_property_locations
    )


def test_11():
    var_1 = cli_.handle_manage_property_data_sources(manager=None)
    assert var_1 == 0


@pytest.mark.xfail(strict=True)
def test_12():
    cli_.handle_manage_property_data_sources(input_fn=b"\xa18\t\xbd8", scheduler=2)


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = lambda *args, **kwargs: "\x0bZLP\nKJ\n\x0cg!X"
    var_1 = cli_.handle_import_csv_data(output_fn=var_0)
    assert var_1 == 0
    cli_.handle_manage_property_data_sources(
        manager=var_1, output_fn=var_0, target_csv_path=var_0, scheduler=True
    )


@pytest.mark.xfail(strict=True)
def test_14():
    var_1 = cli_.handle_import_csv_data(input_fn=hash, output_fn=repr)
    assert var_1 == 1
    cli_.handle_import_csv_data(input_fn=var_1)


@pytest.mark.xfail(strict=True)
def test_15():
    cli_.handle_extract_property_prices(input_fn=cli_.handle_extract_property_prices)


@pytest.mark.xfail(strict=True)
def test_16():
    cli_.handle_extract_property_locations(input_fn=tuple)


@pytest.mark.xfail(strict=True)
def test_17():
    var_1 = cli_.handle_manage_collection_schedule
    cli_.handle_extract_property_locations(input_fn=var_1)


def test_18():
    cli_.build_parser()


def test_19():
    var_1 = cli_.handle_import_csv_data(
        input_fn=lambda *args, **kwargs: "~A}a\tkl\x0b12m,t"
    )
    assert var_1 == 1


@pytest.mark.xfail(strict=True)
def test_20():
    cli_.build_parser()
    var_5 = cli_.handle_import_csv_data(
        target_csv_path="success", input_fn=cli_.handle_manage_property_data_sources
    )
    assert var_5 == 1
    cli_.handle_extract_property_specifications(input_fn=abs, output_fn=set)


@pytest.mark.xfail(strict=True)
def test_21():
    cli_.handle_run_automated_collection(
        manager=complex(-3183.21036, 508.458672), input_fn=lambda *args, **kwargs: "56"
    )


def test_22():
    var_0 = cli_.handle_extract_property_prices(
        source_csv_path=b" @\xf7\x1aTd", input_fn=lambda *args, **kwargs: "3"
    )
    assert var_0 == 1


@pytest.mark.xfail(strict=True)
def test_23():
    var_2 = cli_.handle_extract_property_prices(
        input_fn=lambda *args, **kwargs: 'W<p\x0bF""uR-h\x0bZ$$4@\t'
    )
    assert var_2 == 1
    cli_.handle_extract_property_locations(
        target_csv_path=var_2,
        input_fn=lambda *args, **kwargs: 'AbX[VC-w"C/',
        output_fn=lambda *args, **kwargs: [],
    )


@pytest.mark.xfail(strict=True)
def test_24():
    var_1 = cli_.handle_import_csv_data(
        input_fn=lambda *args, **kwargs: "~A}a\tkl\x0b12m,t"
    )
    assert var_1 == 1
    var_2 = lambda *args, **kwargs: ";:t.m7.9u\tjSKyR8c^b"
    cli_.handle_extract_property_specifications(target_csv_path=var_1, input_fn=var_2)


@pytest.mark.xfail(strict=True)
def test_25():
    cli_.handle_extract_property_prices(target_csv_path=3488, input_fn=str)
