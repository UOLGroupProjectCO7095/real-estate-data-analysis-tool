# ==============================================================================
# File: test/black_box/test_collection_error_handler.py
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
        x = 1797625866429387000
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import CollectionRetryError
import sys
import src.collection_error_handler

collection_error_handler_ = sys.modules["src.collection_error_handler"]


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1797625866429387000)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797625866429387000)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)


def test_1():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)


def test_2():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_1.__eq__(other=var_0)
    var_3 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_3)
    var_6 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_6, collection_error_handler_.JsonCollectionErrorRepository)
    var_7 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_7, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_7.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_8 = var_7.list_failures()
    var_6.save_all(failures=var_8)
    collection_error_handler_.format_managed_collection_report(result=var_1)


def test_3():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})


def test_4():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_3)
    var_6 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_6, collection_error_handler_.JsonCollectionErrorRepository)
    var_7 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_7, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_7.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_8 = var_7.list_failures()
    var_6.save_all(failures=var_8)
    var_10 = complex
    var_11 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_10
    )
    var_12 = var_11.__eq__(other=var_10)
    var_13 = -361
    assert var_13 == -361
    var_14 = 3
    assert var_14 == 3
    var_15 = collection_error_handler_.BatchRetryResult(
        retried_at=var_12,
        total_pending=var_10,
        attempted_count=var_12,
        resolved_count=var_13,
        failed_count=var_14,
    )
    assert isinstance(var_15, collection_error_handler_.BatchRetryResult)
    assert var_15.resolved_count == -361
    assert var_15.failed_count == 3
    assert var_15.outcomes == []
    var_16 = var_15.__eq__(other={})
    var_17 = 3010
    assert var_17 == 3010
    var_18 = -691
    assert var_18 == -691
    var_19 = collection_error_handler_.BatchRetryResult(
        retried_at=var_8,
        total_pending=var_15,
        attempted_count=var_16,
        resolved_count=var_17,
        failed_count=var_18,
    )
    assert isinstance(var_19, collection_error_handler_.BatchRetryResult)
    assert var_19.retried_at == []
    assert isinstance(var_19.total_pending, collection_error_handler_.BatchRetryResult)
    assert var_19.resolved_count == 3010
    assert var_19.failed_count == -691
    assert var_19.outcomes == []


def test_5():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)


def test_6():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = collection_error_handler_.format_retry_report(result=var_5)
    assert (
        var_7
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )


def test_7():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = complex
    var_4 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_3
    )
    var_5 = var_4.__eq__(other=var_3)
    var_6 = -361
    assert var_6 == -361
    var_7 = 3
    assert var_7 == 3
    var_8 = collection_error_handler_.BatchRetryResult(
        retried_at=var_5,
        total_pending=var_3,
        attempted_count=var_5,
        resolved_count=var_6,
        failed_count=var_7,
    )
    assert isinstance(var_8, collection_error_handler_.BatchRetryResult)
    assert var_8.resolved_count == -361
    assert var_8.failed_count == 3
    assert var_8.outcomes == []
    var_8.__eq__(other={})
    var_10 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_10)
    var_13 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_13, collection_error_handler_.JsonCollectionErrorRepository)
    var_14 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_14, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_14.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_15 = var_14.list_failures()
    var_13.save_all(failures=var_15)
    var_18 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_18)
    var_21 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_21, collection_error_handler_.JsonCollectionErrorRepository)
    var_22 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_22, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_22.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_23 = var_22.list_failures()
    var_21.save_all(failures=var_23)
    var_25 = complex
    var_26 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_25
    )
    var_27 = var_26.__eq__(other=var_25)
    var_28 = -361
    assert var_28 == -361
    var_29 = 3
    assert var_29 == 3
    var_30 = collection_error_handler_.BatchRetryResult(
        retried_at=var_27,
        total_pending=var_25,
        attempted_count=var_27,
        resolved_count=var_28,
        failed_count=var_29,
    )
    assert isinstance(var_30, collection_error_handler_.BatchRetryResult)
    assert var_30.resolved_count == -361
    assert var_30.failed_count == 3
    assert var_30.outcomes == []
    var_30.__eq__(other={})
    var_32 = collection_error_handler_.format_retry_report(result=var_30)
    assert (
        var_32
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_33 = var_22.clear_resolved()
    assert var_33 == 0


def test_8():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_8 = complex
    var_9 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_8
    )
    var_10 = var_9.__eq__(other=var_8)
    var_11 = -361
    assert var_11 == -361
    var_12 = 3
    assert var_12 == 3
    var_13 = collection_error_handler_.BatchRetryResult(
        retried_at=var_10,
        total_pending=var_8,
        attempted_count=var_10,
        resolved_count=var_11,
        failed_count=var_12,
    )
    assert isinstance(var_13, collection_error_handler_.BatchRetryResult)
    assert var_13.resolved_count == -361
    assert var_13.failed_count == 3
    assert var_13.outcomes == []
    var_13.__eq__(other={})
    var_15 = collection_error_handler_.format_retry_report(result=var_13)
    assert (
        var_15
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_16 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_16)
    var_19 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_19)
    var_22 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_22, collection_error_handler_.JsonCollectionErrorRepository)
    var_23 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_23, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_23.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_24 = var_23.list_failures()
    var_22.save_all(failures=var_24)
    var_26 = var_4.clear_resolved()
    assert var_26 == 0


