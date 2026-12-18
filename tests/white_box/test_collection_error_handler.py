# ==============================================================================
# File: test/white_box/test_collection_error_handler.py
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
        x = 1797625830371626500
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
from src.collection_error_handler import ManagedCollectionResult, RetryOutcome


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1797625830371626500)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797625830371626500)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = collection_error_handler_.ManagedCollectionResult(collection_result=1128.78)
    assert var_0 == ManagedCollectionResult(
        collection_result=1128.78, detected_errors=[], clear_error_messages=[]
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_0.__eq__(other='lt}Ul~2iL}r"e\x0b6LT')
    var_2 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_2, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_2.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    with pytest.raises(CollectionRetryError):
        collection_error_handler_.CollectionFailureRecord.from_dict(payload=set())


def test_1():
    var_0 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_0.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_35 = 675
    assert var_35 == 675


@pytest.mark.xfail(strict=True)
def test_2():
    var_0 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_0.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = "33#0lcUIZ\x0cR~"
    assert var_1 == "33#0lcUIZ\x0cR~"
    var_0.dismiss_failure(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = collection_error_handler_.CollectionErrorManager(
        repository=complex(1987.860658, 2706.1588)
    )
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert var_0.repository == (1987.860658 + 2706.1588j)
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = float
    var_0.dismiss_failure(identifier=var_1)


def test_4():
    var_0 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_0.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = set
    with pytest.raises(CollectionRetryError):
        var_0.record_collection_result(
            collection_result=None, manager=var_1, schedule_name=0.5
        )


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_0.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = var_0.clear_resolved()
    assert var_1 == 0
    collection_error_handler_.format_managed_collection_report(result={})


@pytest.mark.xfail(strict=True)
def test_6():
    collection_error_handler_.run_collection_with_error_handling(
        manager=True, error_manager=1000000.0, source_type=()
    )


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = -2458
    assert var_0 == -2458
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    collection_error_handler_.run_collection_with_error_handling(
        error_manager=[2],
        target_csv_path=b"D\x88\x99C\x80\xba\x13\x82\xee\xf2\xb2\x1a\xaa\xc3\xe8q\xac\xd5",
        max_retries=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_0.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_37 = "Invalid choice. Please enter a number from 1 to 13._Extract and report rec9rds without writing to Data/properties.csv."
    assert (
        var_37
        == "Invalid choice. Please enter a number from 1 to 13._Extract and report rec9rds without writing to Data/properties.csv."
    )
    var_0.record_failure(
        source_id=var_37,
        source_name=var_37,
        source_type=var_37,
        source_location='` K9w/"!|A&8o',
        schedule_name=var_0,
    )


def test_9():
    var_0 = "w$\ng/"
    assert var_0 == "w$\ng/"
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_10 = "Invalid choice. Please enter a number from n1 to 13._Extract and report records without writing to Data/properties.csv."
    assert (
        var_10
        == "Invalid choice. Please enter a number from n1 to 13._Extract and report records without writing to Data/properties.csv."
    )
    var_11 = ""
    assert var_11 == ""
    var_12 = 'q)CWp?}yyN"'
    assert var_12 == 'q)CWp?}yyN"'
    var_13 = True
    assert var_13 is True
    var_14 = -3122.55
    assert var_14 == pytest.approx(-3122.55, abs=0.01, rel=0.01)
    var_15 = collection_error_handler_.classify_collection_error(error=None)
    assert var_15 == "unexpected_error"


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_0.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = var_0.clear_resolved()
    assert var_1 == 0
    var_2 = collection_error_handler_.ManagedCollectionResult
    collection_error_handler_.JsonCollectionErrorRepository(file_path=var_2)


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = "Y"
    assert var_0 == "Y"
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = 633
    assert var_1 == 633
    var_2 = collection_error_handler_.RetryOutcome(
        failure_id=["{#~QIK\t?;?:9.rbZ8cK", 3255],
        source_id=b">OZ\x84\xd5\x8bgG\xb1\xe7",
        source_name=var_0,
        attempt_number=var_1,
        succeeded=(),
        extracted_count=var_1,
        new_records_collected=var_1,
        duplicates_skipped=var_1,
        records_persisted=var_1,
        target_csv_path=var_0,
        status=var_0,
        message=b"\xcc]\xa7Q\xd6\x05\xff\xe9j\xce\x08q \x01\x8f\xff\x14c\x03",
    )
    assert var_2 == RetryOutcome(
        failure_id=["{#~QIK\t?;?:9.rbZ8cK", 3255],
        source_id=b">OZ\x84\xd5\x8bgG\xb1\xe7",
        source_name="Y",
        attempt_number=633,
        succeeded=(),
        extracted_count=633,
        new_records_collected=633,
        duplicates_skipped=633,
        records_persisted=633,
        target_csv_path="Y",
        status="Y",
        message=b"\xcc]\xa7Q\xd6\x05\xff\xe9j\xce\x08q \x01\x8f\xff\x14c\x03",
    )
    var_10 = "w#b'$)p"
    assert var_10 == "w#b'$)p"
    var_11 = "R,"
    assert var_11 == "R,"
    var_27 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_27, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_27.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_27.get_failure(identifier=var_1)


def test_12():
    var_1 = bool
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_2 = -438
    assert var_2 == -438
    var_3 = collection_error_handler_.BatchRetryResult(
        retried_at=var_1,
        total_pending=var_2,
        attempted_count=(),
        resolved_count=var_1,
        failed_count=var_2,
    )
    assert isinstance(var_3, collection_error_handler_.BatchRetryResult)
    assert var_3.total_pending == -438
    assert var_3.attempted_count == ()
    assert var_3.failed_count == -438
    assert var_3.outcomes == []
    var_3.__eq__(other={-2294.52, "nQi L", False})
    var_5 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_5, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_5.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    with pytest.raises(CollectionRetryError):
        var_5.list_failures(status=complex(-257.0146, 1531.44))


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = collection_error_handler_.CollectionErrorManager(repository={})
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert var_0.repository == {}
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_5 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_5, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_5.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    var_6 = 708
    assert var_6 == 708
    var_7 = 2325
    assert var_7 == 2325
    var_8 = "!N!,a^\\'4MM*i:.b@"
    assert var_8 == "!N!,a^\\'4MM*i:.b@"
    var_21 = tuple
    var_22 = -350
    assert var_22 == -350
    var_23 = 1759
    assert var_23 == 1759
    var_24 = collection_error_handler_.BatchRetryResult(
        retried_at=var_21,
        total_pending=None,
        attempted_count=var_22,
        resolved_count=var_23,
        failed_count=[-3567.39],
    )
    assert isinstance(var_24, collection_error_handler_.BatchRetryResult)
    assert var_24.total_pending is None
    assert var_24.attempted_count == -350
    assert var_24.resolved_count == 1759
    assert var_24.failed_count == [-3567.39]
    assert var_24.outcomes == []
    var_25 = collection_error_handler_.format_retry_report(result=var_24)
    assert (
        var_25
        == "======================================================================\n                  COLLECTION RETRY EXECUTION REPORT                   \n======================================================================\nRetried At         : <class 'tuple'>\nPending Found      : None\nTasks Attempted    : -350\nResolved           : 1759\nStill Failed       : [-3567.39]\n----------------------------------------------------------------------\nNo pending failed collection tasks to retry.\n======================================================================"
    )
    var_10 = collection_error_handler_.DataSourceManager()
    assert (
        f"{type(var_10).__module__}.{type(var_10).__qualname__}"
        == "src.data_sources.DataSourceManager"
    )
    assert (
        f"{type(var_10.repository).__module__}.{type(var_10.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5.get_failure(identifier=var_8)


@pytest.mark.xfail(strict=True)
def test_14():
    var_0 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_0.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_1 = "33#0lcUIZ\x0cR~"
    assert var_1 == "33#0lcUIZ\x0cR~"
    var_0.dismiss_failure(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_15():
    var_0 = "w$\ng/"
    assert var_0 == "w$\ng/"
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_16 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_16, collection_error_handler_.JsonCollectionErrorRepository)
    var_17 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_17, collection_error_handler_.JsonCollectionErrorRepository)
    var_18 = -1391
    assert var_18 == -1391
    var_19 = "##yj[pbn_0u16--location8bdf2f9a"
    assert var_19 == "##yj[pbn_0u16--location8bdf2f9a"
    var_20 = 4370
    assert var_20 == 4370
    collection_error_handler_.format_collection_errors_report(failures=var_20)


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = collection_error_handler_.ManagedCollectionResult(collection_result=None)
    assert var_0 == ManagedCollectionResult(
        collection_result=None, detected_errors=[], clear_error_messages=[]
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_0.__eq__(other='lt}Ul~2iL}r"e\x0b6LT')
    var_12 = collection_error_handler_.JsonCollectionErrorRepository()
    assert isinstance(var_12, collection_error_handler_.JsonCollectionErrorRepository)
    var_13 = str
    var_14 = collection_error_handler_.CollectionErrorManager(repository=var_13)
    assert isinstance(var_14, collection_error_handler_.CollectionErrorManager)
    var_12.load_all()
    var_16 = collection_error_handler_.format_collection_errors_report(failures=[])
    assert (
        var_16
        == "======================================================================\n                   COLLECTION ERROR & FAILURE LOG                     \n======================================================================\nNo collection errors recorded.\n======================================================================"
    )
    var_14.dismiss_failure(identifier=var_16)


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = collection_error_handler_.CollectionErrorManager()
    assert isinstance(var_0, collection_error_handler_.CollectionErrorManager)
    assert isinstance(
        var_0.repository, collection_error_handler_.JsonCollectionErrorRepository
    )
    assert collection_error_handler_.VALID_FAILURE_STATUSES == frozenset(
        {"pending_retry", "permanently_failed", "resolved"}
    )
    assert collection_error_handler_.DEFAULT_MAX_RETRIES == 3
    var_37 = "Invalid choice. Please enter a number from 1 to 13._Extract and report rec9rds without writing to Data/properties.csv."
    assert (
        var_37
        == "Invalid choice. Please enter a number from 1 to 13._Extract and report rec9rds without writing to Data/properties.csv."
    )
    var_0.record_failure(
        source_id="$byy)XkQ=z(9TGY>_P", source_name=var_37, source_type="rP;"
    )
    assert collection_error_handler_.CollectionFailureRecord.last_retried_at is None
    assert collection_error_handler_.CollectionFailureRecord.attempt_count == 1
    assert collection_error_handler_.CollectionFailureRecord.max_retries == 3
    assert collection_error_handler_.CollectionFailureRecord.status == "pending_retry"
    assert collection_error_handler_.CollectionFailureRecord.schedule_name is None
    var_59 = "\t9}219rW"
    assert var_59 == "\t9}219rW"
    var_60 = "Jk.yG8pHf ,"
    assert var_60 == "Jk.yG8pHf ,"
    var_61 = "b8x-3)=v"
    assert var_61 == "b8x-3)=v"
    var_62 = -1425
    assert var_62 == -1425
    var_0.record_failure(
        source_id=var_59, source_name=var_60, source_type=var_61, max_retries=var_62
    )
