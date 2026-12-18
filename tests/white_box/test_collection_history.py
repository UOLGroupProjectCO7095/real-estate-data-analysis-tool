# ==============================================================================
# File: test/white_box/test_collection_history.py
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
        x = 1797628998554675800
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
    _pynguin_random.seed(1797628998554675800)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797628998554675800)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.mark.xfail(strict=True)
def test_0():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_30 = -1843
    assert var_30 == -1843
    var_0.record_activity(
        properties_collected=var_30,
        total_extracted=-3024,
        target_csv_path=var_30,
        status="Z\nuj@:U.EP!)F",
    )


def test_1():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    with pytest.raises(CollectionHistoryError):
        collection_history_.CollectionHistoryEntry.from_dict(payload={})


@pytest.mark.xfail(strict=True)
def test_2():
    collection_history_.JsonCollectionHistoryRepository(file_path=[])


def test_3():
    var_14 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_14, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_14.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )


@pytest.mark.xfail(strict=True)
def test_4():
    var_0 = collection_history_.JsonCollectionHistoryRepository(file_path="c%|g%F")
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_1 = var_0.load_all()
    var_2 = collection_history_.format_collection_history_report(entries=var_1)
    assert (
        var_2
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    collection_history_.format_collection_history_details(entry=3572)


def test_5():
    var_16 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_16, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_16.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_16.get_summary_stats()


def test_6():
    var_16 = collection_history_.CollectionHistoryManager(repository=False)
    assert isinstance(var_16, collection_history_.CollectionHistoryManager)
    assert var_16.repository is False
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )


def test_7():
    var_16 = collection_history_.CollectionHistoryManager(repository=False)
    assert isinstance(var_16, collection_history_.CollectionHistoryManager)
    assert var_16.repository is False
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    with pytest.raises(CollectionHistoryError):
        var_16.record_csv_import(import_result=-420.67)


def test_8():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_0.get_summary_stats()
    with pytest.raises(CollectionHistoryError):
        var_0.get_history_entry(history_id=306)


def test_9():
    var_21 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_21, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_21.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_22 = "ngK)WX8Te+1-V*0"
    assert var_22 == "ngK)WX8Te+1-V*0"
    with pytest.raises(CollectionHistoryError):
        var_21.get_history_entry(history_id=var_22)


def test_10():
    var_15 = collection_history_.format_collection_history_table(entries=[])
    assert var_15 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )


def test_11():
    var_19 = collection_history_.format_collection_history_report(entries=[])
    assert (
        var_19
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )


@pytest.mark.xfail(strict=True)
def test_12():
    var_10 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_10, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_10.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_61 = 20
    assert var_61 == 20
    var_62 = "xA\r\tJ.cO"
    assert var_62 == "xA\r\tJ.cO"
    var_10.record_activity(
        properties_collected=True,
        sources_failed=var_61,
        status=var_62,
        collected_at=var_62,
    )


@pytest.mark.xfail(strict=True)
def test_13():
    var_15 = collection_history_.format_collection_history_table(entries=[])
    assert var_15 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    collection_history_.CollectionHistoryEntry(
        activity_type=var_15,
        collected_at=var_15,
        collection_date=var_15,
        collection_time=var_15,
        properties_collected=-2827,
        records_persisted=1818,
        sources_evaluated=3137,
        sources_failed=-1536,
        source_names=[],
        history_id=var_15,
    )


def test_14():
    var_10 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_10, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_10.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_13 = var_10.clear_history()
    assert var_13 == 0
    with pytest.raises(CollectionHistoryError):
        collection_history_.CollectionHistoryEntry.from_dict(payload=set())


@pytest.mark.xfail(strict=True)
def test_15():
    var_15 = collection_history_.format_collection_history_table(entries=[])
    assert var_15 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_16 = lambda *args, **kwargs: "m^2<[|^yz=Q"
    var_17 = collection_history_.CollectionHistoryManager(repository=var_16)
    assert isinstance(var_17, collection_history_.CollectionHistoryManager)
    var_18 = 32
    assert var_18 == 32
    var_17.record_activity(
        properties_collected=var_16,
        duplicates_skipped=var_18,
        records_persisted=var_15,
        sources_evaluated=b"?\x9e\x19A\xd7",
        sources_succeeded=var_18,
        sources_failed=True,
        source_names=None,
        target_csv_path=var_17,
        status=var_18,
    )