def test_9():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_7)
    var_10 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_10)
    var_13 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_13, collection_error_handler_.JsonCollectionErrorRepository)
    var_14 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_14, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_14.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_15 = var_14.list_failures()
    var_13.save_all(failures=var_15)
    var_17 = collection_error_handler_.classify_collection_error(error=var_10)
    assert var_17 == "unexpected_error"


def test_10():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_7)
    var_10 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_10)
    var_13 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_13, collection_error_handler_.JsonCollectionErrorRepository)
    var_14 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_14, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_14.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_15 = var_14.list_failures()
    var_13.save_all(failures=var_15)
    var_18 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_18)
    var_21 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_21, collection_error_handler_.JsonCollectionErrorRepository)
    var_22 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_22, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_22.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_23 = var_22.list_failures()
    var_21.save_all(failures=var_23)
    var_25 = complex
    var_26 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_25
    )
    var_27 = var_26.__eq__(other=var_25)
    var_28 = -361
    assert var_28 == -361
    var_29 = 3
    assert var_29 == 3
    var_30 = collection_error_handler_.BatchRetryResult(
        retried_at=var_27,
        total_pending=var_25,
        attempted_count=var_27,
        resolved_count=var_28,
        failed_count=var_29,
    )
    assert isinstance(var_30, collection_error_handler_.BatchRetryResult)
    assert var_30.resolved_count == -361
    assert var_30.failed_count == 3
    assert var_30.outcomes == []
    var_30.__eq__(other={})
    var_32 = collection_error_handler_.format_retry_report(result=var_30)
    assert (
        var_32
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_33 = collection_error_handler_.BatchRetryResult(
        retried_at=var_22,
        total_pending=var_1,
        attempted_count=var_10,
        resolved_count=var_10,
        failed_count=var_13,
    )
    assert isinstance(var_33, collection_error_handler_.BatchRetryResult)
    assert isinstance(
        var_33.retried_at, collection_error_handler_.CollectionErrorManager
    )
    assert isinstance(
        var_33.failed_count, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert var_33.outcomes == []


def test_11():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = complex
    var_4 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_3
    )
    var_5 = var_4.__eq__(other=var_3)
    var_6 = -361
    assert var_6 == -361
    var_7 = 3
    assert var_7 == 3
    var_8 = collection_error_handler_.BatchRetryResult(
        retried_at=var_5,
        total_pending=var_3,
        attempted_count=var_5,
        resolved_count=var_6,
        failed_count=var_7,
    )
    assert isinstance(var_8, collection_error_handler_.BatchRetryResult)
    assert var_8.resolved_count == -361
    assert var_8.failed_count == 3
    assert var_8.outcomes == []
    var_8.__eq__(other={})
    var_10 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_10)
    var_13 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_13, collection_error_handler_.JsonCollectionErrorRepository)
    var_14 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_14, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_14.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_15 = var_14.list_failures()
    var_13.save_all(failures=var_15)
    var_18 = complex
    var_19 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_18
    )
    var_19.__eq__(other=var_18)
    var_21 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_21, collection_error_handler_.JsonCollectionErrorRepository)
    var_22 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_22, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_22.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_23 = var_22.list_failures()
    var_21.save_all(failures=var_23)
    var_25 = complex
    var_26 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_25
    )
    var_27 = var_26.__eq__(other=var_25)
    var_28 = -361
    assert var_28 == -361
    var_29 = 3
    assert var_29 == 3
    var_30 = collection_error_handler_.BatchRetryResult(
        retried_at=var_27,
        total_pending=var_25,
        attempted_count=var_27,
        resolved_count=var_28,
        failed_count=var_29,
    )
    assert isinstance(var_30, collection_error_handler_.BatchRetryResult)
    assert var_30.resolved_count == -361
    assert var_30.failed_count == 3
    assert var_30.outcomes == []
    var_30.__eq__(other={})
    var_32 = collection_error_handler_.format_retry_report(result=var_30)
    assert (
        var_32
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_4.__eq__(other=var_19)


def test_12():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_8 = complex
    var_9 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_8
    )
    var_10 = var_9.__eq__(other=var_8)
    var_11 = -361
    assert var_11 == -361
    var_12 = 3
    assert var_12 == 3
    var_13 = collection_error_handler_.BatchRetryResult(
        retried_at=var_10,
        total_pending=var_8,
        attempted_count=var_10,
        resolved_count=var_11,
        failed_count=var_12,
    )
    assert isinstance(var_13, collection_error_handler_.BatchRetryResult)
    assert var_13.resolved_count == -361
    assert var_13.failed_count == 3
    assert var_13.outcomes == []
    var_13.__eq__(other={})
    var_15 = collection_error_handler_.format_retry_report(result=var_13)
    assert (
        var_15
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_16 = complex
    var_17 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_16
    )
    var_18 = var_17.__eq__(other=var_16)
    var_19 = -361
    assert var_19 == -361
    var_20 = 3
    assert var_20 == 3
    var_21 = collection_error_handler_.BatchRetryResult(
        retried_at=var_18,
        total_pending=var_16,
        attempted_count=var_18,
        resolved_count=var_19,
        failed_count=var_20,
    )
    assert isinstance(var_21, collection_error_handler_.BatchRetryResult)
    assert var_21.resolved_count == -361
    assert var_21.failed_count == 3
    assert var_21.outcomes == []
    var_21.__eq__(other={})
    var_23 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_23)
    var_26 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_26)
    var_29 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_29, collection_error_handler_.JsonCollectionErrorRepository)
    var_30 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_30, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_30.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_31 = var_30.list_failures()
    var_29.save_all(failures=var_31)
    var_4.retry_all_pending(manager=var_12, persist_to_properties_csv=var_26)


