# ==============================================================================
# File: test/black_box/test_collection_history.py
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
        x = 1797629016483617100
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import CollectionHistoryError
import sys
import src.collection_history

collection_history_ = sys.modules["src.collection_history"]
from src.collection_history import CollectionResult, CsvImportResult, RetryOutcome


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1797629016483617100)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797629016483617100)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."


def test_1():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )


def test_2():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."


def test_3():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."


def test_4():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_4 == "No collection history records found."


def test_5():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=False)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.CollectionHistoryManager(repository=-577.98)
    assert isinstance(var_16, collection_history_.CollectionHistoryManager)
    assert var_16.repository == pytest.approx(-577.98, abs=0.01, rel=0.01)


def test_6():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)


def test_7():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=False)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_14, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_14.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_14.get_summary_stats()


def test_8():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=False)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = collection_history_.format_collection_history_report(entries=set())
    assert (
        var_16
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )


def test_9():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=False)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.format_collection_history_table(entries=None)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_4.save_all(entries=var_9)


def test_10():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_report(entries=var_1)
    assert (
        var_2
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )


def test_11():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_report(entries=var_9)
    assert (
        var_10
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_11 = collection_history_.format_collection_history_table(entries=False)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=None)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_25, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_25.repository, collection_history_.JsonCollectionHistoryRepository
    )


def test_12():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=False)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_report(entries=var_17)
    assert (
        var_18
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_19 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_19 == "No collection history records found."


def test_13():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    collection_history_.format_collection_history_table(entries=var_1)
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)


def test_14():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_8, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_8.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_8.get_summary_stats()


def test_15():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_report(entries=var_4)
    assert (
        var_5
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = collection_history_.format_collection_history_table(entries=False)
    assert var_11 == "No collection history records found."
    var_3.load_all()


def test_16():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=False)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=False)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_13, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_13.repository, collection_history_.JsonCollectionHistoryRepository
    )


def test_17():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.format_collection_history_table(entries=None)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = var_22.load_all()
    var_24 = collection_history_.format_collection_history_table(entries=var_23)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=None)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_26, collection_history_.JsonCollectionHistoryRepository)
    var_27 = var_26.load_all()
    var_28 = collection_history_.format_collection_history_report(entries=var_27)
    assert (
        var_28
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_29 = collection_history_.format_collection_history_report(entries=var_20)
    assert (
        var_29
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )


def test_18():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_0.load_all()


def test_19():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_report(entries=var_4)
    assert (
        var_5
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_6 = collection_history_.format_collection_history_table(entries=False)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_15.load_all()
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_25, collection_history_.JsonCollectionHistoryRepository)
    var_26 = var_25.load_all()
    var_27 = collection_history_.format_collection_history_table(entries=var_26)
    assert var_27 == "No collection history records found."
    var_28 = collection_history_.format_collection_history_table(entries=None)
    assert var_28 == "No collection history records found."
    var_29 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_29, collection_history_.JsonCollectionHistoryRepository)
    var_30 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_30, collection_history_.JsonCollectionHistoryRepository)
    var_31 = var_30.load_all()
    var_32 = collection_history_.format_collection_history_table(entries=var_31)
    assert var_32 == "No collection history records found."
    var_33 = collection_history_.format_collection_history_table(entries=None)
    assert var_33 == "No collection history records found."
    var_34 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_34, collection_history_.JsonCollectionHistoryRepository)


def test_20():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.format_collection_history_table(entries=False)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_report(entries=var_16)
    assert (
        var_18
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )


def test_21():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_1.load_all()
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=False)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_14, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_14.repository, collection_history_.JsonCollectionHistoryRepository
    )


def test_22():
    var_0 = collection_history_.format_collection_history_table(entries=None)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )


def test_23():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_report(entries=var_4)
    assert (
        var_5
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_6 = collection_history_.format_collection_history_table(entries=False)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_7.load_all()
    var_3.save_all(entries=var_1)


def test_24():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_report(entries=var_13)
    assert (
        var_14
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_15 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    var_20 = collection_history_.format_collection_history_table(entries=var_19)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.format_collection_history_table(entries=None)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=False)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_23, collection_history_.JsonCollectionHistoryRepository)
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=False)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_26, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_26.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_26.get_summary_stats()


def test_25():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.get_summary_stats()


def test_26():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)


def test_27():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_8, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_8.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_8.get_summary_stats()
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_11.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=False)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=None)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = var_20.load_all()
    var_22 = collection_history_.format_collection_history_table(entries=var_21)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=None)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_0.load_all()


def test_28():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_3, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_3.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_4 = var_3.clear_history()
    assert var_4 == 0


def test_29():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    collection_history_.format_collection_history_table(entries=var_2)
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    collection_history_.format_collection_history_table(entries=var_2)
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    collection_history_.format_collection_history_table(entries=var_7)
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=False)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    collection_history_.format_collection_history_table(entries=var_13)
    var_15 = collection_history_.format_collection_history_table(entries=None)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = collection_history_.format_collection_history_table(entries=None)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    collection_history_.format_collection_history_table(entries=var_19)
    var_21 = collection_history_.format_collection_history_table(entries=None)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_22, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_22.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_22.get_summary_stats()
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = var_24.load_all()
    collection_history_.format_collection_history_table(entries=var_25)
    var_27 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_27, collection_history_.JsonCollectionHistoryRepository)
    var_28 = var_27.load_all()
    collection_history_.format_collection_history_table(entries=var_28)
    var_27.load_all()
    var_31 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_31, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_31.repository, collection_history_.JsonCollectionHistoryRepository
    )


def test_30():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_8, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_8.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_8.get_summary_stats()
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=None)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=None)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = var_20.load_all()
    var_22 = collection_history_.format_collection_history_table(entries=var_21)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_23, collection_history_.JsonCollectionHistoryRepository)
    var_24 = var_23.load_all()
    var_25 = collection_history_.format_collection_history_report(entries=var_24)
    assert (
        var_25
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_3.load_all()


def test_31():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_4.load_all()


def test_32():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_0.load_all()
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = collection_history_.format_collection_history_table(entries=False)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_report(entries=var_17)
    assert (
        var_18
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_0.load_all()


def test_33():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_3, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_3.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_4 = var_3.clear_history()
    assert var_4 == 0
    var_5 = collection_history_.format_collection_history_table(entries=False)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=False)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.CollectionHistoryManager(repository=var_0)
    assert isinstance(var_13, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_13.repository, collection_history_.JsonCollectionHistoryRepository
    )


def test_34():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_report(entries=var_1)
    assert (
        var_2
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_3.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=False)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=None)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_16, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_16.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_16.get_summary_stats()
    var_18 = var_16.clear_history()
    assert var_18 == 0


def test_35():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=False)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_17, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_17.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_18 = var_17.clear_history()
    assert var_18 == 0
    var_19 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_19, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_19.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_19.get_summary_stats()
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_26, collection_history_.JsonCollectionHistoryRepository)
    var_27 = var_26.load_all()
    var_28 = collection_history_.format_collection_history_report(entries=var_27)
    assert (
        var_28
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_29 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_29, collection_history_.JsonCollectionHistoryRepository)
    var_30 = var_29.load_all()
    var_31 = collection_history_.format_collection_history_table(entries=var_30)
    assert var_31 == "No collection history records found."
    var_29.load_all()
    var_33 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_33, collection_history_.JsonCollectionHistoryRepository)
    var_34 = var_33.load_all()
    var_35 = collection_history_.format_collection_history_table(entries=var_34)
    assert var_35 == "No collection history records found."
    var_36 = collection_history_.format_collection_history_table(entries=False)
    assert var_36 == "No collection history records found."
    var_37 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_37, collection_history_.JsonCollectionHistoryRepository)


def test_36():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.get_summary_stats()
    var_2 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_2, collection_history_.JsonCollectionHistoryRepository)
    var_3 = var_2.load_all()
    var_4 = collection_history_.format_collection_history_table(entries=var_3)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.format_collection_history_table(entries=None)
    assert var_5 == "No collection history records found."
    var_6 = var_0.clear_history()
    assert var_6 == 0


def test_37():
    var_0 = collection_history_.format_collection_history_table(entries=None)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_1.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=False)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_17, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_17.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_18 = var_17.clear_history()
    assert var_18 == 0
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_25, collection_history_.JsonCollectionHistoryRepository)
    var_26 = var_25.load_all()
    var_27 = collection_history_.format_collection_history_table(entries=var_26)
    assert var_27 == "No collection history records found."
    var_28 = collection_history_.format_collection_history_table(entries=None)
    assert var_28 == "No collection history records found."
    var_29 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_29, collection_history_.JsonCollectionHistoryRepository)
    var_1.load_all()


def test_38():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_5.load_all()
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_report(entries=var_10)
    assert (
        var_11
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_12 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_12, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_12.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_12.get_summary_stats()
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.format_collection_history_table(entries=None)
    assert var_17 == "No collection history records found."
    var_18 = var_12.clear_history()
    assert var_18 == 0
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_23, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_23.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_23.get_summary_stats()
    var_25 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_25, collection_history_.JsonCollectionHistoryRepository)
    var_26 = var_25.load_all()
    var_27 = collection_history_.format_collection_history_table(entries=var_26)
    assert var_27 == "No collection history records found."
    var_28 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_28, collection_history_.JsonCollectionHistoryRepository)
    var_29 = var_28.load_all()
    var_30 = collection_history_.format_collection_history_table(entries=var_29)
    assert var_30 == "No collection history records found."
    var_31 = collection_history_.format_collection_history_table(entries=None)
    assert var_31 == "No collection history records found."
    var_32 = collection_history_.format_collection_history_table(entries=var_29)
    assert var_32 == "No collection history records found."
    var_33 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_33, collection_history_.JsonCollectionHistoryRepository)
    var_34 = var_33.load_all()
    var_35 = collection_history_.format_collection_history_table(entries=var_34)
    assert var_35 == "No collection history records found."
    var_36 = collection_history_.format_collection_history_table(entries=None)
    assert var_36 == "No collection history records found."
    var_37 = collection_history_.format_collection_history_table(entries=False)
    assert var_37 == "No collection history records found."
    var_38 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_38, collection_history_.JsonCollectionHistoryRepository)
    var_39 = var_12.clear_history()
    assert var_39 == 0


def test_39():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_3, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_3.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_3.get_summary_stats()
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_5.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_14, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_14.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_14.get_summary_stats()
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=None)
    assert var_19 == "No collection history records found."
    var_20 = var_14.clear_history()
    assert var_20 == 0
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=False)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_26, collection_history_.JsonCollectionHistoryRepository)
    var_27 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_27, collection_history_.JsonCollectionHistoryRepository)


def test_40():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_8, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_8.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_9 = var_8.clear_history()
    assert var_9 == 0
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=None)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_19, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_19.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_19.get_summary_stats()
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_25 = var_19.clear_history()
    assert var_25 == 0
    var_26 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_26, collection_history_.JsonCollectionHistoryRepository)
    var_27 = var_26.load_all()
    var_28 = collection_history_.format_collection_history_table(entries=var_27)
    assert var_28 == "No collection history records found."
    var_26.load_all()
    var_30 = collection_history_.format_collection_history_table(entries=False)
    assert var_30 == "No collection history records found."
    var_31 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_31, collection_history_.JsonCollectionHistoryRepository)
    var_32 = var_31.load_all()
    var_33 = collection_history_.format_collection_history_table(entries=var_32)
    assert var_33 == "No collection history records found."
    var_34 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_34, collection_history_.JsonCollectionHistoryRepository)
    var_35 = var_34.load_all()
    var_36 = collection_history_.format_collection_history_table(entries=var_35)
    assert var_36 == "No collection history records found."
    var_37 = collection_history_.format_collection_history_table(entries=None)
    assert var_37 == "No collection history records found."
    var_38 = collection_history_.format_collection_history_table(entries=False)
    assert var_38 == "No collection history records found."
    var_39 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_39, collection_history_.JsonCollectionHistoryRepository)
    var_40 = collection_history_.format_collection_history_table(entries=None)
    assert var_40 == "No collection history records found."
    var_41 = var_19.list_history()
    var_39.save_all(entries=var_41)


