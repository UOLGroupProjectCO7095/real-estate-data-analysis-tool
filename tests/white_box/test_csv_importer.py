# ==============================================================================
# File: test/white_box/test_csv_importer.py
# Purpose: Pynguin white-box branch-coverage tests (--algorithm DYNAMOSA) for src/csv_importer.py.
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
        x = 42
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import InvalidCsvFileError
import sys
import src.csv_importer

csv_importer_ = sys.modules["src.csv_importer"]


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(42)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(42)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.validate_csv_upload(file_path=[162])


@pytest.mark.xfail(strict=True)
def test_1():
    csv_importer_.import_csv_file(
        file_path="$\x0bh", target_csv_path=None, persist=None
    )


def test_2():
    csv_importer_.check_required_columns(fieldnames="E0jN/AL1J%q", required_columns=[])


@pytest.mark.xfail(strict=True)
def test_3():
    csv_importer_.format_imported_records_table(records=2809.95)


def test_4():
    var_59 = csv_importer_.format_imported_records_table(records=[])
    assert var_59 == "No property records found in CSV file."


@pytest.mark.xfail(strict=True)
def test_5():
    csv_importer_.format_imported_records_table(records=[602.34])


def test_6():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames=[])


def test_7():
    var_54 = ";D<s2!_|z"
    csv_importer_.check_required_columns(fieldnames=var_54, required_columns=var_54)


def test_8():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.check_required_columns(fieldnames="OTz)8a4G8\x0bl+>~h`Xiy")


def test_9():
    with pytest.raises(InvalidCsvFileError):
        csv_importer_.read_properties_from_csv(file_path="")