def test_13():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = complex
    var_8 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_7
    )
    var_9 = var_8.__eq__(other=var_7)
    var_10 = -361
    assert var_10 == -361
    var_11 = 3
    assert var_11 == 3
    var_12 = collection_error_handler_.BatchRetryResult(
        retried_at=var_9,
        total_pending=var_7,
        attempted_count=var_9,
        resolved_count=var_10,
        failed_count=var_11,
    )
    assert isinstance(var_12, collection_error_handler_.BatchRetryResult)
    assert var_12.resolved_count == -361
    assert var_12.failed_count == 3
    assert var_12.outcomes == []
    var_12.__eq__(other={})
    var_14 = collection_error_handler_.format_retry_report(result=var_12)
    assert (
        var_14
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_15 = complex
    var_16 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_15
    )
    var_17 = var_16.__eq__(other=var_15)
    var_18 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_18, collection_error_handler_.JsonCollectionErrorRepository)
    var_19 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_19, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_19.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_20 = var_19.list_failures()
    var_18.save_all(failures=var_20)
    var_16.__eq__(other=set())
    var_23 = collection_error_handler_.classify_collection_error(error=var_17)
    assert var_23 == "unexpected_error"


def test_14():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_8 = collection_error_handler_.classify_collection_error(error=var_3)
    assert var_8 == "parse_error"


def test_15():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = collection_error_handler_.format_retry_report(result=var_5)
    assert (
        var_7
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_8 = complex
    var_9 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_8
    )
    var_10 = var_9.__eq__(other=var_8)
    var_11 = -361
    assert var_11 == -361
    var_12 = 3
    assert var_12 == 3
    var_13 = collection_error_handler_.BatchRetryResult(
        retried_at=var_10,
        total_pending=var_8,
        attempted_count=var_10,
        resolved_count=var_11,
        failed_count=var_12,
    )
    assert isinstance(var_13, collection_error_handler_.BatchRetryResult)
    assert var_13.resolved_count == -361
    assert var_13.failed_count == 3
    assert var_13.outcomes == []
    var_13.__eq__(other={})
    var_15 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_15)
    var_18 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_18, collection_error_handler_.JsonCollectionErrorRepository)
    var_19 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_19, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_19.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_20 = var_19.list_failures()
    var_18.save_all(failures=var_20)
    var_22 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_22)
    var_25 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_25, collection_error_handler_.JsonCollectionErrorRepository)
    var_26 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_26, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_26.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_27 = var_26.list_failures()
    var_25.save_all(failures=var_27)
    var_30 = collection_error_handler_.classify_collection_error(error=var_25)
    assert var_30 == "parse_error"
    var_31 = var_9.__eq__(other=var_1)
    assert var_31 is True