def test_41():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_1.load_all()


def test_42():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_1.load_all()
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=False)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_report(entries=var_13)
    assert (
        var_14
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_15.load_all()
    var_19 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_22, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_22.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_23 = var_22.clear_history()
    assert var_23 == 0
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = var_24.load_all()
    var_26 = collection_history_.format_collection_history_table(entries=var_25)
    assert var_26 == "No collection history records found."
    var_27 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_27, collection_history_.JsonCollectionHistoryRepository)
    var_28 = var_27.load_all()
    var_29 = collection_history_.format_collection_history_table(entries=var_28)
    assert var_29 == "No collection history records found."
    var_30 = collection_history_.format_collection_history_table(entries=None)
    assert var_30 == "No collection history records found."
    var_1.load_all()


def test_43():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)


def test_44():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_0.load_all()
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_8 == "No collection history records found."
    var_4.load_all()


def test_45():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.get_summary_stats()
    var_2 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_2, collection_history_.JsonCollectionHistoryRepository)
    var_3 = var_2.load_all()
    var_4 = collection_history_.format_collection_history_table(entries=var_3)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.format_collection_history_table(entries=None)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=False)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_11.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_17, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_17.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_17.get_summary_stats()
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = var_17.clear_history()
    assert var_23 == 0
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = var_24.load_all()
    var_26 = collection_history_.format_collection_history_report(entries=var_25)
    assert (
        var_26
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_27 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_27, collection_history_.JsonCollectionHistoryRepository)
    var_28 = var_27.load_all()
    var_29 = collection_history_.format_collection_history_table(entries=var_28)
    assert var_29 == "No collection history records found."
    var_30 = collection_history_.format_collection_history_table(entries=None)
    assert var_30 == "No collection history records found."
    var_31 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_31, collection_history_.JsonCollectionHistoryRepository)
    var_32 = var_31.load_all()
    var_33 = collection_history_.format_collection_history_table(entries=var_32)
    assert var_33 == "No collection history records found."
    var_34 = collection_history_.format_collection_history_table(entries=None)
    assert var_34 == "No collection history records found."
    var_35 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_35, collection_history_.JsonCollectionHistoryRepository)
    var_36 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_36, collection_history_.JsonCollectionHistoryRepository)
    var_37 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_37, collection_history_.JsonCollectionHistoryRepository)
    var_38 = var_37.load_all()
    var_39 = collection_history_.format_collection_history_table(entries=var_38)
    assert var_39 == "No collection history records found."
    var_40 = collection_history_.format_collection_history_table(entries=None)
    assert var_40 == "No collection history records found."
    var_41 = collection_history_.format_collection_history_table(entries=False)
    assert var_41 == "No collection history records found."
    var_42 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_42, collection_history_.JsonCollectionHistoryRepository)
    var_43 = var_0.clear_history()
    assert var_43 == 0


def test_46():
    var_0 = collection_history_.format_collection_history_table(entries=None)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_4, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_4.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_5 = var_4.clear_history()
    assert var_5 == 0
    var_6 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_6, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_6.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_6.get_summary_stats()
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_12 = var_6.clear_history()
    assert var_12 == 0
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    var_20 = collection_history_.format_collection_history_table(entries=var_19)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.format_collection_history_table(entries=None)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = var_24.load_all()
    var_26 = collection_history_.format_collection_history_table(entries=var_25)
    assert var_26 == "No collection history records found."
    var_27 = collection_history_.format_collection_history_table(entries=None)
    assert var_27 == "No collection history records found."
    var_28 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_28, collection_history_.JsonCollectionHistoryRepository)
    var_29 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_29, collection_history_.JsonCollectionHistoryRepository)
    var_30 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_30, collection_history_.JsonCollectionHistoryRepository)
    var_31 = var_30.load_all()
    var_32 = collection_history_.format_collection_history_table(entries=var_31)
    assert var_32 == "No collection history records found."
    var_33 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_33, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_33.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_33.get_summary_stats()
    var_35 = collection_history_.format_collection_history_table(entries=False)
    assert var_35 == "No collection history records found."
    var_36 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_36, collection_history_.JsonCollectionHistoryRepository)
    var_37 = var_36.load_all()
    var_38 = collection_history_.format_collection_history_table(entries=var_37)
    assert var_38 == "No collection history records found."
    var_39 = collection_history_.format_collection_history_table(entries=None)
    assert var_39 == "No collection history records found."
    var_36.load_all()
    var_30.load_all()


def test_47():
    var_0 = collection_history_.format_collection_history_table(entries=None)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_1, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_1.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_1.get_summary_stats()
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = var_1.clear_history()
    assert var_7 == 0
    var_3.save_all(entries=var_4)


def test_48():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_6.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_11, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_11.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_11.get_summary_stats()
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_17 = var_11.clear_history()
    assert var_17 == 0
    var_13.save_all(entries=var_14)
    var_19 = 1581
    assert var_19 == 1581
    var_20 = 396
    assert var_20 == 396
    var_21 = collection_history_.CsvImportResult(
        source_path=var_15,
        target_path=var_8,
        records_read=var_19,
        records_imported=var_20,
        records=var_7,
    )
    assert var_21 == CsvImportResult(
        source_path="No collection history records found.",
        target_path="No collection history records found.",
        records_read=1581,
        records_imported=396,
        records=[],
    )
    var_11.record_csv_import(import_result=var_21)
    assert collection_history_.CollectionHistoryEntry.total_extracted == 0
    assert collection_history_.CollectionHistoryEntry.duplicates_skipped == 0
    assert collection_history_.CollectionHistoryEntry.records_persisted == 0
    assert collection_history_.CollectionHistoryEntry.sources_evaluated == 0
    assert collection_history_.CollectionHistoryEntry.sources_succeeded == 0
    assert collection_history_.CollectionHistoryEntry.sources_failed == 0
    assert collection_history_.CollectionHistoryEntry.target_csv_path == ""
    assert collection_history_.CollectionHistoryEntry.status == "success"
    assert collection_history_.CollectionHistoryEntry.notes == ""


def test_49():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.get_summary_stats()
    var_2 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_2, collection_history_.JsonCollectionHistoryRepository)
    var_3 = var_2.load_all()
    collection_history_.format_collection_history_table(entries=var_3)
    var_5 = collection_history_.format_collection_history_table(entries=None)
    assert var_5 == "No collection history records found."
    var_0.clear_history()
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_report(entries=var_15)
    assert (
        var_16
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=None)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_23, collection_history_.JsonCollectionHistoryRepository)
    var_24 = var_23.load_all()
    var_25 = collection_history_.format_collection_history_table(entries=var_24)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_26, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_26.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_27 = var_26.clear_history()
    assert var_27 == 0
    var_28 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_28, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_28.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_28.get_summary_stats()
    var_30 = collection_history_.format_collection_history_table(entries=False)
    assert var_30 == "No collection history records found."
    var_31 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_31, collection_history_.JsonCollectionHistoryRepository)
    var_32 = var_31.load_all()
    var_33 = collection_history_.format_collection_history_table(entries=var_32)
    assert var_33 == "No collection history records found."
    var_34 = collection_history_.format_collection_history_table(entries=None)
    assert var_34 == "No collection history records found."
    var_31.load_all()
    var_36 = var_26.clear_history()
    assert var_36 == 0


def test_50():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=False)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_4.save_all(entries=var_5)


def test_51():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_0.load_all()
    var_4 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=False)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_17, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_17.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_18 = var_17.clear_history()
    assert var_18 == 0
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_report(entries=var_20)
    assert (
        var_21
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = var_22.load_all()
    var_24 = collection_history_.format_collection_history_table(entries=var_23)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=None)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.format_collection_history_table(entries=var_23)
    assert var_26 == "No collection history records found."
    var_27 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_27, collection_history_.JsonCollectionHistoryRepository)
    var_28 = var_27.load_all()
    var_29 = collection_history_.format_collection_history_table(entries=var_28)
    assert var_29 == "No collection history records found."
    var_30 = collection_history_.format_collection_history_table(entries=None)
    assert var_30 == "No collection history records found."
    var_31 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_31, collection_history_.JsonCollectionHistoryRepository)
    var_32 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_32, collection_history_.JsonCollectionHistoryRepository)
    var_33 = collection_history_.format_collection_history_report(
        entries=var_5,
        summary={
            "--date-from": False,
            "\n              COLLECTION ERROR HANDLING & RETRY (SPRINT 03)           \n": False,
            "Records Persisted    : ": 1853,
        },
    )
    assert (
        var_33
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nTotal Activities     : 0\nTotal Collected      : 0 (persisted: 0, duplicates_skipped: 0)\nLatest Collection    : None\n----------------------------------------------------------------------\nNo collection history records found.\n======================================================================"
    )


def test_52():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_4, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_4.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_4.get_summary_stats()
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_9, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_9.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_9.get_summary_stats()
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = var_9.clear_history()
    assert var_15 == 0
    var_16 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_16 == "No collection history records found."


def test_53():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    collection_history_.format_collection_history_table(entries=var_1)
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    collection_history_.format_collection_history_table(entries=var_7)
    var_9 = collection_history_.format_collection_history_table(entries=False)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_11, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_11.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_11.get_summary_stats()
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    collection_history_.format_collection_history_table(entries=var_14)
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_11.clear_history()
    var_13.save_all(entries=var_14)
    var_0.save_all(entries=var_1)


def test_54():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = "Location:    "
    assert var_1 == "Location:    "
    var_2 = "^([A-Z]{1,2})W\n    Detect and categorize the root cause of a property data collection error\n    into a descriptive category label.\n    W{Woccurred_at"
    assert (
        var_2
        == "^([A-Z]{1,2})W\n    Detect and categorize the root cause of a property data collection error\n    into a descriptive category label.\n    W{Woccurred_at"
    )
    var_3 = 3434
    assert var_3 == 3434
    var_4 = -5626
    assert var_4 == -5626
    var_5 = -2221
    assert var_5 == -2221
    var_6 = -708
    assert var_6 == -708
    var_7 = collection_history_.RetryOutcome(
        failure_id=-3173.67,
        source_id=var_1,
        source_name=var_2,
        attempt_number=var_2,
        succeeded=1047.72,
        extracted_count=var_3,
        new_records_collected=var_4,
        duplicates_skipped=var_5,
        records_persisted=var_6,
        target_csv_path=var_1,
        status={True},
        message=var_5,
    )
    assert var_7 == RetryOutcome(
        failure_id=-3173.67,
        source_id="Location:    ",
        source_name="^([A-Z]{1,2})W\n    Detect and categorize the root cause of a property data collection error\n    into a descriptive category label.\n    W{Woccurred_at",
        attempt_number="^([A-Z]{1,2})W\n    Detect and categorize the root cause of a property data collection error\n    into a descriptive category label.\n    W{Woccurred_at",
        succeeded=1047.72,
        extracted_count=3434,
        new_records_collected=-5626,
        duplicates_skipped=-2221,
        records_persisted=-708,
        target_csv_path="Location:    ",
        status={True},
        message=-2221,
    )
    with pytest.raises(CollectionHistoryError):
        var_0.record_retry_outcome(outcome=var_7, collected_at=var_5)


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = collection_history_.CollectionHistoryManager(repository=-353.83)
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert var_0.repository == pytest.approx(-353.83, abs=0.01, rel=0.01)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.clear_history()


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = 3
    assert var_1 == 3
    var_2 = 1466
    assert var_2 == 1466
    var_3 = 32
    assert var_3 == 32
    var_4 = repr
    collection_history_.PathBase(var_4)