def test_16():
    var_16 = collection_history_.CollectionHistoryManager(repository=True)
    assert isinstance(var_16, collection_history_.CollectionHistoryManager)
    assert var_16.repository is True
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_17 = "b9x|&\niI`"
    assert var_17 == "b9x|&\niI`"
    var_18 = "M,"
    assert var_18 == "M,"
    var_19 = False
    assert var_19 is False
    var_20 = collection_history_.RetryOutcome(
        failure_id=var_17,
        source_id="hx}{Lc+I`bB$;j2(",
        source_name=var_18,
        attempt_number=b"\x0b\x8c\xd2ev\xc5\xe9\x84\xfc\x1b",
        succeeded=var_19,
        extracted_count=(1672, False),
        new_records_collected=(1013,),
        duplicates_skipped=var_18,
        records_persisted=var_19,
        target_csv_path=var_17,
        status=var_19,
        message=var_17,
    )
    assert var_20 == RetryOutcome(
        failure_id="b9x|&\niI`",
        source_id="hx}{Lc+I`bB$;j2(",
        source_name="M,",
        attempt_number=b"\x0b\x8c\xd2ev\xc5\xe9\x84\xfc\x1b",
        succeeded=False,
        extracted_count=(1672, False),
        new_records_collected=(1013,),
        duplicates_skipped="M,",
        records_persisted=False,
        target_csv_path="b9x|&\niI`",
        status=False,
        message="b9x|&\niI`",
    )
    with pytest.raises(CollectionHistoryError):
        var_16.record_retry_outcome(outcome=var_20)


@pytest.mark.xfail(strict=True)
def test_17():
    collection_history_.format_collection_history_table(
        entries=complex(2748.2964, 2023.7172983)
    )


def test_18():
    var_24 = collection_history_.format_collection_history_report(
        entries=[], summary={", attempt #": 3879.56}
    )
    assert (
        var_24
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nTotal Activities     : 0\nTotal Collected      : 0 (persisted: 0, duplicates_skipped: 0)\nLatest Collection    : None\n----------------------------------------------------------------------\nNo collection history records found.\n======================================================================"
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )


@pytest.mark.xfail(strict=True)
def test_19():
    collection_history_.format_collection_history_table(entries=[0])


def test_20():
    var_3 = '=GL]x628"MJKu+j2p'
    assert var_3 == '=GL]x628"MJKu+j2p'
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_22 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_22, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_22.repository, collection_history_.JsonCollectionHistoryRepository
    )
    with pytest.raises(CollectionHistoryError):
        var_22.record_retry_outcome(outcome=var_22, collected_at=var_3)


def test_21():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_29 = var_0.clear_history()
    assert var_29 == 0


@pytest.mark.xfail(strict=True)
def test_22():
    var_15 = collection_history_.format_collection_history_table(entries=[])
    assert var_15 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_16 = (
        lambda *args, **kwargs: "hx}{Lc+I>`bB$;j2(,Schedule name: ,Extract and report specifications without writing changes to CSV.,https://amberstudent.com/placs/search/leeds-1811055811329 york"
    )
    collection_history_.CollectionHistoryEntry(
        activity_type=var_15,
        collected_at="wf5-B#O:-",
        collection_date=set(),
        collection_time=var_16,
        properties_collected=var_15,
        records_persisted=False,
        sources_succeeded=var_15,
    )