def test_16():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_7)
    var_10 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_10, collection_error_handler_.JsonCollectionErrorRepository)
    var_11 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_11, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_11.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_12 = var_11.list_failures()
    var_10.save_all(failures=var_12)
    var_15 = collection_error_handler_.classify_collection_error(error=var_10)
    assert var_15 == "parse_error"
    var_16 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_16)
    var_19 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_19, collection_error_handler_.JsonCollectionErrorRepository)
    var_20 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_20, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_20.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_21 = var_20.list_failures()
    var_19.save_all(failures=var_21)
    var_24 = complex
    var_25 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_24
    )
    var_26 = var_25.__eq__(other=var_24)
    var_27 = -361
    assert var_27 == -361
    var_28 = 3
    assert var_28 == 3
    var_29 = collection_error_handler_.BatchRetryResult(
        retried_at=var_26,
        total_pending=var_24,
        attempted_count=var_26,
        resolved_count=var_27,
        failed_count=var_28,
    )
    assert isinstance(var_29, collection_error_handler_.BatchRetryResult)
    assert var_29.resolved_count == -361
    assert var_29.failed_count == 3
    assert var_29.outcomes == []
    var_30 = var_29.__eq__(other={})
    var_31 = collection_error_handler_.format_retry_report(result=var_29)
    assert (
        var_31
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_32 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_32)
    var_29.__eq__(other=var_30)


@pytest.mark.xfail(strict=True)
def test_17():
    collection_error_handler_.JsonCollectionErrorRepository(
        file_path=[".{-dcdP@F0a\nEu@\n"]
    )


@pytest.mark.xfail(strict=True)
def test_18():
    var_0 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_0.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = int
    collection_error_handler_.run_automated_collection(
        source_type=set(), deduplicate=var_1
    )


@pytest.mark.xfail(strict=True)
def test_19():
    var_0 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_0.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_0.get_failure(identifier=())


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_7)
    var_10 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_10)
    var_13 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_13, collection_error_handler_.JsonCollectionErrorRepository)
    var_14 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_14, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_14.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_15 = var_14.list_failures()
    var_13.save_all(failures=var_15)
    var_14.get_failure(identifier=var_7)


@pytest.mark.xfail(strict=True)
def test_21():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_7 = complex
    var_8 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_7
    )
    var_9 = var_8.__eq__(other=var_7)
    var_10 = -361
    assert var_10 == -361
    var_11 = 3
    assert var_11 == 3
    var_12 = collection_error_handler_.BatchRetryResult(
        retried_at=var_9,
        total_pending=var_7,
        attempted_count=var_9,
        resolved_count=var_10,
        failed_count=var_11,
    )
    assert isinstance(var_12, collection_error_handler_.BatchRetryResult)
    assert var_12.resolved_count == -361
    assert var_12.failed_count == 3
    assert var_12.outcomes == []
    var_12.__eq__(other={})
    var_14 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_14)
    var_4.dismiss_failure(identifier=var_0)


@pytest.mark.xfail(strict=True)
def test_22():
    var_0 = collection_error_handler_.CollectionErrorManager(repository=[])
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert var_0.repository == []
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_0.get_failure(identifier=["w{@"])


@pytest.mark.xfail(strict=True)
def test_23():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    collection_error_handler_.EnumDict()


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    collection_error_handler_.run_collection_with_error_handling(
        source_type=var_0,
        target_csv_path=var_2,
        deduplicate={-1029, 1111, "[>na>DE"},
        schedule_name=None,
    )