def test_57():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_2 = 15
    assert var_2 == 15
    var_3 = var_0.get_summary_stats()
    collection_history_.Path(*var_3)


@pytest.mark.xfail(strict=True)
def test_58():
    collection_history_.JsonCollectionHistoryRepository(file_path={3})


@pytest.mark.xfail(strict=True)
def test_59():
    var_0 = collection_history_.CollectionHistoryManager(repository=b"\xe5\xa30")
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert var_0.repository == b"\xe5\xa30"
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.get_summary_stats()


def test_60():
    with pytest.raises(CollectionHistoryError):
        collection_history_.CollectionHistoryEntry.from_dict(payload=3409)


def test_61():
    var_0 = collection_history_.CollectionHistoryManager(repository=False)
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert var_0.repository is False
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    with pytest.raises(CollectionHistoryError):
        var_0.record_retry_outcome(outcome=-1420.01)


@pytest.mark.xfail(strict=True)
def test_62():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.list_history(activity_type=var_0)


@pytest.mark.xfail(strict=True)
def test_63():
    var_0 = int
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.CollectionHistoryManager(repository=var_0)
    assert isinstance(var_1, collection_history_.CollectionHistoryManager)
    var_2 = 541
    assert var_2 == 541
    var_3 = -142
    assert var_3 == -142
    var_1.record_activity(
        activity_type=b"e\xb3\x0c\xa4w\x0b\xb8[\x12\xfd\x0b\xa0",
        properties_collected=var_2,
        total_extracted=b"\xfd\xd7\x07\xf4",
        duplicates_skipped=var_3,
        sources_succeeded=var_3,
    )


def test_64():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=False)
    assert var_3 == "No collection history records found."
    with pytest.raises(CollectionHistoryError):
        collection_history_.CollectionHistoryEntry.from_dict(
            payload=b")\xef\xf7\xb0\x13i\x8b\x94\xf1\x19hM\x95\x83"
        )


def test_65():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = lambda *args, **kwargs: []
    var_4 = collection_history_.CollectionHistoryManager(repository=var_3)
    assert isinstance(var_4, collection_history_.CollectionHistoryManager)
    var_5 = -2928
    assert var_5 == -2928
    var_6 = collection_history_.CsvImportResult(
        source_path=var_2,
        target_path=var_2,
        records_read=var_5,
        records_imported=var_1,
        records=complex(2451.0, 246.0),
    )
    assert var_6 == CsvImportResult(
        source_path="No collection history records found.",
        target_path="No collection history records found.",
        records_read=-2928,
        records_imported=[],
        records=(2451 + 246j),
    )
    with pytest.raises(CollectionHistoryError):
        var_4.record_csv_import(import_result=var_6)


@pytest.mark.xfail(strict=True)
def test_66():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_1.save_all(entries={50.0})


@pytest.mark.xfail(strict=True)
def test_67():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=False)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_4, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_4.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_5 = -3936
    assert var_5 == -3936
    var_6 = 2
    assert var_6 == 2
    var_7 = collection_history_.CollectionHistoryManager
    var_8 = 3
    assert var_8 == 3
    var_9 = collection_history_.CollectionResult(
        sources_evaluated=(),
        sources_processed=var_5,
        sources_succeeded=var_6,
        sources_failed=var_7,
        total_extracted=var_5,
        duplicates_skipped=var_2,
        new_records_collected=var_8,
        records_persisted=var_5,
        target_csv_path=var_3,
        collected_at=var_3,
    )
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "src.data_collection.CollectionResult"
    )
    assert var_9.sources_evaluated == ()
    assert var_9.sources_processed == -3936
    assert var_9.sources_succeeded == 2
    assert var_9.total_extracted == -3936
    assert var_9.duplicates_skipped == "No collection history records found."
    assert var_9.new_records_collected == 3
    assert var_9.records_persisted == -3936
    assert var_9.target_csv_path == "No collection history records found."
    assert var_9.collected_at == "No collection history records found."
    assert var_9.source_statuses == []
    assert var_9.collected_records == []
    var_4.record_collection_result(
        result=var_9, activity_type=var_3, notes="#|;%Qasl]wTfv^fL="
    )


def test_68():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_3, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_3.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_4 = "Invalid format in sources file '"
    assert var_4 == "Invalid format in sources file '"
    with pytest.raises(CollectionHistoryError):
        var_3.record_collection_result(result=var_0, activity_type=var_4)


def test_69():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_12, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_12.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_12.get_history_entry(history_id=False)


@pytest.mark.xfail(strict=True)
def test_70():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.CollectionHistoryManager(repository=1672.38)
    assert isinstance(var_7, collection_history_.CollectionHistoryManager)
    assert var_7.repository == pytest.approx(1672.38, abs=0.01, rel=0.01)
    var_8 = -583
    assert var_8 == -583
    var_7.record_activity(
        properties_collected=var_8,
        total_extracted=None,
        sources_evaluated=var_8,
        source_names={"Collection history record '": True, "fri": "bt/CaN{wsKX\x0bK,"},
    )


@pytest.mark.xfail(strict=True)
def test_71():
    var_0 = collection_history_.CollectionHistoryManager(repository=(False, False))
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert var_0.repository == (False, False)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = False
    assert var_1 is False
    var_0.list_history(activity_type=set(), status=set(), newest_first=var_1)


def test_72():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=False)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_16, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_16.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_16.record_csv_import(import_result=var_14, collected_at=-1411)


@pytest.mark.xfail(strict=True)
def test_73():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.save_all(entries=var_0)


def test_74():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    with pytest.raises(CollectionHistoryError):
        collection_history_.CollectionHistoryEntry.from_dict(payload=True)


def test_75():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.CollectionHistoryManager(repository=var_5)
    assert isinstance(var_9, collection_history_.CollectionHistoryManager)
    assert var_9.repository == []
    var_10 = "u I"
    assert var_10 == "u I"
    var_11 = 1135
    assert var_11 == 1135
    var_12 = False
    assert var_12 is False
    var_13 = collection_history_.JsonCollectionHistoryRepository
    var_14 = collection_history_.RetryOutcome(
        failure_id=None,
        source_id=var_10,
        source_name=var_10,
        attempt_number=var_11,
        succeeded=var_12,
        extracted_count=var_13,
        new_records_collected=set(),
        duplicates_skipped=var_7,
        records_persisted=var_12,
        target_csv_path=var_2,
        status=var_2,
        message=541.61,
    )
    assert (
        f"{type(var_14).__module__}.{type(var_14).__qualname__}"
        == "src.collection_error_handler.RetryOutcome"
    )
    assert var_14.failure_id is None
    assert var_14.source_id == "u I"
    assert var_14.source_name == "u I"
    assert var_14.attempt_number == 1135
    assert var_14.succeeded is False
    assert var_14.new_records_collected == set()
    assert var_14.duplicates_skipped == "No collection history records found."
    assert var_14.records_persisted is False
    assert var_14.target_csv_path == "No collection history records found."
    assert var_14.status == "No collection history records found."
    assert var_14.message == pytest.approx(541.61, abs=0.01, rel=0.01)
    with pytest.raises(CollectionHistoryError):
        var_9.record_retry_outcome(outcome=var_14)


def test_76():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_6, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_6.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_6.record_csv_import(
            import_result={"Collection date cannot be blank.": -2207}, collected_at={}
        )


def test_77():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=False)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_7, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_7.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_7.record_csv_import(import_result=var_2)


def test_78():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_5, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_5.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_5.record_csv_import(import_result=set(), notes=1000000.0)


def test_79():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=False)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_8, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_8.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_9 = lambda *args, **kwargs: []
    with pytest.raises(CollectionHistoryError):
        var_8.record_csv_import(import_result=var_9)


def test_80():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_report(entries=var_14)
    assert (
        var_15
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=None)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=False)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_22, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_22.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_22.get_history_entry(history_id=var_8)


def test_81():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.CollectionHistoryManager(repository=var_6)
    assert isinstance(var_10, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_10.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_10.get_history_entry(history_id=False)


@pytest.mark.xfail(strict=True)
def test_82():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_3, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_3.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_3.record_activity(
        properties_collected=var_1,
        records_persisted=var_1,
        sources_succeeded="H=NA(`[S`v,>pdA(",
        source_names=5513,
    )


def test_83():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=False)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_report(entries=var_13)
    assert (
        var_14
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=None)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=False)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_25, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_25.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_25.record_collection_result(result=complex(-1455.0, 259.07345))