def test_23():
    var_15 = collection_history_.format_collection_history_table(entries=[])
    assert var_15 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_23 = -2856
    assert var_23 == -2856
    var_24 = collection_history_.CollectionHistoryManager(repository=var_23)
    assert isinstance(var_24, collection_history_.CollectionHistoryManager)
    assert var_24.repository == -2856
    var_25 = -1
    assert var_25 == -1
    var_26 = 479
    assert var_26 == 479
    var_27 = collection_history_.CollectionResult(
        sources_evaluated=var_25,
        sources_processed=var_26,
        sources_succeeded=var_23,
        sources_failed=-385,
        total_extracted=var_25,
        duplicates_skipped=None,
        new_records_collected=var_15,
        records_persisted=var_26,
        target_csv_path=b"\xd2V\x9fs\xb4",
        collected_at=b"\r\x891-\x05\x93\xb9{\x0f\xc3\xc8\xdeR\xd2\xbd",
    )
    assert var_27 == CollectionResult(
        sources_evaluated=-1,
        sources_processed=479,
        sources_succeeded=-2856,
        sources_failed=-385,
        total_extracted=-1,
        duplicates_skipped=None,
        new_records_collected="No collection history records found.",
        records_persisted=479,
        target_csv_path=b"\xd2V\x9fs\xb4",
        collected_at=b"\r\x891-\x05\x93\xb9{\x0f\xc3\xc8\xdeR\xd2\xbd",
        source_statuses=[],
        collected_records=[],
    )
    var_28 = "web_scraper.aa.hx}{Lc+I>`bB$;j2("
    assert var_28 == "web_scraper.aa.hx}{Lc+I>`bB$;j2("
    with pytest.raises(CollectionHistoryError):
        var_24.record_collection_result(
            result=var_27, activity_type=var_28, notes=var_15
        )


@pytest.mark.xfail(strict=True)
def test_24():
    var_10 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_10, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_10.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_62 = -2823
    assert var_62 == -2823
    var_63 = "^v5X,(-"
    assert var_63 == "^v5X,(-"
    var_10.record_activity(
        properties_collected=var_10,
        sources_failed=var_62,
        status=var_63,
        collected_at=var_10,
    )


def test_25():
    var_30 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_30, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_30.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_31 = collection_history_.JsonCollectionHistoryRepository
    var_32 = "york"
    assert var_32 == "york"
    var_33 = abs
    var_34 = 3
    assert var_34 == 3
    var_35 = collection_history_.RetryOutcome(
        failure_id=var_31,
        source_id=var_32,
        source_name=complex(24.0, -527.22),
        attempt_number=var_33,
        succeeded=108,
        extracted_count=var_34,
        new_records_collected=var_31,
        duplicates_skipped=var_34,
        records_persisted=var_34,
        target_csv_path=var_33,
        status=var_33,
        message=True,
    )
    assert (
        f"{type(var_35).__module__}.{type(var_35).__qualname__}"
        == "src.collection_error_handler.RetryOutcome"
    )
    assert var_35.source_id == "york"
    assert var_35.source_name == (24 - 527.22j)
    assert var_35.succeeded == 108
    assert var_35.extracted_count == 3
    assert var_35.duplicates_skipped == 3
    assert var_35.records_persisted == 3
    assert var_35.message is True
    with pytest.raises(CollectionHistoryError):
        var_30.record_retry_outcome(outcome=var_35)


def test_26():
    var_20 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_20, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_20.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_21 = "$"
    assert var_21 == "$"
    var_22 = "Saved: scShedule '"
    assert var_22 == "Saved: scShedule '"
    var_23 = 1070
    assert var_23 == 1070
    var_31 = "5a)BdV\x0bk(:k"
    assert var_31 == "5a)BdV\x0bk(:k"
    with pytest.raises(CollectionHistoryError):
        var_20.record_collection_result(
            result=var_20, activity_type=var_31, notes=var_31
        )


def test_27():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_0.list_history()