@pytest.mark.xfail(strict=True)
def test_25():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_8 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_8)
    var_11 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_11, collection_error_handler_.JsonCollectionErrorRepository)
    var_12 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_12, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_12.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_13 = var_12.list_failures()
    var_11.save_all(failures=var_13)
    var_15 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_15)
    var_18 = complex
    var_19 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_18
    )
    var_20 = var_19.__eq__(other=var_18)
    var_21 = -361
    assert var_21 == -361
    var_22 = 3
    assert var_22 == 3
    var_23 = collection_error_handler_.BatchRetryResult(
        retried_at=var_20,
        total_pending=var_18,
        attempted_count=var_20,
        resolved_count=var_21,
        failed_count=var_22,
    )
    assert isinstance(var_23, collection_error_handler_.BatchRetryResult)
    assert var_23.resolved_count == -361
    assert var_23.failed_count == 3
    assert var_23.outcomes == []
    var_23.__eq__(other={})
    var_25 = complex
    var_26 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_25
    )
    var_27 = var_26.__eq__(other=var_25)
    var_28 = -361
    assert var_28 == -361
    var_29 = 3
    assert var_29 == 3
    var_30 = collection_error_handler_.BatchRetryResult(
        retried_at=var_27,
        total_pending=var_25,
        attempted_count=var_27,
        resolved_count=var_28,
        failed_count=var_29,
    )
    assert isinstance(var_30, collection_error_handler_.BatchRetryResult)
    assert var_30.resolved_count == -361
    assert var_30.failed_count == 3
    assert var_30.outcomes == []
    var_30.__eq__(other={})
    var_32 = collection_error_handler_.format_retry_report(result=var_30)
    assert (
        var_32
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_4.get_failure(identifier=complex(2289.8426296, -1115.96879))


@pytest.mark.xfail(strict=True)
def test_26():
    var_0 = -1031.1
    assert var_0 == pytest.approx(-1031.1, abs=0.01, rel=0.01)
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(
        error_manager="resolved", min_reliability=var_0, fetch_fn=()
    )


@pytest.mark.xfail(strict=True)
def test_27():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_7 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_7)
    var_10 = complex
    var_11 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_10
    )
    var_12 = var_11.__eq__(other=var_10)
    var_13 = -361
    assert var_13 == -361
    var_14 = 3
    assert var_14 == 3
    var_15 = collection_error_handler_.BatchRetryResult(
        retried_at=var_12,
        total_pending=var_10,
        attempted_count=var_12,
        resolved_count=var_13,
        failed_count=var_14,
    )
    assert isinstance(var_15, collection_error_handler_.BatchRetryResult)
    assert var_15.resolved_count == -361
    assert var_15.failed_count == 3
    assert var_15.outcomes == []
    var_15.__eq__(other={})
    var_17 = collection_error_handler_.format_retry_report(result=var_15)
    assert (
        var_17
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_18 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_18)
    var_21 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_21, collection_error_handler_.JsonCollectionErrorRepository)
    var_22 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_22, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_22.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_23 = var_22.list_failures()
    var_21.save_all(failures=var_23)
    var_26 = complex
    var_27 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_26
    )
    var_28 = var_27.__eq__(other=var_26)
    var_29 = -361
    assert var_29 == -361
    var_30 = 3
    assert var_30 == 3
    var_31 = collection_error_handler_.BatchRetryResult(
        retried_at=var_28,
        total_pending=var_26,
        attempted_count=var_28,
        resolved_count=var_29,
        failed_count=var_30,
    )
    assert isinstance(var_31, collection_error_handler_.BatchRetryResult)
    assert var_31.resolved_count == -361
    assert var_31.failed_count == 3
    assert var_31.outcomes == []
    var_31.__eq__(other={})
    var_33 = "Invalid choice. Please enter a number from 1 to 13."
    assert var_33 == "Invalid choice. Please enter a number from 1 to 13."
    collection_error_handler_.format_clear_error_message(
        source_name=var_26, error_category="name", raw_error=var_33
    )


@pytest.mark.xfail(strict=True)
def test_28():
    var_0 = -1400.03
    assert var_0 == pytest.approx(-1400.03, abs=0.01, rel=0.01)
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_automated_collection(
        source_type="T.1bY!*Uh", timeout=var_0
    )


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_7)
    var_10 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_10, collection_error_handler_.JsonCollectionErrorRepository)
    var_11 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_11, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_11.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_12 = var_11.list_failures()
    var_10.save_all(failures=var_12)
    var_15 = complex
    var_16 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_15
    )
    var_17 = var_16.__eq__(other=var_15)
    var_18 = -361
    assert var_18 == -361
    var_19 = 3
    assert var_19 == 3
    var_20 = collection_error_handler_.BatchRetryResult(
        retried_at=var_17,
        total_pending=var_15,
        attempted_count=var_17,
        resolved_count=var_18,
        failed_count=var_19,
    )
    assert isinstance(var_20, collection_error_handler_.BatchRetryResult)
    assert var_20.resolved_count == -361
    assert var_20.failed_count == 3
    assert var_20.outcomes == []
    var_20.__eq__(other={})
    var_22 = collection_error_handler_.format_retry_report(result=var_20)
    assert (
        var_22
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_23 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_23)
    var_26 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_26, collection_error_handler_.JsonCollectionErrorRepository)
    var_27 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_27, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_27.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_28 = var_27.list_failures()
    var_26.save_all(failures=var_28)
    var_30 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_30)
    var_27.get_failure(identifier=var_15)