@pytest.mark.xfail(strict=True)
def test_84():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=False)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_report(entries=var_20)
    assert (
        var_21
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    collection_history_.format_collection_history_report(
        entries={"Create schedule as inactive.": -583, "target_csv_path": "="}
    )


def test_85():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = "bH"
    assert var_1 == "bH"
    with pytest.raises(CollectionHistoryError):
        var_0.get_history_entry(history_id=var_1)


@pytest.mark.xfail(strict=True)
def test_86():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=None)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=False)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_report(entries=var_22)
    assert (
        var_23
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_24 = collection_history_.format_collection_history_table(entries=False)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_25, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_25.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_26 = 2994
    assert var_26 == 2994
    var_27 = 1304
    assert var_27 == 1304
    var_28 = collection_history_.CsvImportResult(
        source_path=b"\xfc)\n=7\xe3\xb3\x08",
        target_path=var_5,
        records_read=var_26,
        records_imported=var_27,
        records=var_0,
    )
    assert (
        f"{type(var_28).__module__}.{type(var_28).__qualname__}"
        == "src.csv_importer.CsvImportResult"
    )
    assert var_28.source_path == b"\xfc)\n=7\xe3\xb3\x08"
    assert var_28.target_path == "No collection history records found."
    assert var_28.records_read == 2994
    assert var_28.records_imported == 1304
    assert isinstance(
        var_28.records, collection_history_.JsonCollectionHistoryRepository
    )
    var_25.record_csv_import(
        import_result=var_28, collected_at="all,Schedule: ,New source type (,all"
    )


def test_87():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_report(entries=var_12)
    assert (
        var_13
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.format_collection_history_table(entries=None)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_25, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_25.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_26 = var_25.get_summary_stats()
    with pytest.raises(CollectionHistoryError):
        collection_history_.CollectionHistoryEntry.from_dict(payload=var_26)


def test_88():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=False)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=False)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    var_20 = collection_history_.format_collection_history_report(entries=var_19)
    assert (
        var_20
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_25 == "No collection history records found."
    var_14.save_all(entries=var_1)


@pytest.mark.xfail(strict=True)
def test_89():
    collection_history_.EnumDict()


def test_90():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_5, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_5.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_5.record_retry_outcome(outcome=var_5, collected_at=var_1)


def test_91():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.CollectionHistoryManager(repository=var_9)
    assert isinstance(var_13, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_13.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_13.list_history(activity_type=None, status=var_12, newest_first="all")


def test_92():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_report(entries=var_1)
    assert (
        var_2
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.CollectionHistoryManager(repository=var_1)
    assert isinstance(var_7, collection_history_.CollectionHistoryManager)
    assert var_7.repository == []
    var_8 = 0
    assert var_8 == 0
    var_9 = False
    assert var_9 is False
    var_10 = complex
    var_11 = -603
    assert var_11 == -603
    var_12 = collection_history_.RetryOutcome(
        failure_id=331.97,
        source_id=var_6,
        source_name="\x0bbt!\x0csL>_^",
        attempt_number=var_8,
        succeeded=var_9,
        extracted_count=var_5,
        new_records_collected=var_10,
        duplicates_skipped=var_11,
        records_persisted=var_8,
        target_csv_path=var_5,
        status=var_10,
        message=var_3,
    )
    assert (
        f"{type(var_12).__module__}.{type(var_12).__qualname__}"
        == "src.collection_error_handler.RetryOutcome"
    )
    assert var_12.failure_id == pytest.approx(331.97, abs=0.01, rel=0.01)
    assert var_12.source_id == "No collection history records found."
    assert var_12.source_name == "\x0bbt!\x0csL>_^"
    assert var_12.attempt_number == 0
    assert var_12.succeeded is False
    assert var_12.extracted_count == "No collection history records found."
    assert var_12.duplicates_skipped == -603
    assert var_12.records_persisted == 0
    assert var_12.target_csv_path == "No collection history records found."
    assert isinstance(
        var_12.message, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_7.record_retry_outcome(outcome=var_12)


def test_93():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    collection_history_.format_collection_history_table(entries=var_1)
    var_3 = collection_history_.format_collection_history_table(entries=False)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    collection_history_.format_collection_history_table(entries=var_5)
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    collection_history_.format_collection_history_report(entries=var_10)
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    collection_history_.format_collection_history_table(entries=var_13)
    var_15 = collection_history_.format_collection_history_table(entries=None)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    collection_history_.format_collection_history_table(entries=var_17)
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    collection_history_.format_collection_history_table(entries=var_20)
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    collection_history_.format_collection_history_table(entries=var_20)
    var_24 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_24, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_24.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_24.record_retry_outcome(outcome=var_22)


@pytest.mark.xfail(strict=True)
def test_94():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=False)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_report(entries=var_15)
    assert (
        var_16
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=False)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_25, collection_history_.JsonCollectionHistoryRepository)
    var_26 = var_25.load_all()
    var_27 = collection_history_.format_collection_history_table(entries=var_26)
    assert var_27 == "No collection history records found."
    var_28 = collection_history_.format_collection_history_table(entries=None)
    assert var_28 == "No collection history records found."
    var_29 = collection_history_.format_collection_history_table(entries=var_26)
    assert var_29 == "No collection history records found."
    collection_history_.EnumDict()


def test_95():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_report(entries=var_9)
    assert (
        var_10
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=False)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=None)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_21, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_21.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_21.get_history_entry(
            history_id=b"\x12\x90\x0e\x88\xb0[k\xca%\xab\x83\xbc\xae\x14!OG\x17"
        )


def test_96():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_3, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_3.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_4 = 1581
    assert var_4 == 1581
    var_5 = -1690
    assert var_5 == -1690
    var_6 = list
    var_7 = collection_history_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_5,
        sources_succeeded="*u/?Pb-%^H!vtC",
        sources_failed=var_4,
        total_extracted=var_6,
        duplicates_skipped=var_4,
        new_records_collected=var_5,
        records_persisted=var_5,
        target_csv_path=None,
        collected_at=var_2,
    )
    assert (
        f"{type(var_7).__module__}.{type(var_7).__qualname__}"
        == "src.data_collection.CollectionResult"
    )
    assert var_7.sources_evaluated == 1581
    assert var_7.sources_processed == -1690
    assert var_7.sources_succeeded == "*u/?Pb-%^H!vtC"
    assert var_7.sources_failed == 1581
    assert var_7.duplicates_skipped == 1581
    assert var_7.new_records_collected == -1690
    assert var_7.records_persisted == -1690
    assert var_7.target_csv_path is None
    assert var_7.collected_at == "No collection history records found."
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    with pytest.raises(CollectionHistoryError):
        var_3.record_collection_result(result=var_7, activity_type=var_0)


@pytest.mark.xfail(strict=True)
def test_97():
    var_0 = "No collection history records found.BNo collection history records found.BOptional start date (YYYY-MM-DD).BNo collection history records found."
    assert (
        var_0
        == "No collection history records found.BNo collection history records found.BOptional start date (YYYY-MM-DD).BNo collection history records found."
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = bytes
    var_2 = 1581
    assert var_2 == 1581
    var_3 = 215
    assert var_3 == 215
    collection_history_.CollectionHistoryEntry(
        activity_type=complex(477.3, 1867.7),
        collected_at=var_0,
        collection_date=var_1,
        collection_time=var_1,
        properties_collected=var_2,
        records_persisted=var_2,
        sources_evaluated=var_2,
        sources_failed=var_3,
        source_names=4488,
        history_id=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_98():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_15.load_all()
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_report(entries=var_20)
    assert (
        var_21
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = var_22.load_all()
    var_24 = collection_history_.format_collection_history_table(entries=var_23)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=None)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.format_collection_history_table(entries=False)
    assert var_26 == "No collection history records found."
    var_27 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_27, collection_history_.JsonCollectionHistoryRepository)
    var_28 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_28, collection_history_.JsonCollectionHistoryRepository)
    var_29 = var_28.load_all()
    var_30 = collection_history_.format_collection_history_table(entries=var_29)
    assert var_30 == "No collection history records found."
    var_31 = collection_history_.format_collection_history_table(entries=None)
    assert var_31 == "No collection history records found."
    var_32 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_32, collection_history_.JsonCollectionHistoryRepository)
    var_33 = collection_history_.format_collection_history_table(entries=False)
    assert var_33 == "No collection history records found."
    var_34 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_34, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_34.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_35 = 1581
    assert var_35 == 1581
    var_34.record_activity(
        activity_type=var_24,
        properties_collected=(-1214.82, 3734.27, 1.0),
        records_persisted=var_12,
        sources_evaluated=var_35,
        sources_failed=var_22,
        source_names=complex(-3225.0, -2937.0),
    )


@pytest.mark.xfail(strict=True)
def test_99():
    var_0 = -1629
    assert var_0 == -1629
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    collection_history_.CollectionHistoryEntry(
        activity_type={"en-suite": "qYM#\x0c~jV#8x,R?MB%7|", "non-ensuite": "#}lS\\"},
        collected_at=True,
        collection_date=-2837,
        collection_time=(-2270.98,),
        properties_collected=var_0,
        sources_succeeded=var_0,
        source_names=(),
    )


@pytest.mark.xfail(strict=True)
def test_100():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_3.load_all()
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=False)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=None)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=False)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.CollectionHistoryManager(repository=[])
    assert isinstance(var_21, collection_history_.CollectionHistoryManager)
    assert var_21.repository == []
    var_21.get_summary_stats()


@pytest.mark.xfail(strict=True)
def test_101():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_0.load_all()
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    var_20 = collection_history_.format_collection_history_table(entries=var_19)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=False)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_26, collection_history_.JsonCollectionHistoryRepository)
    var_27 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_27, collection_history_.JsonCollectionHistoryRepository)
    var_28 = var_27.load_all()
    var_29 = collection_history_.format_collection_history_table(entries=var_28)
    assert var_29 == "No collection history records found."
    var_30 = collection_history_.format_collection_history_table(entries=False)
    assert var_30 == "No collection history records found."
    var_31 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_31, collection_history_.JsonCollectionHistoryRepository)
    var_32 = var_31.load_all()
    var_33 = collection_history_.format_collection_history_report(entries=var_32)
    assert (
        var_33
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_34 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_34, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_34.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_35 = complex
    var_36 = -1433
    assert var_36 == -1433
    var_37 = collection_history_.CsvImportResult(
        source_path=var_35,
        target_path=var_35,
        records_read=var_36,
        records_imported=var_16,
        records=var_22,
    )
    assert (
        f"{type(var_37).__module__}.{type(var_37).__qualname__}"
        == "src.csv_importer.CsvImportResult"
    )
    assert var_37.records_read == -1433
    assert var_37.records_imported == "No collection history records found."
    assert var_37.records == []
    var_34.record_csv_import(import_result=var_37)


@pytest.mark.xfail(strict=True)
def test_102():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_7.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=False)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_report(entries=var_13)
    assert (
        var_14
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=None)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = var_20.load_all()
    var_22 = collection_history_.format_collection_history_table(entries=var_21)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.CollectionHistoryManager(repository=var_21)
    assert isinstance(var_23, collection_history_.CollectionHistoryManager)
    assert var_23.repository == []
    var_23.get_history_entry(history_id=var_5)


def test_103():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_report(entries=var_9)
    assert (
        var_10
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_11 = collection_history_.format_collection_history_table(entries=False)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=None)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=None)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=False)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_22, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_22.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_23 = "--all"
    assert var_23 == "--all"
    var_24 = "53"
    assert var_24 == "53"
    var_25 = -583
    assert var_25 == -583
    var_26 = list
    var_27 = collection_history_.CsvImportResult(
        source_path=var_23,
        target_path=var_24,
        records_read=var_25,
        records_imported=True,
        records=var_26,
    )
    assert (
        f"{type(var_27).__module__}.{type(var_27).__qualname__}"
        == "src.csv_importer.CsvImportResult"
    )
    assert var_27.source_path == "--all"
    assert var_27.target_path == "53"
    assert var_27.records_read == -583
    assert var_27.records_imported is True
    with pytest.raises(CollectionHistoryError):
        var_22.record_csv_import(import_result=var_27, collected_at=None)


@pytest.mark.xfail(strict=True)
def test_104():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_report(entries=var_6)
    assert (
        var_7
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_8 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=None)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=False)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = var_24.load_all()
    var_26 = collection_history_.format_collection_history_table(entries=var_25)
    assert var_26 == "No collection history records found."
    var_27 = collection_history_.format_collection_history_table(entries=None)
    assert var_27 == "No collection history records found."
    var_28 = collection_history_.format_collection_history_table(entries=var_25)
    assert var_28 == "No collection history records found."
    var_29 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_29, collection_history_.JsonCollectionHistoryRepository)
    var_30 = var_29.load_all()
    var_31 = collection_history_.format_collection_history_table(entries=var_30)
    assert var_31 == "No collection history records found."
    var_29.load_all()
    var_33 = collection_history_.format_collection_history_table(entries=False)
    assert var_33 == "No collection history records found."
    collection_history_.EnumDict()


@pytest.mark.xfail(strict=True)
def test_105():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=False)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=None)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=False)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    collection_history_.EnumDict(cls_name=None)


def test_106():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_report(entries=var_1)
    assert (
        var_2
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_13, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_13.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_14 = "Collected At       : :schedules"
    assert var_14 == "Collected At       : :schedules"
    with pytest.raises(CollectionHistoryError):
        var_13.record_collection_result(result=-392, activity_type=var_14, notes=())


def test_107():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=None)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=False)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_22, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_22.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_22.record_collection_result(result=var_13, activity_type=var_18)