@pytest.mark.xfail(strict=True)
def test_28():
    var_16 = "xA\r\tJ.cO"
    assert var_16 == "xA\r\tJ.cO"
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_21 = "ntS<)~ZI"
    assert var_21 == "ntS<)~ZI"
    var_24 = -1079
    assert var_24 == -1079
    var_31 = "5$Y)pt_Bd#h"
    assert var_31 == "5$Y)pt_Bd#h"
    var_32 = lambda *args, **kwargs: "r"
    var_33 = "vQt2vB8oe=!"
    assert var_33 == "vQt2vB8oe=!"
    collection_history_.CollectionHistoryEntry(
        activity_type={"--schedule-storage": 3},
        collected_at=var_31,
        collection_date=var_32,
        collection_time=var_32,
        properties_collected=[
            "<D4b:M",
            "%I:%M %p+Path to JSON collection schedules file (default: +error_category",
            766,
        ],
        sources_failed=var_31,
        target_csv_path=var_33,
        status=var_21,
    )


@pytest.mark.xfail(strict=True)
def test_29():
    var_16 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_16, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_16.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_17 = var_16.get_summary_stats()
    var_16.list_history(activity_type=var_17, date_from=var_16, limit=var_17)


def test_30():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_0.list_history()
    var_30 = collection_history_.JsonCollectionHistoryRepository(file_path=None)
    assert isinstance(var_30, collection_history_.JsonCollectionHistoryRepository)
    with pytest.raises(CollectionHistoryError):
        var_0.list_history(
            status="uq;mk(4?#F", date_from=-2682, limit=var_0, newest_first=var_30
        )


def test_31():
    var_63 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_63, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_63.load_all()


def test_32():
    var_0 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_0, collection_history_.JsonCollectionHistoryRepository)
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_1 = var_0.load_all()
    var_0.save_all(entries=var_1)


def test_33():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_30 = -1843
    assert var_30 == -1843
    with pytest.raises(CollectionHistoryError):
        var_0.list_history(limit={-1851, -1499, "_"})


@pytest.mark.xfail(strict=True)
def test_34():
    var_18 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_18, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_18.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_24 = tuple
    var_25 = "york"
    assert var_25 == "york"
    var_27 = 3
    assert var_27 == 3
    var_31 = 1
    assert var_31 == 1
    var_32 = " w((ukl,"
    assert var_32 == " w((ukl,"
    var_33 = collection_history_.CollectionResult(
        sources_evaluated=set(),
        sources_processed=var_27,
        sources_succeeded=True,
        sources_failed=var_27,
        total_extracted=var_25,
        duplicates_skipped=var_18,
        new_records_collected=var_31,
        records_persisted=var_31,
        target_csv_path=var_32,
        collected_at=var_24,
        source_statuses=False,
    )
    assert (
        f"{type(var_33).__module__}.{type(var_33).__qualname__}"
        == "src.data_collection.CollectionResult"
    )
    assert var_33.sources_evaluated == set()
    assert var_33.sources_processed == 3
    assert var_33.sources_succeeded is True
    assert var_33.sources_failed == 3
    assert var_33.total_extracted == "york"
    assert isinstance(
        var_33.duplicates_skipped, collection_history_.CollectionHistoryManager
    )
    assert var_33.new_records_collected == 1
    assert var_33.records_persisted == 1
    assert var_33.target_csv_path == " w((ukl,"
    assert var_33.source_statuses is False
    assert var_33.collected_records == []
    var_18.record_collection_result(result=var_33, notes=var_25)