@pytest.mark.xfail(strict=True)
def test_30():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = collection_error_handler_.format_retry_report(result=var_5)
    assert (
        var_7
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_8 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_8, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_8.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_9 = "_MGT pe<a0 \rxyI$"
    assert var_9 == "_MGT pe<a0 \rxyI$"
    var_8.record_failure(
        source_id=var_7,
        source_name=(),
        source_type=var_9,
        error=var_5,
        max_retries=(2918, "urlopen", "I=&Y22E"),
    )


@pytest.mark.xfail(strict=True)
def test_31():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = collection_error_handler_.format_retry_report(result=var_5)
    assert (
        var_7
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    collection_error_handler_.format_retry_report(result=-2659)


@pytest.mark.xfail(strict=True)
def test_32():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_3)
    var_6 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_6, collection_error_handler_.JsonCollectionErrorRepository)
    var_7 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_7, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_7.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_8 = var_7.list_failures()
    var_6.save_all(failures=var_8)
    var_10 = complex
    var_11 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_10
    )
    var_12 = var_11.__eq__(other=var_10)
    var_13 = -361
    assert var_13 == -361
    var_14 = 3
    assert var_14 == 3
    var_15 = collection_error_handler_.BatchRetryResult(
        retried_at=var_12,
        total_pending=var_10,
        attempted_count=var_12,
        resolved_count=var_13,
        failed_count=var_14,
    )
    assert isinstance(var_15, collection_error_handler_.BatchRetryResult)
    assert var_15.resolved_count == -361
    assert var_15.failed_count == 3
    assert var_15.outcomes == []
    var_15.__eq__(other={})
    var_17 = collection_error_handler_.format_retry_report(result=var_15)
    assert (
        var_17
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_18 = "?wF[a<x\r9WI;YjJ,`\x0c"
    assert var_18 == "?wF[a<x\r9WI;YjJ,`\x0c"
    collection_error_handler_.format_clear_error_message(
        source_name=var_8, error_category=var_10, raw_error=var_18
    )


@pytest.mark.xfail(strict=True)
def test_33():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_7)
    var_10 = collection_error_handler_.CollectionErrorManager(
        repository="<\t6Y\n+CttK!+/pm\tsVz"
    )
    assert isinstance(var_10, collection_error_handler_.CollectionErrorManager)
    assert var_10.repository == "<\t6Y\n+CttK!+/pm\tsVz"
    var_10.dismiss_failure(identifier=var_7)


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_8 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_8)
    var_11 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_11, collection_error_handler_.JsonCollectionErrorRepository)
    var_12 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_12, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_12.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_13 = var_12.list_failures()
    var_11.save_all(failures=var_13)
    var_15 = complex
    var_16 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_15
    )
    var_17 = var_16.__eq__(other=var_15)
    var_18 = -361
    assert var_18 == -361
    var_19 = 3
    assert var_19 == 3
    var_20 = collection_error_handler_.BatchRetryResult(
        retried_at=var_17,
        total_pending=var_15,
        attempted_count=var_17,
        resolved_count=var_18,
        failed_count=var_19,
    )
    assert isinstance(var_20, collection_error_handler_.BatchRetryResult)
    assert var_20.resolved_count == -361
    assert var_20.failed_count == 3
    assert var_20.outcomes == []
    var_20.__eq__(other={})
    var_22 = complex
    var_23 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_22
    )
    var_24 = var_23.__eq__(other=var_22)
    var_25 = -361
    assert var_25 == -361
    var_26 = 3
    assert var_26 == 3
    var_27 = collection_error_handler_.BatchRetryResult(
        retried_at=var_24,
        total_pending=var_22,
        attempted_count=var_24,
        resolved_count=var_25,
        failed_count=var_26,
    )
    assert isinstance(var_27, collection_error_handler_.BatchRetryResult)
    assert var_27.resolved_count == -361
    assert var_27.failed_count == 3
    assert var_27.outcomes == []
    var_27.__eq__(other={})
    var_29 = collection_error_handler_.format_retry_report(result=var_27)
    assert (
        var_29
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_12.record_failure(
        source_id=var_20,
        source_name=set(),
        source_location=var_4,
        error={},
        schedule_name=var_15,
        occurred_at="SqEN",
    )


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = collection_error_handler_.format_retry_report(result=var_5)
    assert (
        var_7
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_8 = complex
    var_9 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_8
    )
    var_10 = var_9.__eq__(other=var_8)
    var_11 = -361
    assert var_11 == -361
    var_12 = 3
    assert var_12 == 3
    var_13 = collection_error_handler_.BatchRetryResult(
        retried_at=var_10,
        total_pending=var_8,
        attempted_count=var_10,
        resolved_count=var_11,
        failed_count=var_12,
    )
    assert isinstance(var_13, collection_error_handler_.BatchRetryResult)
    assert var_13.resolved_count == -361
    assert var_13.failed_count == 3
    assert var_13.outcomes == []
    var_13.__eq__(other={})
    var_15 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_15, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_15.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    collection_error_handler_.run_automated_collection(
        manager=-1372, min_reliability=var_15, source_type=None, target_csv_path=()
    )


@pytest.mark.xfail(strict=True)
def test_36():
    collection_error_handler_.BatchRetryResult
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = 1995
    assert var_1 == 1995
    var_2 = "{;'Cp^#gecZp\"H"
    assert var_2 == "{;'Cp^#gecZp\"H"
    collection_error_handler_.load_properties_csv(csv_path=var_1)


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_8 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_8)
    var_11 = complex
    var_12 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_11
    )
    var_13 = var_12.__eq__(other=var_11)
    var_14 = -361
    assert var_14 == -361
    var_15 = 3
    assert var_15 == 3
    var_16 = collection_error_handler_.BatchRetryResult(
        retried_at=var_13,
        total_pending=var_11,
        attempted_count=var_13,
        resolved_count=var_14,
        failed_count=var_15,
    )
    assert isinstance(var_16, collection_error_handler_.BatchRetryResult)
    assert var_16.resolved_count == -361
    assert var_16.failed_count == 3
    assert var_16.outcomes == []
    var_16.__eq__(other={})
    var_18 = complex
    var_19 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_18
    )
    var_20 = var_19.__eq__(other=var_18)
    var_21 = -361
    assert var_21 == -361
    var_22 = 3
    assert var_22 == 3
    var_23 = collection_error_handler_.BatchRetryResult(
        retried_at=var_20,
        total_pending=var_18,
        attempted_count=var_20,
        resolved_count=var_21,
        failed_count=var_22,
    )
    assert isinstance(var_23, collection_error_handler_.BatchRetryResult)
    assert var_23.resolved_count == -361
    assert var_23.failed_count == 3
    assert var_23.outcomes == []
    var_23.__eq__(other={})
    var_25 = collection_error_handler_.format_retry_report(result=var_23)
    assert (
        var_25
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_26 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_26)
    var_29 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_29, collection_error_handler_.JsonCollectionErrorRepository)
    var_30 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_30, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_30.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_31 = var_30.list_failures()
    var_29.save_all(failures=var_31)
    var_30.list_failures(source_id=["T,8 t", False, True])


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_8 = collection_error_handler_.classify_collection_error(error=var_3)
    assert var_8 == "parse_error"
    var_9 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_9)
    var_12 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_12, collection_error_handler_.JsonCollectionErrorRepository)
    var_13 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_13, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_13.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_14 = var_13.list_failures()
    var_12.save_all(failures=var_14)
    collection_error_handler_.format_retry_report(
        result=b"s\xec41\x18\xb5\x9cE\x84\xc2\x92a\xaa\xeb\xd8W\xd3o\xfc"
    )