@pytest.mark.xfail(strict=True)
def test_108():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_report(entries=var_6)
    assert (
        var_7
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_8 = collection_history_.format_collection_history_table(entries=False)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=None)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=False)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = var_22.load_all()
    var_24 = collection_history_.format_collection_history_table(entries=var_23)
    assert var_24 == "No collection history records found."
    var_22.load_all()
    var_26 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_26, collection_history_.JsonCollectionHistoryRepository)
    var_27 = var_26.load_all()
    var_28 = collection_history_.format_collection_history_table(entries=var_27)
    assert var_28 == "No collection history records found."
    var_29 = "allhmonhNo collection history records found.hall"
    assert var_29 == "allhmonhNo collection history records found.hall"
    var_30 = "all"
    assert var_30 == "all"
    var_31 = str
    var_32 = -807
    assert var_32 == -807
    collection_history_.CollectionHistoryEntry(
        activity_type=var_29,
        collected_at=var_24,
        collection_date=var_30,
        collection_time={},
        properties_collected=var_31,
        total_extracted=var_31,
        sources_evaluated=var_31,
        sources_succeeded=var_32,
        target_csv_path="eF!sj+>!",
    )


@pytest.mark.xfail(strict=True)
def test_109():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_report(entries=var_5)
    assert (
        var_6
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_7 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_7, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_7.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_8 = True
    assert var_8 is True
    var_7.list_history(
        status=var_5, date_from=b"\xf2\x9e,\xb8M\xa1", newest_first=var_8
    )


def test_110():
    var_0 = "n-5VG&'$z_"
    assert var_0 == "n-5VG&'$z_"
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = -2928
    assert var_1 == -2928
    var_3 = collection_history_.CollectionHistoryManager(
        repository=("mq:%q`vkuW6CV*a'", 3302)
    )
    assert isinstance(var_3, collection_history_.CollectionHistoryManager)
    assert var_3.repository == ("mq:%q`vkuW6CV*a'", 3302)
    with pytest.raises(CollectionHistoryError):
        var_3.record_retry_outcome(outcome=False, collected_at="non_ensuite.all")


@pytest.mark.xfail(strict=True)
def test_111():
    var_0 = collection_history_.CollectionHistoryEntry
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    collection_history_.EnumDict(cls_name=var_0)


def test_112():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=False)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.format_collection_history_table(entries=None)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=False)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = var_20.load_all()
    var_22 = collection_history_.format_collection_history_table(entries=var_21)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=None)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_25, collection_history_.JsonCollectionHistoryRepository)
    var_26 = var_25.load_all()
    var_27 = collection_history_.format_collection_history_report(entries=var_26)
    assert (
        var_27
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_28 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_28, collection_history_.JsonCollectionHistoryRepository)
    var_29 = var_28.load_all()
    var_30 = collection_history_.format_collection_history_table(entries=var_29)
    assert var_30 == "No collection history records found."
    var_28.load_all()
    var_32 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_32, collection_history_.JsonCollectionHistoryRepository)
    var_33 = var_32.load_all()
    var_34 = collection_history_.format_collection_history_table(entries=var_33)
    assert var_34 == "No collection history records found."
    var_35 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_35, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_35.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_36 = 3600
    assert var_36 == 3600
    var_37 = 3869
    assert var_37 == 3869
    var_38 = 1
    assert var_38 == 1
    var_39 = 1658
    assert var_39 == 1658
    var_40 = collection_history_.CollectionResult(
        sources_evaluated=var_36,
        sources_processed=var_36,
        sources_succeeded=b",&\xe1d\x1f\xf4bE0[\xa7\xee\xe7\x15+\xc6\x95\xdd\x91",
        sources_failed=var_37,
        total_extracted=-18.23,
        duplicates_skipped=var_36,
        new_records_collected=var_38,
        records_persisted=var_39,
        target_csv_path=var_30,
        collected_at=var_37,
    )
    assert var_40 == CollectionResult(
        sources_evaluated=3600,
        sources_processed=3600,
        sources_succeeded=b",&\xe1d\x1f\xf4bE0[\xa7\xee\xe7\x15+\xc6\x95\xdd\x91",
        sources_failed=3869,
        total_extracted=-18.23,
        duplicates_skipped=3600,
        new_records_collected=1,
        records_persisted=1658,
        target_csv_path="No collection history records found.",
        collected_at=3869,
        source_statuses=[],
        collected_records=[],
    )
    var_41 = collection_history_.CollectionHistoryEntry
    with pytest.raises(CollectionHistoryError):
        var_35.record_collection_result(result=var_40, activity_type=var_41)


@pytest.mark.xfail(strict=True)
def test_113():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_report(entries=var_7)
    assert (
        var_8
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_10.load_all()
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.format_collection_history_table(entries=None)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_23, collection_history_.JsonCollectionHistoryRepository)
    var_24 = var_23.load_all()
    var_25 = collection_history_.format_collection_history_table(entries=var_24)
    assert var_25 == "No collection history records found."
    var_5.save_all(entries=[True, "' (failure ID: "])


def test_114():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=False)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_14, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_14.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_14.record_collection_result(result=var_5)


@pytest.mark.xfail(strict=True)
def test_115():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_0.load_all()
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_report(entries=var_5)
    assert (
        var_6
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=None)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=False)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    collection_history_.format_collection_history_report(entries=var_15)


@pytest.mark.xfail(strict=True)
def test_116():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_8.load_all()
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=None)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=False)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    var_20 = collection_history_.format_collection_history_table(entries=var_19)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.format_collection_history_table(entries=None)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=var_19)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.CollectionHistoryManager(repository={})
    assert isinstance(var_23, collection_history_.CollectionHistoryManager)
    assert var_23.repository == {}
    var_23.get_history_entry(history_id=var_20)


def test_117():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_0.load_all()
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    var_20 = collection_history_.format_collection_history_report(entries=var_19)
    assert (
        var_20
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_21 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_21, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_21.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_22 = "p$=wf$@&9d5)w~u6d"
    assert var_22 == "p$=wf$@&9d5)w~u6d"
    var_23 = -380
    assert var_23 == -380
    var_24 = True
    assert var_24 is True
    var_25 = bool
    var_26 = collection_history_.RetryOutcome(
        failure_id=var_4,
        source_id=var_22,
        source_name=1426.47,
        attempt_number=var_23,
        succeeded=var_24,
        extracted_count=var_1,
        new_records_collected={50.0, False},
        duplicates_skipped=var_25,
        records_persisted=var_24,
        target_csv_path="k{\n5jRZ0UFv\t\x0b",
        status=var_25,
        message=var_10,
    )
    assert (
        f"{type(var_26).__module__}.{type(var_26).__qualname__}"
        == "src.collection_error_handler.RetryOutcome"
    )
    assert var_26.failure_id == "No collection history records found."
    assert var_26.source_id == "p$=wf$@&9d5)w~u6d"
    assert var_26.source_name == pytest.approx(1426.47, abs=0.01, rel=0.01)
    assert var_26.attempt_number == -380
    assert var_26.succeeded is True
    assert var_26.extracted_count == []
    assert var_26.new_records_collected == {False, 50.0}
    assert var_26.records_persisted is True
    assert var_26.target_csv_path == "k{\n5jRZ0UFv\t\x0b"
    assert var_26.message == "No collection history records found."
    with pytest.raises(CollectionHistoryError):
        var_21.record_retry_outcome(outcome=var_26)


def test_118():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_5, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_5.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_6 = var_5.get_summary_stats()
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_report(entries=var_16)
    assert (
        var_17
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    var_20 = collection_history_.format_collection_history_table(entries=var_19)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.format_collection_history_table(entries=None)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=False)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_23, collection_history_.JsonCollectionHistoryRepository)
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = var_24.load_all()
    var_26 = collection_history_.format_collection_history_table(entries=var_25)
    assert var_26 == "No collection history records found."
    var_27 = collection_history_.format_collection_history_table(entries=False)
    assert var_27 == "No collection history records found."
    var_28 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_28, collection_history_.JsonCollectionHistoryRepository)
    var_29 = var_28.load_all()
    var_30 = collection_history_.format_collection_history_table(entries=var_29)
    assert var_30 == "No collection history records found."
    var_31 = collection_history_.format_collection_history_table(entries=None)
    assert var_31 == "No collection history records found."
    var_32 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_32, collection_history_.JsonCollectionHistoryRepository)
    var_33 = var_32.load_all()
    var_34 = collection_history_.format_collection_history_table(entries=var_33)
    assert var_34 == "No collection history records found."
    var_32.load_all()
    with pytest.raises(CollectionHistoryError):
        collection_history_.CollectionHistoryEntry.from_dict(payload=var_6)


@pytest.mark.xfail(strict=True)
def test_119():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_6.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=None)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = var_20.load_all()
    var_22 = collection_history_.format_collection_history_table(entries=var_21)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = var_24.load_all()
    var_26 = collection_history_.format_collection_history_report(entries=var_25)
    assert (
        var_26
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_27 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_27, collection_history_.JsonCollectionHistoryRepository)
    var_28 = var_27.load_all()
    var_29 = collection_history_.format_collection_history_table(entries=var_28)
    assert var_29 == "No collection history records found."
    var_30 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_30, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_30.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_31 = 1
    assert var_31 == 1
    var_32 = 349
    assert var_32 == 349
    var_33 = collection_history_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_31,
        sources_succeeded={"all", 1.0},
        sources_failed=var_14,
        total_extracted=var_32,
        duplicates_skipped={True, 2288},
        new_records_collected=var_10,
        records_persisted=var_24,
        target_csv_path=-896.45,
        collected_at=var_17,
        source_statuses=1000000.0,
    )
    assert (
        f"{type(var_33).__module__}.{type(var_33).__qualname__}"
        == "src.data_collection.CollectionResult"
    )
    assert var_33.sources_evaluated == []
    assert var_33.sources_processed == 1
    assert var_33.sources_succeeded == {1.0, "all"}
    assert var_33.sources_failed == "No collection history records found."
    assert var_33.total_extracted == 349
    assert var_33.duplicates_skipped == {2288, True}
    assert var_33.new_records_collected == "No collection history records found."
    assert isinstance(
        var_33.records_persisted, collection_history_.JsonCollectionHistoryRepository
    )
    assert var_33.target_csv_path == pytest.approx(-896.45, abs=0.01, rel=0.01)
    assert var_33.collected_at == "No collection history records found."
    assert var_33.source_statuses == pytest.approx(1000000.0, abs=0.01, rel=0.01)
    assert var_33.collected_records == []
    var_30.record_collection_result(result=var_33, notes=(-2647, True, -298.63))


@pytest.mark.xfail(strict=True)
def test_120():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=False)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = repr
    collection_history_.format_collection_history_details(entry=var_16)


@pytest.mark.xfail(strict=True)
def test_121():
    var_0 = collection_history_.format_collection_history_table(entries=None)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.format_collection_history_table(entries=False)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_7, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_7.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_7.list_history(status=var_1)


def test_122():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_14, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_14.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_14.get_summary_stats()
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_report(entries=var_17)
    assert (
        var_18
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = var_22.load_all()
    var_24 = collection_history_.format_collection_history_table(entries=var_23)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=None)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_26, collection_history_.JsonCollectionHistoryRepository)
    var_27 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_27, collection_history_.JsonCollectionHistoryRepository)
    var_28 = var_27.load_all()
    var_29 = collection_history_.format_collection_history_table(entries=var_28)
    assert var_29 == "No collection history records found."
    var_27.load_all()
    var_31 = lambda *args, **kwargs: []
    with pytest.raises(CollectionHistoryError):
        var_14.record_csv_import(import_result=var_31)