def test_35():
    var_0 = collection_history_.CollectionHistoryManager(
        repository=b"\xb9\xdb\xff\x18{\x00X\x08>\xe8\x8e\xad\xa7\xc0\x9d\xd7\xfd\xcc\\"
    )
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert (
        var_0.repository
        == b"\xb9\xdb\xff\x18{\x00X\x08>\xe8\x8e\xad\xa7\xc0\x9d\xd7\xfd\xcc\\"
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    with pytest.raises(CollectionHistoryError):
        var_0.get_history_entry(history_id="")


@pytest.mark.xfail(strict=True)
def test_36():
    var_16 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_16, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_16.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_17 = collection_history_.JsonCollectionHistoryRepository
    var_16.list_history(date_from=var_16, newest_first=var_17)


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_0.list_history(date_to=var_0)


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = collection_history_.format_collection_history_table(entries=None)
    assert var_0 == "No collection history records found."
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_6 = "quS>4H*1n% 6bA\x0c6j>"
    assert var_6 == "quS>4H*1n% 6bA\x0c6j>"
    var_7 = collection_history_.JsonCollectionHistoryRepository()
    assert isinstance(var_7, collection_history_.JsonCollectionHistoryRepository)
    var_8 = var_7.load_all()
    var_9 = collection_history_.format_collection_history_report(
        entries=var_8, summary={}
    )
    assert (
        var_9
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nTotal Activities     : 0\nTotal Collected      : 0 (persisted: 0, duplicates_skipped: 0)\nLatest Collection    : None\n----------------------------------------------------------------------\nNo collection history records found.\n======================================================================"
    )
    var_23 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_23, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_23.repository, collection_history_.JsonCollectionHistoryRepository
    )
    var_24 = "^"
    assert var_24 == "^"
    var_7.save_all(entries=["", var_24, var_6])


def test_39():
    var_10 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_10, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_10.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_62 = -2827
    assert var_62 == -2827
    with pytest.raises(CollectionHistoryError):
        var_10.list_history(limit=var_62)


def test_40():
    var_10 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_10, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_10.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_62 = "xA\r\tJ.cO"
    assert var_62 == "xA\r\tJ.cO"
    var_65 = var_10.list_history()
    var_66 = var_10.clear_history()
    assert var_66 == 0
    var_67 = int
    var_68 = collection_history_.CsvImportResult(
        source_path=var_62,
        target_path=var_67,
        records_read=set(),
        records_imported=var_66,
        records=var_65,
    )
    assert (
        f"{type(var_68).__module__}.{type(var_68).__qualname__}"
        == "src.csv_importer.CsvImportResult"
    )
    assert var_68.source_path == "xA\r\tJ.cO"
    assert var_68.records_read == set()
    assert var_68.records_imported == 0
    assert var_68.records == []
    with pytest.raises(CollectionHistoryError):
        var_10.record_csv_import(import_result=var_68)


def test_41():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    var_2 = "xA\r\tJ.cO"
    assert var_2 == "xA\r\tJ.cO"
    var_17 = collection_history_.format_collection_history_report(entries=[])
    assert (
        var_17
        == "======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================"
    )
    var_21 = var_0.list_history()
    var_23 = "l:Rh|\x0c0Y{L\tPoRh{"
    assert var_23 == "l:Rh|\x0c0Y{L\tPoRh{"
    var_24 = -407
    assert var_24 == -407
    var_25 = collection_history_.CsvImportResult(
        source_path=var_23,
        target_path=var_23,
        records_read=var_24,
        records_imported=var_17,
        records=var_21,
    )
    assert var_25 == CsvImportResult(
        source_path="l:Rh|\x0c0Y{L\tPoRh{",
        target_path="l:Rh|\x0c0Y{L\tPoRh{",
        records_read=-407,
        records_imported="======================================================================\n                   PROPERTY COLLECTION HISTORY REPORT                 \n======================================================================\nNo collection history records found.\n======================================================================",
        records=[],
    )
    with pytest.raises(CollectionHistoryError):
        var_0.record_csv_import(import_result=var_25, notes=var_17)


def test_42():
    var_0 = collection_history_.CollectionHistoryManager()
    assert isinstance(var_0, collection_history_.CollectionHistoryManager)
    assert isinstance(
        var_0.repository, collection_history_.JsonCollectionHistoryRepository
    )
    assert collection_history_.VALID_ACTIVITY_TYPES == frozenset(
        {"csv_import", "error_retry", "scheduled_collection", "automated_collection"}
    )
    assert collection_history_.VALID_HISTORY_STATUSES == frozenset(
        {"partial", "success", "failed"}
    )
    with pytest.raises(CollectionHistoryError):
        var_0.list_history(
            activity_type='3w2d+"P?,<9\x0c*4v8O%^', date_from="Ui", date_to=var_0
        )