@pytest.mark.xfail(strict=True)
def test_39():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = collection_error_handler_.format_retry_report(result=var_5)
    assert (
        var_7
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_8 = complex
    var_9 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_8
    )
    var_10 = var_9.__eq__(other=var_8)
    var_11 = -361
    assert var_11 == -361
    var_12 = 3
    assert var_12 == 3
    var_13 = collection_error_handler_.BatchRetryResult(
        retried_at=var_10,
        total_pending=var_8,
        attempted_count=var_10,
        resolved_count=var_11,
        failed_count=var_12,
    )
    assert isinstance(var_13, collection_error_handler_.BatchRetryResult)
    assert var_13.resolved_count == -361
    assert var_13.failed_count == 3
    assert var_13.outcomes == []
    var_13.__eq__(other={})
    var_15 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_15)
    var_18 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_18, collection_error_handler_.JsonCollectionErrorRepository)
    var_19 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_19, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_19.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_20 = var_19.list_failures()
    var_18.save_all(failures=var_20)
    var_23 = collection_error_handler_.classify_collection_error(error=var_18)
    assert var_23 == "parse_error"
    var_24 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_24)
    var_27 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_27, collection_error_handler_.JsonCollectionErrorRepository)
    var_28 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_28, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_28.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_29 = var_28.list_failures()
    var_27.save_all(failures=var_29)
    collection_error_handler_.format_collection_errors_report(
        failures=complex(-305.4032, 29.11)
    )


@pytest.mark.xfail(strict=True)
def test_40():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_3, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_3.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_3.get_failure(identifier=-2007)


@pytest.mark.xfail(strict=True)
def test_41():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = collection_error_handler_.format_retry_report(result=var_5)
    assert (
        var_7
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_8 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_8, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_8.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_8.dismiss_failure(identifier={})


def test_42():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = complex
    var_4 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_3
    )
    var_5 = var_4.__eq__(other=var_3)
    var_6 = -361
    assert var_6 == -361
    var_7 = 3
    assert var_7 == 3
    var_8 = collection_error_handler_.BatchRetryResult(
        retried_at=var_5,
        total_pending=var_3,
        attempted_count=var_5,
        resolved_count=var_6,
        failed_count=var_7,
    )
    assert isinstance(var_8, collection_error_handler_.BatchRetryResult)
    assert var_8.resolved_count == -361
    assert var_8.failed_count == 3
    assert var_8.outcomes == []
    var_8.__eq__(other={})
    var_10 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_10)
    var_13 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_13, collection_error_handler_.JsonCollectionErrorRepository)
    var_14 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_14, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_14.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_15 = var_14.list_failures()
    var_13.save_all(failures=var_15)
    var_18 = collection_error_handler_.classify_collection_error(error=var_13)
    assert var_18 == "parse_error"
    with pytest.raises(CollectionRetryError):
        collection_error_handler_.CollectionFailureRecord.from_dict(payload=1036.71)


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_8 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_8)
    var_11 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_11, collection_error_handler_.JsonCollectionErrorRepository)
    var_12 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_12, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_12.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_13 = var_12.list_failures()
    var_11.save_all(failures=var_13)
    var_15 = complex
    var_16 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_15
    )
    var_17 = var_16.__eq__(other=var_15)
    var_18 = -361
    assert var_18 == -361
    var_19 = 3
    assert var_19 == 3
    var_20 = collection_error_handler_.BatchRetryResult(
        retried_at=var_17,
        total_pending=var_15,
        attempted_count=var_17,
        resolved_count=var_18,
        failed_count=var_19,
    )
    assert isinstance(var_20, collection_error_handler_.BatchRetryResult)
    assert var_20.resolved_count == -361
    assert var_20.failed_count == 3
    assert var_20.outcomes == []
    var_20.__eq__(other={})
    var_22 = True
    assert var_22 is True
    var_23 = 1.0
    assert var_23 == pytest.approx(1.0, abs=0.01, rel=0.01)
    collection_error_handler_.run_collection_with_error_handling(
        min_reliability=var_3, target_csv_path=159, deduplicate=var_22, timeout=var_23
    )