def test_123():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=False)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_report(entries=var_15)
    assert (
        var_16
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_17 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_17, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_17.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_18 = "A$=TsD"
    assert var_18 == "A$=TsD"
    var_19 = "*u/?Pb-%^H!vtCNTotal Schedules    : N*u/?Pb-%^H!vtC"
    assert var_19 == "*u/?Pb-%^H!vtCNTotal Schedules    : N*u/?Pb-%^H!vtC"
    var_20 = 636
    assert var_20 == 636
    var_21 = False
    assert var_21 is False
    var_22 = 3
    assert var_22 == 3
    var_23 = 1
    assert var_23 == 1
    var_24 = collection_history_.CollectionHistoryEntry
    var_25 = collection_history_.RetryOutcome(
        failure_id=var_18,
        source_id=var_12,
        source_name=var_19,
        attempt_number=var_20,
        succeeded=var_21,
        extracted_count=var_21,
        new_records_collected=var_20,
        duplicates_skipped=var_22,
        records_persisted=var_23,
        target_csv_path=var_24,
        status=var_24,
        message=1283,
    )
    assert (
        f"{type(var_25).__module__}.{type(var_25).__qualname__}"
        == "src.collection_error_handler.RetryOutcome"
    )
    assert var_25.failure_id == "A$=TsD"
    assert var_25.source_id == "No collection history records found."
    assert var_25.source_name == "*u/?Pb-%^H!vtCNTotal Schedules    : N*u/?Pb-%^H!vtC"
    assert var_25.attempt_number == 636
    assert var_25.succeeded is False
    assert var_25.extracted_count is False
    assert var_25.new_records_collected == 636
    assert var_25.duplicates_skipped == 3
    assert var_25.records_persisted == 1
    assert var_25.message == 1283
    with pytest.raises(CollectionHistoryError):
        var_17.record_retry_outcome(outcome=var_25)


@pytest.mark.xfail(strict=True)
def test_124():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=False)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.format_collection_history_table(entries=False)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_report(entries=var_20)
    assert (
        var_21
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = var_22.load_all()
    var_24 = collection_history_.format_collection_history_table(entries=var_23)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=None)
    assert var_25 == "No collection history records found."
    collection_history_.format_collection_history_report(
        entries=[4037, -205.08, "~"], summary=set()
    )


@pytest.mark.xfail(strict=True)
def test_125():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_report(entries=var_1)
    assert (
        var_2
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=False)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = collection_history_.format_collection_history_table(entries=False)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=None)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.CollectionHistoryManager
    collection_history_.format_collection_history_table(entries=var_19)


@pytest.mark.xfail(strict=True)
def test_126():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=False)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_19 == "No collection history records found."
    var_17.load_all()
    collection_history_.format_collection_history_table(entries=var_17)


def test_127():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = var_0.load_all()
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=False)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=None)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = var_22.load_all()
    var_24 = collection_history_.format_collection_history_table(entries=var_23)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=None)
    assert var_25 == "No collection history records found."
    var_17.save_all(entries=var_3)


def test_128():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_report(entries=var_8)
    assert (
        var_9
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_10.load_all()
    var_14 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_14, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_14.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_15 = 1343
    assert var_15 == 1343
    var_16 = 2091
    assert var_16 == 2091
    var_17 = 2
    assert var_17 == 2
    var_18 = set
    var_19 = collection_history_.CollectionResult(
        sources_evaluated=(True, " ;Y'"),
        sources_processed=var_15,
        sources_succeeded=(-2928, True, "kI>3(a;\nW/)^t)F4x;*"),
        sources_failed=var_16,
        total_extracted=var_15,
        duplicates_skipped=var_4,
        new_records_collected=complex(565.0022159, -1369.95009),
        records_persisted=var_17,
        target_csv_path=668.27,
        collected_at=var_18,
        source_statuses=var_5,
    )
    assert (
        f"{type(var_19).__module__}.{type(var_19).__qualname__}"
        == "src.data_collection.CollectionResult"
    )
    assert var_19.sources_evaluated == (True, " ;Y'")
    assert var_19.sources_processed == 1343
    assert var_19.sources_succeeded == (-2928, True, "kI>3(a;\nW/)^t)F4x;*")
    assert var_19.sources_failed == 2091
    assert var_19.total_extracted == 1343
    assert isinstance(
        var_19.duplicates_skipped, collection_history_.JsonCollectionHistoryRepository
    )
    assert var_19.new_records_collected == (565.0022159 - 1369.95009j)
    assert var_19.records_persisted == 2
    assert var_19.target_csv_path == pytest.approx(668.27, abs=0.01, rel=0.01)
    assert var_19.source_statuses == []
    assert var_19.collected_records == []
    with pytest.raises(CollectionHistoryError):
        var_14.record_collection_result(result=var_19, notes=True, collected_at=var_18)


def test_129():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_7.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=False)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=None)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=False)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    var_20 = collection_history_.format_collection_history_report(entries=var_19)
    assert (
        var_20
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_21 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_21, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_21.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_22 = collection_history_.CsvImportResult(
        source_path=var_9,
        target_path=var_11,
        records_read=var_20,
        records_imported=False,
        records=var_4,
    )
    assert var_22 == CsvImportResult(
        source_path="No collection history records found.",
        target_path="No collection history records found.",
        records_read="======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================",
        records_imported=False,
        records=[],
    )
    with pytest.raises(CollectionHistoryError):
        var_21.record_csv_import(
            import_result=var_22, notes=var_9, collected_at={1000.0, True}
        )


@pytest.mark.xfail(strict=True)
def test_130():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=None)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_9.load_all()
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_report(entries=var_14)
    assert (
        var_15
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_16 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = "&zGs#3h\\S'n"
    assert var_25 == "&zGs#3h\\S'n"
    var_26 = set
    var_27 = 3
    assert var_27 == 3
    collection_history_.CollectionHistoryEntry(
        activity_type=set(),
        collected_at=var_25,
        collection_date=var_26,
        collection_time=var_15,
        properties_collected=var_18,
        sources_failed=var_27,
        source_names=var_24,
    )


@pytest.mark.xfail(strict=True)
def test_131():
    var_0 = "*u/?Pb-%^H!vtC-all"
    assert var_0 == "*u/?Pb-%^H!vtC-all"
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    collection_history_.CollectionHistoryEntry(
        activity_type="^+(M.LA|oNE",
        collected_at=var_0,
        collection_date=complex(1856.1725, -509.04765),
        collection_time=var_0,
        properties_collected=var_0,
        sources_evaluated=-542.77,
        target_csv_path=var_0,
        history_id=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_132():
    var_0 = collection_history_.format_collection_history_table(entries=None)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.CollectionHistoryManager(repository=())
    assert isinstance(var_1, collection_history_.CollectionHistoryManager)
    assert var_1.repository == ()
    var_2 = lambda *args, **kwargs: 1538
    var_1.record_activity(
        properties_collected=var_2,
        total_extracted=b"J\xa4\xe8\xfb\x02\xd7d\x03\xb5",
        records_persisted=var_2,
        sources_failed=0,
        collected_at=1000.0,
    )


@pytest.mark.xfail(strict=True)
def test_133():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_0.load_all()
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_5, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_5.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_5.get_summary_stats()
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=False)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = var_20.load_all()
    var_22 = collection_history_.format_collection_history_table(entries=var_21)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_23, collection_history_.JsonCollectionHistoryRepository)
    var_24 = var_23.load_all()
    var_25 = collection_history_.format_collection_history_table(entries=var_24)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.format_collection_history_table(entries=None)
    assert var_26 == "No collection history records found."
    var_27 = collection_history_.format_collection_history_table(entries=var_24)
    assert var_27 == "No collection history records found."
    var_28 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_28, collection_history_.JsonCollectionHistoryRepository)
    var_29 = var_28.load_all()
    var_30 = collection_history_.format_collection_history_report(entries=var_29)
    assert (
        var_30
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_31 = collection_history_.format_collection_history_table(entries=False)
    assert var_31 == "No collection history records found."
    collection_history_.JsonCollectionHistoryRepository(file_path=var_8)


def test_134():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.get_summary_stats()
    var_2 = "L!\n\x0c"
    assert var_2 == "L!\n\x0c"
    with pytest.raises(CollectionHistoryError):
        var_0.record_collection_result(result=var_1, notes=var_2)


@pytest.mark.xfail(strict=True)
def test_135():
    var_0 = collection_history_.format_collection_history_table(entries=None)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.format_collection_history_table(entries=False)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=False)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_15, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_15.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_16 = collection_history_.format_collection_history_details
    var_17 = "6Xx"
    assert var_17 == "6Xx"
    var_15.record_activity(
        activity_type=var_0,
        properties_collected=var_3,
        total_extracted=var_10,
        duplicates_skipped=-4517.7,
        records_persisted=var_16,
        sources_succeeded=var_8,
        sources_failed=3415.54,
        notes=var_17,
    )


@pytest.mark.xfail(strict=True)
def test_136():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_6.load_all()
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_report(entries=var_15)
    assert (
        var_16
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_17 = collection_history_.format_collection_history_table(entries=False)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    var_20 = collection_history_.format_collection_history_table(entries=var_19)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_21, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_21.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_22 = var_21.clear_history()
    assert var_22 == 0
    var_23 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_23, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_23.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_23.get_summary_stats()
    var_25 = "No collection history records found."
    assert var_25 == "No collection history records found."
    var_26 = "nBKoA_G"
    assert var_26 == "nBKoA_G"
    var_27 = collection_history_.format_collection_history_details
    collection_history_.CollectionHistoryEntry(
        activity_type=b"\xa6@9W`j\xad\x15",
        collected_at=var_25,
        collection_date=var_11,
        collection_time=var_26,
        properties_collected=var_27,
        sources_succeeded=var_18,
        notes=var_2,
    )


def test_137():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_15, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_15.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_15.get_summary_stats()
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=None)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    with pytest.raises(CollectionHistoryError):
        var_15.get_history_entry(history_id=(1564,))


def test_138():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_report(entries=var_1)
    assert (
        var_2
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_3 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_9, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_9.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_10 = var_9.clear_history()
    assert var_10 == 0
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_12.load_all()
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = -602
    assert var_25 == -602
    var_26 = collection_history_.CsvImportResult(
        source_path=var_5,
        target_path="all",
        records_read=var_25,
        records_imported=b"\xc3^",
        records={},
    )
    assert var_26 == CsvImportResult(
        source_path="No collection history records found.",
        target_path="all",
        records_read=-602,
        records_imported=b"\xc3^",
        records={},
    )
    with pytest.raises(CollectionHistoryError):
        var_9.record_csv_import(import_result=var_26, collected_at=[])


def test_139():
    var_0 = collection_history_.format_collection_history_table(entries=None)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=False)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = collection_history_.format_collection_history_table(entries=False)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=None)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=None)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = var_22.load_all()
    var_24 = collection_history_.format_collection_history_table(entries=var_23)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_25, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_25.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_25.get_summary_stats()
    var_22.save_all(entries=var_13)


def test_140():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_report(entries=var_6)
    assert (
        var_7
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_8.load_all()
    var_12 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_15, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_15.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_15.get_summary_stats()
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=None)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = var_22.load_all()
    var_24 = collection_history_.format_collection_history_table(entries=var_23)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=None)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.format_collection_history_table(entries=False)
    assert var_26 == "No collection history records found."
    var_27 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_27, collection_history_.JsonCollectionHistoryRepository)
    var_28 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_28, collection_history_.JsonCollectionHistoryRepository)
    var_29 = var_28.load_all()
    var_30 = collection_history_.format_collection_history_table(entries=var_29)
    assert var_30 == "No collection history records found."
    var_31 = collection_history_.format_collection_history_table(entries=None)
    assert var_31 == "No collection history records found."
    var_32 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_32, collection_history_.JsonCollectionHistoryRepository)
    var_33 = var_32.load_all()
    var_34 = collection_history_.format_collection_history_table(entries=var_33)
    assert var_34 == "No collection history records found."
    var_35 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_35, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_35.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_36 = var_35.clear_history()
    assert var_36 == 0
    with pytest.raises(CollectionHistoryError):
        var_15.get_history_entry(history_id=var_7)


@pytest.mark.xfail(strict=True)
def test_141():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_5.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=False)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.format_collection_history_table(entries=None)
    assert var_19 == "No collection history records found."
    var_16.save_all(entries=var_3)


def test_142():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = collection_history_.format_collection_history_table(entries=None)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    var_13 = collection_history_.format_collection_history_table(entries=var_12)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=False)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_17, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_17.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_18 = set
    with pytest.raises(CollectionHistoryError):
        var_17.record_collection_result(result=var_18, activity_type=var_13)


@pytest.mark.xfail(strict=True)
def test_143():
    var_0 = collection_history_.CollectionHistoryManager(
        repository={
            "\\b(\\d+(?:\\.\\d+)?|": False,
            "error": "schedule-runENo collection history records found.ENo collection history records found.ELocation:    ",
            "rooms": '"b4852)j9k)=_]!QqR0',
        }
    )
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert var_0.repository == {
        "\\b(\\d+(?:\\.\\d+)?|": False,
        "error": "schedule-runENo collection history records found.ENo collection history records found.ELocation:    ",
        "rooms": '"b4852)j9k)=_]!QqR0',
    }
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.get_summary_stats()


def test_144():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    collection_history_.format_collection_history_table(entries=var_1)
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=var_1)
    var_5 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    collection_history_.format_collection_history_table(entries=var_6)
    var_8 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_8, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_8.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_9 = var_8.clear_history()
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.format_collection_history_table(entries=False)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_16.load_all()
    var_20 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_20, collection_history_.JsonCollectionHistoryRepository)
    var_21 = var_20.load_all()
    var_22 = collection_history_.format_collection_history_report(entries=var_21)
    assert (
        var_22
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_23 = collection_history_.format_collection_history_table(entries=None)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_24, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_24.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_24.get_summary_stats()
    var_26 = -1615
    assert var_26 == -1615
    var_27 = -399
    assert var_27 == -399
    var_28 = lambda *args, **kwargs: True
    var_29 = "N+Lpq"
    assert var_29 == "N+Lpq"
    var_30 = collection_history_.CollectionResult(
        sources_evaluated=3869,
        sources_processed=50.0,
        sources_succeeded=var_22,
        sources_failed=var_26,
        total_extracted=True,
        duplicates_skipped=var_27,
        new_records_collected=var_9,
        records_persisted=var_4,
        target_csv_path=var_28,
        collected_at=var_29,
    )
    assert (
        f"{type(var_30).__module__}.{type(var_30).__qualname__}"
        == "src.data_collection.CollectionResult"
    )
    assert var_30.sources_evaluated == 3869
    assert var_30.sources_processed == pytest.approx(50.0, abs=0.01, rel=0.01)
    assert (
        var_30.sources_succeeded
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    assert var_30.sources_failed == -1615
    assert var_30.total_extracted is True
    assert var_30.duplicates_skipped == -399
    assert var_30.collected_at == "N+Lpq"
    assert var_30.source_statuses == []
    assert var_30.collected_records == []
    with pytest.raises(CollectionHistoryError):
        var_8.record_collection_result(
            result=var_30, activity_type=("oR)f9Uy\\s:", "interactive", "Error: ")
        )


@pytest.mark.xfail(strict=True)
def test_145():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_report(entries=var_1)
    assert (
        var_2
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_15.load_all()
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    collection_history_.EnumDict()


@pytest.mark.xfail(strict=True)
def test_146():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    collection_history_.format_collection_history_details(
        entry=b"\x1b\x1b;\xea8*KHf\xc7\x0b"
    )


def test_147():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    with pytest.raises(CollectionHistoryError):
        var_0.get_history_entry(
            history_id={" resolved failure record(s).": "_aulO\t\x0c\r+"}
        )


def test_148():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_3, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_3.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_4 = var_3.clear_history()
    assert var_4 == 0
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=False)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_15, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_15.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_15.get_summary_stats()
    var_17 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_17, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_17.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_17.get_summary_stats()
    var_19 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_19, collection_history_.JsonCollectionHistoryRepository)
    var_20 = var_19.load_all()
    var_21 = collection_history_.format_collection_history_table(entries=var_20)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=None)
    assert var_22 == "No collection history records found."
    var_23 = var_17.clear_history()
    assert var_23 == 0
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.format_collection_history_table(entries=False)
    assert var_25 == "No collection history records found."
    var_26 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_26, collection_history_.JsonCollectionHistoryRepository)
    var_27 = var_26.load_all()
    var_28 = collection_history_.format_collection_history_table(entries=var_27)
    assert var_28 == "No collection history records found."
    var_29 = collection_history_.format_collection_history_table(entries=None)
    assert var_29 == "No collection history records found."
    var_30 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_30, collection_history_.JsonCollectionHistoryRepository)
    var_31 = list
    with pytest.raises(CollectionHistoryError):
        var_3.record_retry_outcome(
            outcome=var_31,
            collected_at="plotmOptional inclusive start date YYYY-MM-DD.m*u/?Pb-%^H!vtCmMalformed CSV row ",
        )


def test_149():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_12, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_12.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_12.get_summary_stats()
    var_14 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_table(entries=var_18)
    assert var_19 == "No collection history records found."
    var_20 = collection_history_.format_collection_history_table(entries=None)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.format_collection_history_table(entries=False)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_22, collection_history_.JsonCollectionHistoryRepository)
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = var_24.load_all()
    var_26 = collection_history_.format_collection_history_table(entries=var_25)
    assert var_26 == "No collection history records found."
    var_27 = collection_history_.format_collection_history_table(entries=None)
    assert var_27 == "No collection history records found."
    var_28 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_28, collection_history_.JsonCollectionHistoryRepository)
    var_29 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_29, collection_history_.JsonCollectionHistoryRepository)
    var_30 = var_29.load_all()
    var_31 = collection_history_.format_collection_history_report(entries=var_30)
    assert (
        var_31
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    with pytest.raises(CollectionHistoryError):
        var_12.list_history(
            activity_type=var_27,
            date_from=var_7,
            date_to=var_15,
            newest_first="all-Collection failed for '",
        )


@pytest.mark.xfail(strict=True)
def test_150():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_report(entries=var_6)
    assert (
        var_7
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_8 = set
    var_9 = collection_history_.CollectionHistoryManager(repository=var_8)
    assert isinstance(var_9, collection_history_.CollectionHistoryManager)
    var_10 = "H%'&\x0bRZWHn<*G$!~"
    assert var_10 == "H%'&\x0bRZWHn<*G$!~"
    var_11 = -1028
    assert var_11 == -1028
    var_9.record_activity(activity_type=var_10, properties_collected=var_11)


def test_151():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_report(entries=var_10)
    assert (
        var_11
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_12 = collection_history_.CollectionHistoryManager(repository=var_2)
    assert isinstance(var_12, collection_history_.CollectionHistoryManager)
    assert var_12.repository == "No collection history records found."
    var_13 = complex
    with pytest.raises(CollectionHistoryError):
        var_12.record_collection_result(result=var_13, activity_type=5722)


@pytest.mark.xfail(strict=True)
def test_152():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_table(entries=var_6)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.format_collection_history_table(entries=None)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_report(entries=var_11)
    assert (
        var_12
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_13 = collection_history_.format_collection_history_table(entries=False)
    assert var_13 == "No collection history records found."
    var_14 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_14, collection_history_.JsonCollectionHistoryRepository)
    var_15 = var_14.load_all()
    var_16 = collection_history_.format_collection_history_table(entries=var_15)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_17, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_17.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_17.record_activity(
        properties_collected=var_1, target_csv_path=var_9, collected_at=var_3
    )


@pytest.mark.xfail(strict=True)
def test_153():
    var_0 = collection_history_.CollectionHistoryManager(repository=[])
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert var_0.repository == []
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.list_history(limit=None)


@pytest.mark.xfail(strict=True)
def test_154():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.format_collection_history_table(entries=False)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_13, collection_history_.JsonCollectionHistoryRepository)
    var_14 = var_13.load_all()
    var_15 = collection_history_.format_collection_history_table(entries=var_14)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.format_collection_history_table(entries=None)
    assert var_16 == "No collection history records found."
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_18, collection_history_.JsonCollectionHistoryRepository)
    var_19 = var_18.load_all()
    var_20 = collection_history_.format_collection_history_table(entries=var_19)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.format_collection_history_table(entries=None)
    assert var_21 == "No collection history records found."
    var_22 = collection_history_.format_collection_history_table(entries=var_19)
    assert var_22 == "No collection history records found."
    var_23 = collection_history_.format_collection_history_table(entries=False)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_24, collection_history_.JsonCollectionHistoryRepository)
    var_25 = var_24.load_all()
    var_26 = collection_history_.format_collection_history_table(entries=var_25)
    assert var_26 == "No collection history records found."
    var_27 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_27, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_27.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_28 = var_27.clear_history()
    assert var_28 == 0
    var_29 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_29, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_29.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_29.get_summary_stats()
    var_31 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_31, collection_history_.JsonCollectionHistoryRepository)
    var_32 = var_31.load_all()
    var_33 = collection_history_.format_collection_history_table(entries=var_32)
    assert var_33 == "No collection history records found."
    var_34 = collection_history_.format_collection_history_table(entries=None)
    assert var_34 == "No collection history records found."
    var_35 = var_29.clear_history()
    assert var_35 == 0
    var_36 = repr
    var_27.list_history(status=var_28, date_to={}, limit=var_36)


def test_155():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_report(entries=var_1)
    assert (
        var_2
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_8, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_8.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_8.get_summary_stats()
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = var_10.load_all()
    var_12 = collection_history_.format_collection_history_table(entries=var_11)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.format_collection_history_table(entries=None)
    assert var_13 == "No collection history records found."
    var_14 = var_8.clear_history()
    assert var_14 == 0
    var_15 = collection_history_.format_collection_history_table(entries=False)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    var_17 = var_16.load_all()
    var_18 = collection_history_.format_collection_history_table(entries=var_17)
    assert var_18 == "No collection history records found."
    var_19 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_19, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_19.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_20 = var_19.clear_history()
    assert var_20 == 0
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_25 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_25, collection_history_.JsonCollectionHistoryRepository)
    var_26 = var_25.load_all()
    var_27 = collection_history_.format_collection_history_table(entries=var_26)
    assert var_27 == "No collection history records found."
    var_28 = collection_history_.format_collection_history_table(entries=None)
    assert var_28 == "No collection history records found."
    var_29 = collection_history_.format_collection_history_table(entries=var_26)
    assert var_29 == "No collection history records found."
    var_30 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_30, collection_history_.JsonCollectionHistoryRepository)
    var_31 = var_30.load_all()
    var_32 = collection_history_.format_collection_history_table(entries=var_31)
    assert var_32 == "No collection history records found."
    var_33 = collection_history_.format_collection_history_table(entries=None)
    assert var_33 == "No collection history records found."
    var_34 = collection_history_.format_collection_history_table(entries=False)
    assert var_34 == "No collection history records found."
    var_35 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_35, collection_history_.JsonCollectionHistoryRepository)
    var_36 = False
    assert var_36 is False
    with pytest.raises(CollectionHistoryError):
        var_8.list_history(
            status=var_27, date_from=var_0, limit=var_15, newest_first=var_36
        )