@pytest.mark.xfail(strict=True)
def test_44():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_8 = complex
    var_9 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_8
    )
    var_10 = var_9.__eq__(other=var_8)
    var_11 = -361
    assert var_11 == -361
    var_12 = 3
    assert var_12 == 3
    var_13 = collection_error_handler_.BatchRetryResult(
        retried_at=var_10,
        total_pending=var_8,
        attempted_count=var_10,
        resolved_count=var_11,
        failed_count=var_12,
    )
    assert isinstance(var_13, collection_error_handler_.BatchRetryResult)
    assert var_13.resolved_count == -361
    assert var_13.failed_count == 3
    assert var_13.outcomes == []
    var_13.__eq__(other={})
    var_15 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_15)
    var_18 = "pending_retry"
    assert var_18 == "pending_retry"
    var_4.get_failure(identifier=var_18)


def test_45():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_0
    )
    var_2 = var_1.__eq__(other=var_0)
    var_3 = -361
    assert var_3 == -361
    var_4 = 3
    assert var_4 == 3
    var_5 = collection_error_handler_.BatchRetryResult(
        retried_at=var_2,
        total_pending=var_0,
        attempted_count=var_2,
        resolved_count=var_3,
        failed_count=var_4,
    )
    assert isinstance(var_5, collection_error_handler_.BatchRetryResult)
    assert var_5.resolved_count == -361
    assert var_5.failed_count == 3
    assert var_5.outcomes == []
    var_5.__eq__(other={})
    var_7 = collection_error_handler_.format_retry_report(result=var_5)
    assert (
        var_7
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_8 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_8)
    var_11 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_11, collection_error_handler_.JsonCollectionErrorRepository)
    var_12 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_12, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_12.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_13 = var_12.list_failures()
    var_11.save_all(failures=var_13)
    var_16 = True
    assert var_16 is True
    with pytest.raises(CollectionRetryError):
        var_12.retry_failed_task(
            identifier=var_7, persist_to_properties_csv=var_16, deduplicate=var_16
        )


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = complex
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"permanently_failed", "resolved", "pending_retry"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_0)
    var_3 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_3, collection_error_handler_.JsonCollectionErrorRepository)
    var_4 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_4, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_4.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_5 = var_4.list_failures()
    var_3.save_all(failures=var_5)
    var_8 = collection_error_handler_.classify_collection_error(error=var_3)
    assert var_8 == "parse_error"
    var_9 = complex
    var_10 = collection_error_handler_.run_collection_with_error_handling(
        deduplicate=var_9
    )
    var_11 = var_10.__eq__(other=var_9)
    var_12 = -361
    assert var_12 == -361
    var_13 = 3
    assert var_13 == 3
    var_14 = collection_error_handler_.BatchRetryResult(
        retried_at=var_11,
        total_pending=var_9,
        attempted_count=var_11,
        resolved_count=var_12,
        failed_count=var_13,
    )
    assert isinstance(var_14, collection_error_handler_.BatchRetryResult)
    assert var_14.resolved_count == -361
    assert var_14.failed_count == 3
    assert var_14.outcomes == []
    var_14.__eq__(other={})
    var_16 = collection_error_handler_.format_retry_report(result=var_14)
    assert (
        var_16
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : NotImplemented\nPending Found      : <class 'complex'>\nTasks Attempted    : NotImplemented\nResolved           : -361\nStill Failed       : 3\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_17 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_17)
    var_20 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_20, collection_error_handler_.JsonCollectionErrorRepository)
    var_21 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_21, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_21.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_22 = var_21.list_failures()
    var_20.save_all(failures=var_22)
    var_25 = complex
    collection_error_handler_.run_collection_with_error_handling(deduplicate=var_25)
    collection_error_handler_.format_retry_report(result=var_13)