def test_156():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.format_collection_history_table(entries=None)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.format_collection_history_table(entries=False)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.format_collection_history_table(entries=None)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    var_8 = collection_history_.format_collection_history_table(entries=var_7)
    assert var_8 == "No collection history records found."
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_10, collection_history_.JsonCollectionHistoryRepository)
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = var_12.load_all()
    var_14 = collection_history_.format_collection_history_table(entries=var_13)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_15, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_15.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_16 = var_15.clear_history()
    assert var_16 == 0
    var_17 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_17, collection_history_.JsonCollectionHistoryRepository)
    var_18 = var_17.load_all()
    var_19 = collection_history_.format_collection_history_report(entries=var_18)
    assert (
        var_19
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_20 = collection_history_.format_collection_history_table(entries=False)
    assert var_20 == "No collection history records found."
    var_21 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_21, collection_history_.JsonCollectionHistoryRepository)
    var_22 = var_21.load_all()
    var_23 = collection_history_.format_collection_history_table(entries=var_22)
    assert var_23 == "No collection history records found."
    var_24 = collection_history_.format_collection_history_table(entries=None)
    assert var_24 == "No collection history records found."
    var_21.load_all()
    var_26 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_26, collection_history_.JsonCollectionHistoryRepository)
    var_27 = var_26.load_all()
    var_28 = collection_history_.format_collection_history_table(entries=var_27)
    assert var_28 == "No collection history records found."
    var_29 = collection_history_.format_collection_history_table(entries=None)
    assert var_29 == "No collection history records found."
    var_30 = collection_history_.format_collection_history_table(entries=var_27)
    assert var_30 == "No collection history records found."
    var_31 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_31, collection_history_.JsonCollectionHistoryRepository)
    var_32 = var_31.load_all()
    var_33 = collection_history_.format_collection_history_table(entries=var_32)
    assert var_33 == "No collection history records found."
    var_34 = -2928
    assert var_34 == -2928
    var_35 = 694
    assert var_35 == 694
    var_36 = -475
    assert var_36 == -475
    var_37 = collection_history_.CollectionResult(
        sources_evaluated=var_34,
        sources_processed=complex(-1720.193, 3360.9224008),
        sources_succeeded=var_16,
        sources_failed=var_16,
        total_extracted=b"\xac\x7fH\xa4\xe9\x00\x83\x15[\xed",
        duplicates_skipped=var_35,
        new_records_collected=var_36,
        records_persisted=var_14,
        target_csv_path=var_28,
        collected_at=var_8,
        collected_records=var_32,
    )
    assert var_37 == CollectionResult(
        sources_evaluated=-2928,
        sources_processed=(-1720.193 + 3360.9224008j),
        sources_succeeded=0,
        sources_failed=0,
        total_extracted=b"\xac\x7fH\xa4\xe9\x00\x83\x15[\xed",
        duplicates_skipped=694,
        new_records_collected=-475,
        records_persisted="No collection history records found.",
        target_csv_path="No collection history records found.",
        collected_at="No collection history records found.",
        source_statuses=[],
        collected_records=[],
    )
    var_38 = lambda *args, **kwargs: 1
    with pytest.raises(CollectionHistoryError):
        var_15.record_collection_result(result=var_37, collected_at=var_38)


def test_157():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    collection_history_.format_collection_history_table(entries=var_1)
    var_0.load_all()
    var_4 = collection_history_.format_collection_history_table(entries=None)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_5, collection_history_.JsonCollectionHistoryRepository)
    var_6 = var_5.load_all()
    var_7 = collection_history_.format_collection_history_report(entries=var_6)
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    collection_history_.format_collection_history_table(entries=var_9)
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.CollectionHistoryManager(
        repository=b"\x8a\xefl:\xea\x84\x90!\xaf\x0b\\\x8d\xa1\xadA"
    )
    assert isinstance(var_12, collection_history_.CollectionHistoryManager)
    assert var_12.repository == b"\x8a\xefl:\xea\x84\x90!\xaf\x0b\\\x8d\xa1\xadA"
    with pytest.raises(CollectionHistoryError):
        var_12.record_collection_result(result=b"\x87\xcf", activity_type=var_7)


def test_158():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.get_summary_stats()
    var_2 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_2, collection_history_.JsonCollectionHistoryRepository)
    var_3 = var_2.load_all()
    collection_history_.format_collection_history_report(entries=var_3)
    var_5 = collection_history_.format_collection_history_table(entries=False)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_6, collection_history_.JsonCollectionHistoryRepository)
    var_7 = var_6.load_all()
    collection_history_.format_collection_history_table(entries=var_7)
    var_9 = collection_history_.format_collection_history_table(entries=None)
    assert var_9 == "No collection history records found."
    var_6.load_all()
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = var_11.load_all()
    collection_history_.format_collection_history_table(entries=var_12)
    var_14 = collection_history_.format_collection_history_table(entries=None)
    assert var_14 == "No collection history records found."
    var_15 = collection_history_.format_collection_history_table(entries=False)
    assert var_15 == "No collection history records found."
    var_16 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_16, collection_history_.JsonCollectionHistoryRepository)
    with pytest.raises(CollectionHistoryError):
        var_0.record_collection_result(result=var_16)


@pytest.mark.xfail(strict=True)
def test_159():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_0.load_all()
    var_4 = collection_history_.CollectionHistoryManager(repository=set())
    assert isinstance(var_4, collection_history_.CollectionHistoryManager)
    assert var_4.repository == set()
    var_4.clear_history()


def test_160():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_3, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_3.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_4 = var_3.clear_history()
    assert var_4 == 0
    var_5 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_5, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_5.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_5.get_summary_stats()
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_table(entries=var_8)
    assert var_9 == "No collection history records found."
    var_10 = collection_history_.format_collection_history_table(entries=None)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_11, collection_history_.JsonCollectionHistoryRepository)
    var_12 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_12, collection_history_.JsonCollectionHistoryRepository)
    var_13 = lambda *args, **kwargs: -583
    with pytest.raises(CollectionHistoryError):
        var_3.list_history(limit=var_13)


def test_161():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.get_summary_stats()
    var_2 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_2, collection_history_.JsonCollectionHistoryRepository)
    var_3 = var_2.load_all()
    var_4 = collection_history_.format_collection_history_table(entries=var_3)
    assert var_4 == "No collection history records found."
    var_5 = collection_history_.format_collection_history_table(entries=None)
    assert var_5 == "No collection history records found."
    var_6 = var_0.clear_history()
    assert var_6 == 0
    var_7 = collection_history_.format_collection_history_table(entries=False)
    assert var_7 == "No collection history records found."
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = var_8.load_all()
    var_10 = collection_history_.format_collection_history_table(entries=var_9)
    assert var_10 == "No collection history records found."
    var_11 = collection_history_.format_collection_history_table(entries=None)
    assert var_11 == "No collection history records found."
    var_8.load_all()
    with pytest.raises(CollectionHistoryError):
        var_0.list_history(
            status=b",&\xe1d\x1f\xf4bE0[\xa7\xee\xe7\x15+\xc6\x95\xdd\x91",
            date_to=-603.86,
        )


@pytest.mark.xfail(strict=True)
def test_162():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_table(entries=var_1)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_3, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_3.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_4 = var_3.clear_history()
    assert var_4 == 0
    var_5 = "No collection history records found.allallall"
    assert var_5 == "No collection history records found.allallall"
    var_6 = hash
    collection_history_.CollectionHistoryEntry(
        activity_type=var_2,
        collected_at=var_2,
        collection_date=var_5,
        collection_time=var_6,
        properties_collected=var_0,
        total_extracted=complex(-3458.29723, 1355.1135),
        target_csv_path=var_2,
    )


def test_163():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    with pytest.raises(CollectionHistoryError):
        var_0.get_history_entry(history_id=var_0)


def test_164():
    var_0 = collection_history_.CollectionHistoryManager(
        repository=b"F\x04\x1b\x98\xf6\xb9\x98\xeb\x97\xd2b\x15hq\x00\x02t\xd5\x81"
    )
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert (
        var_0.repository
        == b"F\x04\x1b\x98\xf6\xb9\x98\xeb\x97\xd2b\x15hq\x00\x02t\xd5\x81"
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    with pytest.raises(CollectionHistoryError):
        var_0.record_retry_outcome(outcome=set())


def test_165():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_0.get_summary_stats()
    var_2 = collection_history_.format_collection_history_table(entries=False)
    assert var_2 == "No collection history records found."
    var_3 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_3, collection_history_.JsonCollectionHistoryRepository)
    var_4 = var_3.load_all()
    var_5 = collection_history_.format_collection_history_table(entries=var_4)
    assert var_5 == "No collection history records found."
    var_6 = collection_history_.format_collection_history_table(entries=None)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_8, collection_history_.JsonCollectionHistoryRepository)
    var_9 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_9, collection_history_.JsonCollectionHistoryRepository)
    var_10 = var_9.load_all()
    var_11 = collection_history_.format_collection_history_table(entries=var_10)
    assert var_11 == "No collection history records found."
    var_12 = collection_history_.format_collection_history_table(entries=None)
    assert var_12 == "No collection history records found."
    var_13 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_13, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_13.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_13.get_summary_stats()
    var_15 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_15, collection_history_.JsonCollectionHistoryRepository)
    var_16 = var_15.load_all()
    var_17 = collection_history_.format_collection_history_table(entries=var_16)
    assert var_17 == "No collection history records found."
    var_18 = collection_history_.format_collection_history_table(entries=None)
    assert var_18 == "No collection history records found."
    var_19 = var_13.clear_history()
    assert var_19 == 0
    with pytest.raises(CollectionHistoryError):
        var_13.record_retry_outcome(outcome=None)


def test_166():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    with pytest.raises(CollectionHistoryError):
        var_0.record_retry_outcome(outcome=var_0, collected_at=(False, True, -396))


@pytest.mark.xfail(strict=True)
def test_167():
    collection_history_.format_collection_history_table(entries="*u/?Pb-%^H!vtC")


@pytest.mark.xfail(strict=True)
def test_168():
    var_0 = collection_history_.format_collection_history_table(entries=False)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"automated_collection", "error_retry", "scheduled_collection", "csv_import"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"success", "partial", "failed"}
    )
    var_1 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_1, collection_history_.JsonCollectionHistoryRepository)
    var_2 = var_1.load_all()
    var_3 = collection_history_.format_collection_history_table(entries=var_2)
    assert var_3 == "No collection history records found."
    var_4 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_4, collection_history_.JsonCollectionHistoryRepository)
    var_5 = var_4.load_all()
    var_6 = collection_history_.format_collection_history_table(entries=var_5)
    assert var_6 == "No collection history records found."
    var_7 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_7, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_7.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_8 = var_7.clear_history()
    assert var_8 == 0
    var_7.record_activity(
        properties_collected=var_7,
        total_extracted=(-76.78, -955.83),
        sources_evaluated=var_4,
        sources_succeeded=var_8,
    )
