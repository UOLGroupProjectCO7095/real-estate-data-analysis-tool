# ==============================================================================
# File: test/black_box/test_collection_scheduler.py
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
        x = 1797621922730378000
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import ScheduleError
import sys
import src.collection_scheduler

collection_scheduler_ = sys.modules["src.collection_scheduler"]
from src.collection_scheduler import ScheduledRunRecord, SchedulerCycleResult


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1797621922730378000)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797621922730378000)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []


def test_1():
    var_0 = dict
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_0,
        executed_at=var_1,
        previous_scheduled_at={},
        next_scheduled_at=var_0,
        collection_result=var_1,
        status=var_0,
        message=var_0,
    )
    assert isinstance(var_2, collection_scheduler_.ScheduledRunRecord)
    assert var_2.schedule_id == (-1629.1 + 2879.4j)
    assert var_2.executed_at == ""
    assert var_2.previous_scheduled_at == {}
    assert var_2.collection_result == ""
    var_2.__eq__(other={".2f": True})


def test_2():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )


def test_3():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()


def test_4():
    var_0 = collection_scheduler_.parse_weekdays
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_1,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_1,
        message=var_2,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_name == ""
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_3.next_scheduled_at == ""
    assert var_3.collection_result == [376.53, "num_bedrooms", True]
    assert var_3.status == ""
    assert var_3.message == ""
    var_3.__eq__(other=var_2)


def test_5():
    var_0 = dict
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_0,
        executed_at=var_1,
        previous_scheduled_at={},
        next_scheduled_at=var_0,
        collection_result=var_1,
        status=var_0,
        message=var_0,
    )
    assert isinstance(var_2, collection_scheduler_.ScheduledRunRecord)
    assert var_2.schedule_id == (-1629.1 + 2879.4j)
    assert var_2.executed_at == ""
    assert var_2.previous_scheduled_at == {}
    assert var_2.collection_result == ""
    var_2.__eq__(other={".2f": True})
    var_4 = "&R>-3_\x0bA/WxmN"
    assert var_4 == "&R>-3_\x0bA/WxmN"
    var_5 = 499
    assert var_5 == 499
    var_6 = lambda *args, **kwargs: 86400
    var_7 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_4, total_schedules=var_5, due_count=(), executed_count=var_6
    )
    assert isinstance(var_7, collection_scheduler_.SchedulerCycleResult)
    assert var_7.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_7.total_schedules == 499
    assert var_7.due_count == ()
    assert var_7.runs == []
    assert var_7.upcoming_runs == []
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.list_schedules()
    var_10 = "&R>-3_\x0bA/WxmN"
    assert var_10 == "&R>-3_\x0bA/WxmN"
    var_11 = 499
    assert var_11 == 499
    var_12 = lambda *args, **kwargs: 86400
    var_13 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_10, total_schedules=var_11, due_count=(), executed_count=var_12
    )
    assert isinstance(var_13, collection_scheduler_.SchedulerCycleResult)
    assert var_13.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_13.total_schedules == 499
    assert var_13.due_count == ()
    assert var_13.runs == []
    assert var_13.upcoming_runs == []
    var_14 = collection_scheduler_.parse_weekdays
    var_15 = ""
    assert var_15 == ""
    var_16 = ""
    assert var_16 == ""
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_14,
        schedule_name=var_15,
        executed_at=var_16,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_15,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_15,
        message=var_16,
    )
    assert isinstance(var_17, collection_scheduler_.ScheduledRunRecord)
    assert var_17.schedule_name == ""
    assert var_17.executed_at == ""
    assert var_17.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_17.next_scheduled_at == ""
    assert var_17.collection_result == [376.53, "num_bedrooms", True]
    assert var_17.status == ""
    assert var_17.message == ""
    var_17.__eq__(other=var_16)
    var_8.list_schedules()


def test_6():
    var_0 = collection_scheduler_.parse_weekdays
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_1,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_1,
        message=var_2,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_name == ""
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_3.next_scheduled_at == ""
    assert var_3.collection_result == [376.53, "num_bedrooms", True]
    assert var_3.status == ""
    assert var_3.message == ""
    var_4 = var_3.__eq__(other=var_2)
    var_5 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_5, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_5.repository, collection_scheduler_.JsonScheduleRepository)
    var_5.run_due_collections(
        target_csv_path=var_5,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_7 = "&R>-3_\x0bA/WxmN"
    assert var_7 == "&R>-3_\x0bA/WxmN"
    var_8 = 499
    assert var_8 == 499
    var_9 = lambda *args, **kwargs: 86400
    var_10 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_7, total_schedules=var_8, due_count=(), executed_count=var_9
    )
    assert isinstance(var_10, collection_scheduler_.SchedulerCycleResult)
    assert var_10.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_10.total_schedules == 499
    assert var_10.due_count == ()
    assert var_10.runs == []
    assert var_10.upcoming_runs == []
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_11.list_schedules()
    var_13 = dict
    var_14 = ""
    assert var_14 == ""
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_13,
        executed_at=var_14,
        previous_scheduled_at={},
        next_scheduled_at=var_13,
        collection_result=var_14,
        status=var_13,
        message=var_13,
    )
    assert isinstance(var_15, collection_scheduler_.ScheduledRunRecord)
    assert var_15.schedule_id == (-1629.1 + 2879.4j)
    assert var_15.executed_at == ""
    assert var_15.previous_scheduled_at == {}
    assert var_15.collection_result == ""
    var_15.__eq__(other={".2f": True})
    var_5.run_due_collections(now=None, target_csv_path=var_9, deduplicate=var_4)


def test_7():
    var_0 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_0, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.load_all()


def test_8():
    var_0 = dict
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_0,
        executed_at=var_1,
        previous_scheduled_at={},
        next_scheduled_at=var_0,
        collection_result=var_1,
        status=var_0,
        message=var_0,
    )
    assert isinstance(var_2, collection_scheduler_.ScheduledRunRecord)
    assert var_2.schedule_id == (-1629.1 + 2879.4j)
    assert var_2.executed_at == ""
    assert var_2.previous_scheduled_at == {}
    assert var_2.collection_result == ""
    var_2.__eq__(other={".2f": True})
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
    var_4.load_all()
    var_4.load_all()


def test_9():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = collection_scheduler_.parse_weekdays
    var_7 = ""
    assert var_7 == ""
    var_8 = ""
    assert var_8 == ""
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_6,
        schedule_name=var_7,
        executed_at=var_8,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_7,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_7,
        message=var_8,
    )
    assert isinstance(var_9, collection_scheduler_.ScheduledRunRecord)
    assert var_9.schedule_name == ""
    assert var_9.executed_at == ""
    assert var_9.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_9.next_scheduled_at == ""
    assert var_9.collection_result == [376.53, "num_bedrooms", True]
    assert var_9.status == ""
    assert var_9.message == ""
    var_9.__eq__(other=var_8)
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_11.run_due_collections(
        target_csv_path=var_11,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_13 = dict
    var_14 = ""
    assert var_14 == ""
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_13,
        executed_at=var_14,
        previous_scheduled_at={},
        next_scheduled_at=var_13,
        collection_result=var_14,
        status=var_13,
        message=var_13,
    )
    assert isinstance(var_15, collection_scheduler_.ScheduledRunRecord)
    assert var_15.schedule_id == (-1629.1 + 2879.4j)
    assert var_15.executed_at == ""
    assert var_15.previous_scheduled_at == {}
    assert var_15.collection_result == ""
    var_15.__eq__(other={".2f": True})
    var_17 = dict
    var_18 = ""
    assert var_18 == ""
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_17,
        executed_at=var_18,
        previous_scheduled_at={},
        next_scheduled_at=var_17,
        collection_result=var_18,
        status=var_17,
        message=var_17,
    )
    assert isinstance(var_19, collection_scheduler_.ScheduledRunRecord)
    assert var_19.schedule_id == (-1629.1 + 2879.4j)
    assert var_19.executed_at == ""
    assert var_19.previous_scheduled_at == {}
    assert var_19.collection_result == ""
    var_19.__eq__(other={".2f": True})
    var_21 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_21, collection_scheduler_.JsonScheduleRepository)
    var_21.load_all()
    var_21.load_all()
    var_24 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_24, collection_scheduler_.JsonScheduleRepository)
    var_24.load_all()
    var_26 = "&R>-3_\x0bA/WxmN"
    assert var_26 == "&R>-3_\x0bA/WxmN"
    var_27 = 499
    assert var_27 == 499
    var_28 = lambda *args, **kwargs: 86400
    var_29 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_26, total_schedules=var_27, due_count=(), executed_count=var_28
    )
    assert isinstance(var_29, collection_scheduler_.SchedulerCycleResult)
    assert var_29.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_29.total_schedules == 499
    assert var_29.due_count == ()
    assert var_29.runs == []
    assert var_29.upcoming_runs == []
    var_30 = collection_scheduler_.format_next_schedule_summary(scheduler=var_4)
    assert (
        var_30
        == "======================================================================\n                   NEXT SCHEDULED PROPERTY COLLECTION                 \n======================================================================\nNext Scheduled Run : None (no active upcoming schedules configured)\n======================================================================"
    )


def test_10():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )


def test_11():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
    var_4.load_all()
    var_6 = dict
    var_7 = ""
    assert var_7 == ""
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_6,
        executed_at=var_7,
        previous_scheduled_at={},
        next_scheduled_at=var_6,
        collection_result=var_7,
        status=var_6,
        message=var_6,
    )
    assert isinstance(var_8, collection_scheduler_.ScheduledRunRecord)
    assert var_8.schedule_id == (-1629.1 + 2879.4j)
    assert var_8.executed_at == ""
    assert var_8.previous_scheduled_at == {}
    assert var_8.collection_result == ""
    var_8.__eq__(other={".2f": True})
    var_10 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_10, collection_scheduler_.JsonScheduleRepository)
    var_10.load_all()
    var_10.load_all()
    var_13 = collection_scheduler_.parse_weekdays
    var_14 = ""
    assert var_14 == ""
    var_15 = ""
    assert var_15 == ""
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_13,
        schedule_name=var_14,
        executed_at=var_15,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_14,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_14,
        message=var_15,
    )
    assert isinstance(var_16, collection_scheduler_.ScheduledRunRecord)
    assert var_16.schedule_name == ""
    assert var_16.executed_at == ""
    assert var_16.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_16.next_scheduled_at == ""
    assert var_16.collection_result == [376.53, "num_bedrooms", True]
    assert var_16.status == ""
    assert var_16.message == ""
    var_17 = var_16.__eq__(other=var_15)
    var_18 = "&R>-3_\x0bA/WxmN"
    assert var_18 == "&R>-3_\x0bA/WxmN"
    var_19 = 499
    assert var_19 == 499
    var_20 = lambda *args, **kwargs: 86400
    var_21 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_18, total_schedules=var_19, due_count=(), executed_count=var_20
    )
    assert isinstance(var_21, collection_scheduler_.SchedulerCycleResult)
    assert var_21.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_21.total_schedules == 499
    assert var_21.due_count == ()
    assert var_21.runs == []
    assert var_21.upcoming_runs == []
    var_22 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_22, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_22.repository, collection_scheduler_.JsonScheduleRepository)
    var_22.list_schedules()
    var_24 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_24, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_24.repository, collection_scheduler_.JsonScheduleRepository)
    var_24.run_due_collections(
        target_csv_path=var_24,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_26 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_26, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_26.repository, collection_scheduler_.JsonScheduleRepository)
    var_27 = collection_scheduler_.CollectionScheduler(repository=var_17)
    assert isinstance(var_27, collection_scheduler_.CollectionScheduler)


def test_12():
    var_0 = collection_scheduler_.parse_weekdays
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_1,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_1,
        message=var_2,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_name == ""
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_3.next_scheduled_at == ""
    assert var_3.collection_result == [376.53, "num_bedrooms", True]
    assert var_3.status == ""
    assert var_3.message == ""
    var_3.__eq__(other=var_2)
    var_5 = "&R>-3_\x0bA/WxmN"
    assert var_5 == "&R>-3_\x0bA/WxmN"
    var_6 = 499
    assert var_6 == 499
    var_7 = lambda *args, **kwargs: 86400
    var_8 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_5, total_schedules=var_6, due_count=(), executed_count=var_7
    )
    assert isinstance(var_8, collection_scheduler_.SchedulerCycleResult)
    assert var_8.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_8.total_schedules == 499
    assert var_8.due_count == ()
    assert var_8.runs == []
    assert var_8.upcoming_runs == []
    var_9 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_9, collection_scheduler_.JsonScheduleRepository)
    var_9.load_all()
    var_11 = dict
    var_12 = ""
    assert var_12 == ""
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_11,
        executed_at=var_12,
        previous_scheduled_at={},
        next_scheduled_at=var_11,
        collection_result=var_12,
        status=var_11,
        message=var_11,
    )
    assert isinstance(var_13, collection_scheduler_.ScheduledRunRecord)
    assert var_13.schedule_id == (-1629.1 + 2879.4j)
    assert var_13.executed_at == ""
    assert var_13.previous_scheduled_at == {}
    assert var_13.collection_result == ""
    var_13.__eq__(other={".2f": True})
    var_15 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_15, collection_scheduler_.JsonScheduleRepository)
    var_15.load_all()
    var_15.load_all()
    var_18 = "&R>-3_\x0bA/WxmN"
    assert var_18 == "&R>-3_\x0bA/WxmN"
    var_19 = 499
    assert var_19 == 499
    var_20 = lambda *args, **kwargs: 86400
    var_21 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_18, total_schedules=var_19, due_count=(), executed_count=var_20
    )
    assert isinstance(var_21, collection_scheduler_.SchedulerCycleResult)
    assert var_21.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_21.total_schedules == 499
    assert var_21.due_count == ()
    assert var_21.runs == []
    assert var_21.upcoming_runs == []
    var_22 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_22, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_22.repository, collection_scheduler_.JsonScheduleRepository)
    var_22.list_schedules()
    var_8.__eq__(other=var_20)


def test_13():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = collection_scheduler_.parse_weekdays
    var_7 = ""
    assert var_7 == ""
    var_8 = ""
    assert var_8 == ""
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_6,
        schedule_name=var_7,
        executed_at=var_8,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_7,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_7,
        message=var_8,
    )
    assert isinstance(var_9, collection_scheduler_.ScheduledRunRecord)
    assert var_9.schedule_name == ""
    assert var_9.executed_at == ""
    assert var_9.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_9.next_scheduled_at == ""
    assert var_9.collection_result == [376.53, "num_bedrooms", True]
    assert var_9.status == ""
    assert var_9.message == ""
    var_9.__eq__(other=var_8)
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.run_due_collections(
        target_csv_path=var_12,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_14 = dict
    var_15 = ""
    assert var_15 == ""
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_14,
        executed_at=var_15,
        previous_scheduled_at={},
        next_scheduled_at=var_14,
        collection_result=var_15,
        status=var_14,
        message=var_14,
    )
    assert isinstance(var_16, collection_scheduler_.ScheduledRunRecord)
    assert var_16.schedule_id == (-1629.1 + 2879.4j)
    assert var_16.executed_at == ""
    assert var_16.previous_scheduled_at == {}
    assert var_16.collection_result == ""
    var_16.__eq__(other={".2f": True})
    var_18 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_18, collection_scheduler_.JsonScheduleRepository)
    var_18.load_all()
    var_20 = dict
    var_21 = ""
    assert var_21 == ""
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_20,
        executed_at=var_21,
        previous_scheduled_at={},
        next_scheduled_at=var_20,
        collection_result=var_21,
        status=var_20,
        message=var_20,
    )
    assert isinstance(var_22, collection_scheduler_.ScheduledRunRecord)
    assert var_22.schedule_id == (-1629.1 + 2879.4j)
    assert var_22.executed_at == ""
    assert var_22.previous_scheduled_at == {}
    assert var_22.collection_result == ""
    var_22.__eq__(other={".2f": True})
    var_24 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_24, collection_scheduler_.JsonScheduleRepository)
    var_24.load_all()
    var_24.load_all()
    var_27 = "&R>-3_\x0bA/WxmN"
    assert var_27 == "&R>-3_\x0bA/WxmN"
    var_28 = 499
    assert var_28 == 499
    var_29 = lambda *args, **kwargs: 86400
    var_30 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_27, total_schedules=var_28, due_count=(), executed_count=var_29
    )
    assert isinstance(var_30, collection_scheduler_.SchedulerCycleResult)
    assert var_30.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_30.total_schedules == 499
    assert var_30.due_count == ()
    assert var_30.runs == []
    assert var_30.upcoming_runs == []
    var_31 = 1
    assert var_31 == 1
    var_32 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=(), total_schedules=var_1, due_count=var_28, executed_count=var_31
    )
    assert var_32 == SchedulerCycleResult(
        evaluated_at=(),
        total_schedules=499,
        due_count=499,
        executed_count=1,
        runs=[],
        upcoming_runs=[],
    )


def test_14():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_1)


def test_15():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
    var_4.load_all()
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        target_csv_path=var_6,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_8 = dict
    var_9 = ""
    assert var_9 == ""
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_8,
        executed_at=var_9,
        previous_scheduled_at={},
        next_scheduled_at=var_8,
        collection_result=var_9,
        status=var_8,
        message=var_8,
    )
    assert isinstance(var_10, collection_scheduler_.ScheduledRunRecord)
    assert var_10.schedule_id == (-1629.1 + 2879.4j)
    assert var_10.executed_at == ""
    assert var_10.previous_scheduled_at == {}
    assert var_10.collection_result == ""
    var_10.__eq__(other={".2f": True})
    var_12 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_12, collection_scheduler_.JsonScheduleRepository)
    var_12.load_all()
    var_12.load_all()
    var_15 = dict
    var_16 = ""
    assert var_16 == ""
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_15,
        executed_at=var_16,
        previous_scheduled_at={},
        next_scheduled_at=var_15,
        collection_result=var_16,
        status=var_15,
        message=var_15,
    )
    assert isinstance(var_17, collection_scheduler_.ScheduledRunRecord)
    assert var_17.schedule_id == (-1629.1 + 2879.4j)
    assert var_17.executed_at == ""
    assert var_17.previous_scheduled_at == {}
    assert var_17.collection_result == ""
    var_17.__eq__(other={".2f": True})
    var_19 = "&R>-3_\x0bA/WxmN"
    assert var_19 == "&R>-3_\x0bA/WxmN"
    var_20 = 499
    assert var_20 == 499
    var_21 = lambda *args, **kwargs: 86400
    var_22 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_19, total_schedules=var_20, due_count=(), executed_count=var_21
    )
    assert isinstance(var_22, collection_scheduler_.SchedulerCycleResult)
    assert var_22.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_22.total_schedules == 499
    assert var_22.due_count == ()
    assert var_22.runs == []
    assert var_22.upcoming_runs == []
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.list_schedules()
    var_25 = collection_scheduler_.parse_weekdays
    var_26 = ""
    assert var_26 == ""
    var_27 = ""
    assert var_27 == ""
    var_28 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_25,
        schedule_name=var_26,
        executed_at=var_27,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_26,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_26,
        message=var_27,
    )
    assert isinstance(var_28, collection_scheduler_.ScheduledRunRecord)
    assert var_28.schedule_name == ""
    assert var_28.executed_at == ""
    assert var_28.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_28.next_scheduled_at == ""
    assert var_28.collection_result == [376.53, "num_bedrooms", True]
    assert var_28.status == ""
    assert var_28.message == ""
    var_28.__eq__(other=var_27)
    var_30 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_30, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_30.repository, collection_scheduler_.JsonScheduleRepository)
    var_31 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_31, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_31.repository, collection_scheduler_.JsonScheduleRepository)
    var_32 = var_31.run_due_collections(
        target_csv_path=var_31,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_32)
    collection_scheduler_.parse_weekdays(raw_days=None)


def test_16():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_1)
    var_3 = "&R>-3_\x0bA/WxmN"
    assert var_3 == "&R>-3_\x0bA/WxmN"
    var_4 = 499
    assert var_4 == 499
    var_5 = lambda *args, **kwargs: 86400
    var_6 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_3, total_schedules=var_4, due_count=(), executed_count=var_5
    )
    assert isinstance(var_6, collection_scheduler_.SchedulerCycleResult)
    assert var_6.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_6.total_schedules == 499
    assert var_6.due_count == ()
    assert var_6.runs == []
    assert var_6.upcoming_runs == []
    var_7 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_7, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_7.repository, collection_scheduler_.JsonScheduleRepository)
    var_7.list_schedules()
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.run_due_collections(
        target_csv_path=var_9,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_11 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_11, collection_scheduler_.JsonScheduleRepository)
    var_11.load_all()
    var_13 = "&R>-3_\x0bA/WxmN"
    assert var_13 == "&R>-3_\x0bA/WxmN"
    var_14 = 499
    assert var_14 == 499
    var_15 = lambda *args, **kwargs: 86400
    var_16 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_13, total_schedules=var_14, due_count=(), executed_count=var_15
    )
    assert isinstance(var_16, collection_scheduler_.SchedulerCycleResult)
    assert var_16.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_16.total_schedules == 499
    assert var_16.due_count == ()
    assert var_16.runs == []
    assert var_16.upcoming_runs == []
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
    var_18 = dict
    var_19 = ""
    assert var_19 == ""
    var_20 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_18,
        executed_at=var_19,
        previous_scheduled_at={},
        next_scheduled_at=var_18,
        collection_result=var_19,
        status=var_18,
        message=var_18,
    )
    assert isinstance(var_20, collection_scheduler_.ScheduledRunRecord)
    assert var_20.schedule_id == (-1629.1 + 2879.4j)
    assert var_20.executed_at == ""
    assert var_20.previous_scheduled_at == {}
    assert var_20.collection_result == ""
    var_20.__eq__(other={".2f": True})
    var_22 = dict
    var_23 = ""
    assert var_23 == ""
    var_24 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_22,
        executed_at=var_23,
        previous_scheduled_at={},
        next_scheduled_at=var_22,
        collection_result=var_23,
        status=var_22,
        message=var_22,
    )
    assert isinstance(var_24, collection_scheduler_.ScheduledRunRecord)
    assert var_24.schedule_id == (-1629.1 + 2879.4j)
    assert var_24.executed_at == ""
    assert var_24.previous_scheduled_at == {}
    assert var_24.collection_result == ""
    var_24.__eq__(other={".2f": True})
    var_26 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_26, collection_scheduler_.JsonScheduleRepository)
    var_26.load_all()
    var_26.load_all()
    var_29 = collection_scheduler_.parse_weekdays
    var_30 = ""
    assert var_30 == ""
    var_31 = ""
    assert var_31 == ""
    var_32 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_29,
        schedule_name=var_30,
        executed_at=var_31,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_30,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_30,
        message=var_31,
    )
    assert isinstance(var_32, collection_scheduler_.ScheduledRunRecord)
    assert var_32.schedule_name == ""
    assert var_32.executed_at == ""
    assert var_32.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_32.next_scheduled_at == ""
    assert var_32.collection_result == [376.53, "num_bedrooms", True]
    assert var_32.status == ""
    assert var_32.message == ""
    var_32.__eq__(other=var_31)
    var_34 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_34, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_34.repository, collection_scheduler_.JsonScheduleRepository)


def test_17():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_1, collection_scheduler_.JsonScheduleRepository)
    var_1.load_all()
    var_3 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_3, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_3.repository, collection_scheduler_.JsonScheduleRepository)
    var_4 = var_3.run_due_collections(
        target_csv_path=var_3,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_4)
    var_6 = "&R>-3_\x0bA/WxmN"
    assert var_6 == "&R>-3_\x0bA/WxmN"
    var_7 = 499
    assert var_7 == 499
    var_8 = lambda *args, **kwargs: 86400
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_6, total_schedules=var_7, due_count=(), executed_count=var_8
    )
    assert isinstance(var_9, collection_scheduler_.SchedulerCycleResult)
    assert var_9.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_9.total_schedules == 499
    assert var_9.due_count == ()
    assert var_9.runs == []
    assert var_9.upcoming_runs == []
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        target_csv_path=var_10,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_12 = collection_scheduler_.parse_weekdays
    var_13 = ""
    assert var_13 == ""
    var_14 = ""
    assert var_14 == ""
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_12,
        schedule_name=var_13,
        executed_at=var_14,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_13,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_13,
        message=var_14,
    )
    assert isinstance(var_15, collection_scheduler_.ScheduledRunRecord)
    assert var_15.schedule_name == ""
    assert var_15.executed_at == ""
    assert var_15.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_15.next_scheduled_at == ""
    assert var_15.collection_result == [376.53, "num_bedrooms", True]
    assert var_15.status == ""
    assert var_15.message == ""
    var_15.__eq__(other=var_14)
    var_17 = dict
    var_18 = ""
    assert var_18 == ""
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_17,
        executed_at=var_18,
        previous_scheduled_at={},
        next_scheduled_at=var_17,
        collection_result=var_18,
        status=var_17,
        message=var_17,
    )
    assert isinstance(var_19, collection_scheduler_.ScheduledRunRecord)
    assert var_19.schedule_id == (-1629.1 + 2879.4j)
    assert var_19.executed_at == ""
    assert var_19.previous_scheduled_at == {}
    assert var_19.collection_result == ""
    var_19.__eq__(other={".2f": True})
    var_21 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_21, collection_scheduler_.JsonScheduleRepository)
    var_21.load_all()
    var_21.load_all()
    var_24 = dict
    var_25 = ""
    assert var_25 == ""
    var_26 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_24,
        executed_at=var_25,
        previous_scheduled_at={},
        next_scheduled_at=var_24,
        collection_result=var_25,
        status=var_24,
        message=var_24,
    )
    assert isinstance(var_26, collection_scheduler_.ScheduledRunRecord)
    assert var_26.schedule_id == (-1629.1 + 2879.4j)
    assert var_26.executed_at == ""
    assert var_26.previous_scheduled_at == {}
    assert var_26.collection_result == ""
    var_26.__eq__(other={".2f": True})
    var_28 = "&R>-3_\x0bA/WxmN"
    assert var_28 == "&R>-3_\x0bA/WxmN"
    var_29 = 499
    assert var_29 == 499
    var_30 = lambda *args, **kwargs: 86400
    var_31 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_28, total_schedules=var_29, due_count=(), executed_count=var_30
    )
    assert isinstance(var_31, collection_scheduler_.SchedulerCycleResult)
    assert var_31.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_31.total_schedules == 499
    assert var_31.due_count == ()
    assert var_31.runs == []
    assert var_31.upcoming_runs == []
    var_32 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_32, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_32.repository, collection_scheduler_.JsonScheduleRepository)
    var_32.list_schedules()
    var_34 = True
    assert var_34 is True
    var_0.run_due_collections(persist_to_properties_csv=var_34)


def test_18():
    var_0 = collection_scheduler_.parse_weekdays
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_1,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_1,
        message=var_2,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_name == ""
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_3.next_scheduled_at == ""
    assert var_3.collection_result == [376.53, "num_bedrooms", True]
    assert var_3.status == ""
    assert var_3.message == ""
    var_3.__eq__(other=var_2)
    var_5 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_5, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_5.repository, collection_scheduler_.JsonScheduleRepository)
    var_6 = dict
    var_7 = ""
    assert var_7 == ""
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_6,
        executed_at=var_7,
        previous_scheduled_at={},
        next_scheduled_at=var_6,
        collection_result=var_7,
        status=var_6,
        message=var_6,
    )
    assert isinstance(var_8, collection_scheduler_.ScheduledRunRecord)
    assert var_8.schedule_id == (-1629.1 + 2879.4j)
    assert var_8.executed_at == ""
    assert var_8.previous_scheduled_at == {}
    assert var_8.collection_result == ""
    var_8.__eq__(other={".2f": True})
    var_10 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_10, collection_scheduler_.JsonScheduleRepository)
    var_10.load_all()
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.run_due_collections(
        target_csv_path=var_12,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_14 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_14, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_14.repository, collection_scheduler_.JsonScheduleRepository)
    var_15 = var_14.run_due_collections(
        target_csv_path=var_14,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_15)
    var_17 = "&R>-3_\x0bA/WxmN"
    assert var_17 == "&R>-3_\x0bA/WxmN"
    var_18 = 499
    assert var_18 == 499
    var_19 = lambda *args, **kwargs: 86400
    var_20 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_17, total_schedules=var_18, due_count=(), executed_count=var_19
    )
    assert isinstance(var_20, collection_scheduler_.SchedulerCycleResult)
    assert var_20.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_20.total_schedules == 499
    assert var_20.due_count == ()
    assert var_20.runs == []
    assert var_20.upcoming_runs == []
    var_21 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_21, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_21.repository, collection_scheduler_.JsonScheduleRepository)
    var_21.list_schedules()
    var_23 = dict
    var_24 = ""
    assert var_24 == ""
    var_25 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_23,
        executed_at=var_24,
        previous_scheduled_at={},
        next_scheduled_at=var_23,
        collection_result=var_24,
        status=var_23,
        message=var_23,
    )
    assert isinstance(var_25, collection_scheduler_.ScheduledRunRecord)
    assert var_25.schedule_id == (-1629.1 + 2879.4j)
    assert var_25.executed_at == ""
    assert var_25.previous_scheduled_at == {}
    assert var_25.collection_result == ""
    var_25.__eq__(other={".2f": True})
    var_27 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_27, collection_scheduler_.JsonScheduleRepository)
    var_27.load_all()
    var_27.load_all()
    var_30 = "&R>-3_\x0bA/WxmN"
    assert var_30 == "&R>-3_\x0bA/WxmN"
    var_31 = 499
    assert var_31 == 499
    var_32 = lambda *args, **kwargs: 86400
    var_33 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_30, total_schedules=var_31, due_count=(), executed_count=var_32
    )
    assert isinstance(var_33, collection_scheduler_.SchedulerCycleResult)
    assert var_33.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_33.total_schedules == 499
    assert var_33.due_count == ()
    assert var_33.runs == []
    assert var_33.upcoming_runs == []
    var_5.list_schedules()


def test_19():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_1)
    var_3 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_3, collection_scheduler_.JsonScheduleRepository)
    var_4 = var_3.load_all()
    var_5 = dict
    var_6 = ""
    assert var_6 == ""
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_5,
        executed_at=var_6,
        previous_scheduled_at={},
        next_scheduled_at=var_5,
        collection_result=var_6,
        status=var_5,
        message=var_5,
    )
    assert isinstance(var_7, collection_scheduler_.ScheduledRunRecord)
    assert var_7.schedule_id == (-1629.1 + 2879.4j)
    assert var_7.executed_at == ""
    assert var_7.previous_scheduled_at == {}
    assert var_7.collection_result == ""
    var_7.__eq__(other={".2f": True})
    var_9 = "&R>-3_\x0bA/WxmN"
    assert var_9 == "&R>-3_\x0bA/WxmN"
    var_10 = 499
    assert var_10 == 499
    var_11 = lambda *args, **kwargs: 86400
    var_12 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_9, total_schedules=var_10, due_count=(), executed_count=var_11
    )
    assert isinstance(var_12, collection_scheduler_.SchedulerCycleResult)
    assert var_12.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_12.total_schedules == 499
    assert var_12.due_count == ()
    assert var_12.runs == []
    assert var_12.upcoming_runs == []
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.list_schedules()
    var_15 = collection_scheduler_.format_schedules_table(schedules=var_4)
    assert var_15 == "No collection schedules configured."


def test_20():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
    var_3 = "&R>-3_\x0bA/WxmN"
    assert var_3 == "&R>-3_\x0bA/WxmN"
    var_4 = 499
    assert var_4 == 499
    var_5 = lambda *args, **kwargs: 86400
    var_6 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_3, total_schedules=var_4, due_count=(), executed_count=var_5
    )
    assert isinstance(var_6, collection_scheduler_.SchedulerCycleResult)
    assert var_6.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_6.total_schedules == 499
    assert var_6.due_count == ()
    assert var_6.runs == []
    assert var_6.upcoming_runs == []
    var_7 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_7, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_7.repository, collection_scheduler_.JsonScheduleRepository)
    var_7.list_schedules()
    var_9 = dict
    var_10 = ""
    assert var_10 == ""
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_9,
        executed_at=var_10,
        previous_scheduled_at={},
        next_scheduled_at=var_9,
        collection_result=var_10,
        status=var_9,
        message=var_9,
    )
    assert isinstance(var_11, collection_scheduler_.ScheduledRunRecord)
    assert var_11.schedule_id == (-1629.1 + 2879.4j)
    assert var_11.executed_at == ""
    assert var_11.previous_scheduled_at == {}
    assert var_11.collection_result == ""
    var_11.__eq__(other={".2f": True})
    var_13 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_13, collection_scheduler_.JsonScheduleRepository)
    var_13.load_all()
    var_13.load_all()


def test_21():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_2 = dict
    var_3 = ""
    assert var_3 == ""
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_2,
        executed_at=var_3,
        previous_scheduled_at={},
        next_scheduled_at=var_2,
        collection_result=var_3,
        status=var_2,
        message=var_2,
    )
    assert isinstance(var_4, collection_scheduler_.ScheduledRunRecord)
    assert var_4.schedule_id == (-1629.1 + 2879.4j)
    assert var_4.executed_at == ""
    assert var_4.previous_scheduled_at == {}
    assert var_4.collection_result == ""
    var_4.__eq__(other={".2f": True})
    var_6 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_6, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.load_all()
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.save_all(schedules=var_7)


def test_22():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_2 = "&R>-3_\x0bA/WxmN"
    assert var_2 == "&R>-3_\x0bA/WxmN"
    var_3 = 499
    assert var_3 == 499
    var_4 = lambda *args, **kwargs: 86400
    var_5 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_2, total_schedules=var_3, due_count=(), executed_count=var_4
    )
    assert isinstance(var_5, collection_scheduler_.SchedulerCycleResult)
    assert var_5.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_5.total_schedules == 499
    assert var_5.due_count == ()
    assert var_5.runs == []
    assert var_5.upcoming_runs == []
    var_6 = "L\nl3t"
    assert var_6 == "L\nl3t"
    var_7 = ""
    assert var_7 == ""
    var_8 = "jn({V;W|&Q8"
    assert var_8 == "jn({V;W|&Q8"
    var_9 = "six wr._7:xfc9&$"
    assert var_9 == "six wr._7:xfc9&$"
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_2,
        schedule_name=var_6,
        executed_at=var_7,
        previous_scheduled_at=var_6,
        next_scheduled_at=(0, False),
        collection_result=(),
        status=var_8,
        message=var_9,
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id="&R>-3_\x0bA/WxmN",
        schedule_name="L\nl3t",
        executed_at="",
        previous_scheduled_at="L\nl3t",
        next_scheduled_at=(0, False),
        collection_result=(),
        status="jn({V;W|&Q8",
        message="six wr._7:xfc9&$",
    )
    var_10.__eq__(other=var_7)


def test_23():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=b"t")


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = -1
    assert var_0 == -1
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = -1158
    assert var_1 == -1158
    collection_scheduler_.purge()


@pytest.mark.xfail(strict=True)
def test_25():
    collection_scheduler_.JsonScheduleRepository(
        file_path=b'\xc2\xae\x93~7"\xda\xb8\x91*\xcc\xeed'
    )


def test_26():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    with pytest.raises(ScheduleError):
        var_0.update_schedule(
            identifier=var_1, min_reliability=var_1, source_type=-231.4
        )


@pytest.mark.xfail(strict=True)
def test_27():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.run_due_collections(
        target_csv_path=var_4,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_6 = dict
    var_7 = ""
    assert var_7 == ""
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_6,
        executed_at=var_7,
        previous_scheduled_at={},
        next_scheduled_at=var_6,
        collection_result=var_7,
        status=var_6,
        message=var_6,
    )
    assert isinstance(var_8, collection_scheduler_.ScheduledRunRecord)
    assert var_8.schedule_id == (-1629.1 + 2879.4j)
    assert var_8.executed_at == ""
    assert var_8.previous_scheduled_at == {}
    assert var_8.collection_result == ""
    var_8.__eq__(other={".2f": True})
    var_4.get_schedule(identifier=1000000.0)


def test_28():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_2 = "&R>-3_\x0bA/WxmN"
    assert var_2 == "&R>-3_\x0bA/WxmN"
    var_3 = 499
    assert var_3 == 499
    var_4 = lambda *args, **kwargs: 86400
    var_5 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_2, total_schedules=var_3, due_count=(), executed_count=var_4
    )
    assert isinstance(var_5, collection_scheduler_.SchedulerCycleResult)
    assert var_5.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_5.total_schedules == 499
    assert var_5.due_count == ()
    assert var_5.runs == []
    assert var_5.upcoming_runs == []
    var_6 = "&R>-3_\x0bA/WxmN"
    assert var_6 == "&R>-3_\x0bA/WxmN"
    var_7 = 499
    assert var_7 == 499
    var_8 = lambda *args, **kwargs: 86400
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_6, total_schedules=var_7, due_count=(), executed_count=var_8
    )
    assert isinstance(var_9, collection_scheduler_.SchedulerCycleResult)
    assert var_9.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_9.total_schedules == 499
    assert var_9.due_count == ()
    assert var_9.runs == []
    assert var_9.upcoming_runs == []
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.list_schedules()
    var_12 = collection_scheduler_.parse_weekdays
    var_13 = ""
    assert var_13 == ""
    var_14 = ""
    assert var_14 == ""
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_12,
        schedule_name=var_13,
        executed_at=var_14,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_13,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_13,
        message=var_14,
    )
    assert isinstance(var_15, collection_scheduler_.ScheduledRunRecord)
    assert var_15.schedule_name == ""
    assert var_15.executed_at == ""
    assert var_15.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_15.next_scheduled_at == ""
    assert var_15.collection_result == [376.53, "num_bedrooms", True]
    assert var_15.status == ""
    assert var_15.message == ""
    var_15.__eq__(other=var_14)
    var_17 = dict
    var_18 = ""
    assert var_18 == ""
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_17,
        executed_at=var_18,
        previous_scheduled_at={},
        next_scheduled_at=var_17,
        collection_result=var_18,
        status=var_17,
        message=var_17,
    )
    assert isinstance(var_19, collection_scheduler_.ScheduledRunRecord)
    assert var_19.schedule_id == (-1629.1 + 2879.4j)
    assert var_19.executed_at == ""
    assert var_19.previous_scheduled_at == {}
    assert var_19.collection_result == ""
    var_19.__eq__(other={".2f": True})
    var_21 = "(?:\\s*,\\s*){2,}..Minimum reliability threshold (default: 0.5)."
    assert var_21 == "(?:\\s*,\\s*){2,}..Minimum reliability threshold (default: 0.5)."
    with pytest.raises(ScheduleError):
        var_0.set_schedule(
            name=var_21,
            frequency=complex(-919.1025, 674.971577),
            reference_now="epk\x0ctWgH",
        )


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        target_csv_path=var_6,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_8 = dict
    var_9 = ""
    assert var_9 == ""
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_8,
        executed_at=var_9,
        previous_scheduled_at={},
        next_scheduled_at=var_8,
        collection_result=var_9,
        status=var_8,
        message=var_8,
    )
    assert isinstance(var_10, collection_scheduler_.ScheduledRunRecord)
    assert var_10.schedule_id == (-1629.1 + 2879.4j)
    assert var_10.executed_at == ""
    assert var_10.previous_scheduled_at == {}
    assert var_10.collection_result == ""
    var_10.__eq__(other={".2f": True})
    var_12 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_12, collection_scheduler_.JsonScheduleRepository)
    var_12.save_all(schedules=var_3)


def test_30():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        target_csv_path=var_6,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_8 = "Z+A}Ct;01cZ~jB)W"
    assert var_8 == "Z+A}Ct;01cZ~jB)W"
    with pytest.raises(ScheduleError):
        var_4.update_schedule(identifier=var_8)


def test_31():
    var_0 = dict
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_0,
        executed_at=var_1,
        previous_scheduled_at={},
        next_scheduled_at=var_0,
        collection_result=var_1,
        status=var_0,
        message=var_0,
    )
    assert isinstance(var_2, collection_scheduler_.ScheduledRunRecord)
    assert var_2.schedule_id == (-1629.1 + 2879.4j)
    assert var_2.executed_at == ""
    assert var_2.previous_scheduled_at == {}
    assert var_2.collection_result == ""
    var_2.__eq__(other={".2f": True})
    var_4 = "&R>-3_\x0bA/WxmN"
    assert var_4 == "&R>-3_\x0bA/WxmN"
    var_5 = 499
    assert var_5 == 499
    var_6 = lambda *args, **kwargs: 86400
    var_7 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_4, total_schedules=var_5, due_count=(), executed_count=var_6
    )
    assert isinstance(var_7, collection_scheduler_.SchedulerCycleResult)
    assert var_7.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_7.total_schedules == 499
    assert var_7.due_count == ()
    assert var_7.runs == []
    assert var_7.upcoming_runs == []
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.list_schedules()
    var_10 = collection_scheduler_.parse_weekdays
    var_11 = ""
    assert var_11 == ""
    var_12 = ""
    assert var_12 == ""
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_10,
        schedule_name=var_11,
        executed_at=var_12,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_11,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_11,
        message=var_12,
    )
    assert isinstance(var_13, collection_scheduler_.ScheduledRunRecord)
    assert var_13.schedule_name == ""
    assert var_13.executed_at == ""
    assert var_13.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_13.next_scheduled_at == ""
    assert var_13.collection_result == [376.53, "num_bedrooms", True]
    assert var_13.status == ""
    assert var_13.message == ""
    var_13.__eq__(other=var_12)
    var_15 = "&R>-3_\x0bA/WxmN"
    assert var_15 == "&R>-3_\x0bA/WxmN"
    var_16 = 499
    assert var_16 == 499
    var_17 = lambda *args, **kwargs: 86400
    var_18 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_15, total_schedules=var_16, due_count=(), executed_count=var_17
    )
    assert isinstance(var_18, collection_scheduler_.SchedulerCycleResult)
    assert var_18.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_18.total_schedules == 499
    assert var_18.due_count == ()
    assert var_18.runs == []
    assert var_18.upcoming_runs == []
    with pytest.raises(ScheduleError):
        var_8.update_schedule(
            identifier=var_11,
            days_of_week=complex(-1049.7340909, 4149.453),
            reference_now=var_1,
        )


def test_32():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_dates(raw_dates=var_0)


def test_33():
    var_0 = collection_scheduler_.parse_weekdays
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_1,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_1,
        message=var_2,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_name == ""
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_3.next_scheduled_at == ""
    assert var_3.collection_result == [376.53, "num_bedrooms", True]
    assert var_3.status == ""
    assert var_3.message == ""
    var_3.__eq__(other=var_2)
    var_5 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_5, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_5.repository, collection_scheduler_.JsonScheduleRepository)
    var_5.run_due_collections(
        target_csv_path=var_5,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_7 = "&R>-3_\x0bA/WxmN"
    assert var_7 == "&R>-3_\x0bA/WxmN"
    var_8 = 499
    assert var_8 == 499
    var_9 = lambda *args, **kwargs: 86400
    var_10 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_7, total_schedules=var_8, due_count=(), executed_count=var_9
    )
    assert isinstance(var_10, collection_scheduler_.SchedulerCycleResult)
    assert var_10.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_10.total_schedules == 499
    assert var_10.due_count == ()
    assert var_10.runs == []
    assert var_10.upcoming_runs == []
    var_11 = "&R>-3_\x0bA/WxmN"
    assert var_11 == "&R>-3_\x0bA/WxmN"
    var_12 = 499
    assert var_12 == 499
    var_13 = lambda *args, **kwargs: 86400
    var_14 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_11, total_schedules=var_12, due_count=(), executed_count=var_13
    )
    assert isinstance(var_14, collection_scheduler_.SchedulerCycleResult)
    assert var_14.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_14.total_schedules == 499
    assert var_14.due_count == ()
    assert var_14.runs == []
    assert var_14.upcoming_runs == []
    var_15 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_15, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_15.repository, collection_scheduler_.JsonScheduleRepository)
    var_15.list_schedules()
    var_17 = dict
    var_18 = ""
    assert var_18 == ""
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_17,
        executed_at=var_18,
        previous_scheduled_at={},
        next_scheduled_at=var_17,
        collection_result=var_18,
        status=var_17,
        message=var_17,
    )
    assert isinstance(var_19, collection_scheduler_.ScheduledRunRecord)
    assert var_19.schedule_id == (-1629.1 + 2879.4j)
    assert var_19.executed_at == ""
    assert var_19.previous_scheduled_at == {}
    assert var_19.collection_result == ""
    var_19.__eq__(other={".2f": True})
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_time(
            raw_time=b"(\xf9\x84\xb1\x9f\xfe\xe6.\xc2\x84O\x83\x13\xf9\xc0\xfa\x91\x8d"
        )


@pytest.mark.xfail(strict=True)
def test_34():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = dict
    var_5 = ""
    assert var_5 == ""
    var_6 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_4,
        executed_at=var_5,
        previous_scheduled_at={},
        next_scheduled_at=var_4,
        collection_result=var_5,
        status=var_4,
        message=var_4,
    )
    assert isinstance(var_6, collection_scheduler_.ScheduledRunRecord)
    assert var_6.schedule_id == (-1629.1 + 2879.4j)
    assert var_6.executed_at == ""
    assert var_6.previous_scheduled_at == {}
    assert var_6.collection_result == ""
    var_6.__eq__(other={".2f": True})
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        target_csv_path=var_8,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_2)


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_2 = "&R>-3_\x0bA/WxmN"
    assert var_2 == "&R>-3_\x0bA/WxmN"
    var_3 = 499
    assert var_3 == 499
    var_4 = lambda *args, **kwargs: 86400
    var_5 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_2, total_schedules=var_3, due_count=(), executed_count=var_4
    )
    assert isinstance(var_5, collection_scheduler_.SchedulerCycleResult)
    assert var_5.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_5.total_schedules == 499
    assert var_5.due_count == ()
    assert var_5.runs == []
    assert var_5.upcoming_runs == []
    var_6 = "&R>-3_\x0bA/WxmN"
    assert var_6 == "&R>-3_\x0bA/WxmN"
    var_7 = 499
    assert var_7 == 499
    var_8 = lambda *args, **kwargs: 86400
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_6, total_schedules=var_7, due_count=(), executed_count=var_8
    )
    assert isinstance(var_9, collection_scheduler_.SchedulerCycleResult)
    assert var_9.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_9.total_schedules == 499
    assert var_9.due_count == ()
    assert var_9.runs == []
    assert var_9.upcoming_runs == []
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.list_schedules()
    var_12 = collection_scheduler_.parse_weekdays
    var_13 = ""
    assert var_13 == ""
    var_14 = ""
    assert var_14 == ""
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_12,
        schedule_name=var_13,
        executed_at=var_14,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_13,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_13,
        message=var_14,
    )
    assert isinstance(var_15, collection_scheduler_.ScheduledRunRecord)
    assert var_15.schedule_name == ""
    assert var_15.executed_at == ""
    assert var_15.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_15.next_scheduled_at == ""
    assert var_15.collection_result == [376.53, "num_bedrooms", True]
    assert var_15.status == ""
    assert var_15.message == ""
    var_15.__eq__(other=var_14)
    var_17 = dict
    var_18 = ""
    assert var_18 == ""
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_17,
        executed_at=var_18,
        previous_scheduled_at={},
        next_scheduled_at=var_17,
        collection_result=var_18,
        status=var_17,
        message=var_17,
    )
    assert isinstance(var_19, collection_scheduler_.ScheduledRunRecord)
    assert var_19.schedule_id == (-1629.1 + 2879.4j)
    assert var_19.executed_at == ""
    assert var_19.previous_scheduled_at == {}
    assert var_19.collection_result == ""
    var_19.__eq__(other={".2f": True})
    var_0.remove_schedule(identifier=var_7)


@pytest.mark.xfail(strict=True)
def test_36():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = collection_scheduler_.parse_weekdays
    var_7 = ""
    assert var_7 == ""
    var_8 = ""
    assert var_8 == ""
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_6,
        schedule_name=var_7,
        executed_at=var_8,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_7,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_7,
        message=var_8,
    )
    assert isinstance(var_9, collection_scheduler_.ScheduledRunRecord)
    assert var_9.schedule_name == ""
    assert var_9.executed_at == ""
    assert var_9.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_9.next_scheduled_at == ""
    assert var_9.collection_result == [376.53, "num_bedrooms", True]
    assert var_9.status == ""
    assert var_9.message == ""
    var_9.__eq__(other=var_8)
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_11.run_due_collections(
        target_csv_path=var_11,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_13 = dict
    var_14 = ""
    assert var_14 == ""
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_13,
        executed_at=var_14,
        previous_scheduled_at={},
        next_scheduled_at=var_13,
        collection_result=var_14,
        status=var_13,
        message=var_13,
    )
    assert isinstance(var_15, collection_scheduler_.ScheduledRunRecord)
    assert var_15.schedule_id == (-1629.1 + 2879.4j)
    assert var_15.executed_at == ""
    assert var_15.previous_scheduled_at == {}
    assert var_15.collection_result == ""
    var_15.__eq__(other={".2f": True})
    var_17 = "/Fbv"
    assert var_17 == "/Fbv"
    var_4.get_schedule(identifier=var_17)


@pytest.mark.xfail(strict=True)
def test_37():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_2 = "&R>-3_\x0bA/WxmN"
    assert var_2 == "&R>-3_\x0bA/WxmN"
    var_3 = 499
    assert var_3 == 499
    var_4 = lambda *args, **kwargs: 86400
    var_5 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_2, total_schedules=var_3, due_count=(), executed_count=var_4
    )
    assert isinstance(var_5, collection_scheduler_.SchedulerCycleResult)
    assert var_5.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_5.total_schedules == 499
    assert var_5.due_count == ()
    assert var_5.runs == []
    assert var_5.upcoming_runs == []
    var_6 = "&R>-3_\x0bA/WxmN"
    assert var_6 == "&R>-3_\x0bA/WxmN"
    var_7 = 499
    assert var_7 == 499
    var_8 = lambda *args, **kwargs: 86400
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_6, total_schedules=var_7, due_count=(), executed_count=var_8
    )
    assert isinstance(var_9, collection_scheduler_.SchedulerCycleResult)
    assert var_9.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_9.total_schedules == 499
    assert var_9.due_count == ()
    assert var_9.runs == []
    assert var_9.upcoming_runs == []
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.list_schedules()
    var_12 = "Dq\x0ctfZ3"
    assert var_12 == "Dq\x0ctfZ3"
    var_0.run_schedule_now(identifier=var_12, now=var_4)


def test_38():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    with pytest.raises(ScheduleError):
        var_0.set_schedule(
            name=var_1, run_time=var_0, day_of_month=var_1, min_reliability="bungalow"
        )


def test_39():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        target_csv_path=var_6,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_8 = collection_scheduler_.parse_weekdays
    var_9 = ""
    assert var_9 == ""
    var_10 = ""
    assert var_10 == ""
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_8,
        schedule_name=var_9,
        executed_at=var_10,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_9,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_9,
        message=var_10,
    )
    assert isinstance(var_11, collection_scheduler_.ScheduledRunRecord)
    assert var_11.schedule_name == ""
    assert var_11.executed_at == ""
    assert var_11.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_11.next_scheduled_at == ""
    assert var_11.collection_result == [376.53, "num_bedrooms", True]
    assert var_11.status == ""
    assert var_11.message == ""
    var_11.__eq__(other=var_10)
    var_13 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_13, collection_scheduler_.JsonScheduleRepository)
    var_13.load_all()
    var_15 = dict
    var_16 = ""
    assert var_16 == ""
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_15,
        executed_at=var_16,
        previous_scheduled_at={},
        next_scheduled_at=var_15,
        collection_result=var_16,
        status=var_15,
        message=var_15,
    )
    assert isinstance(var_17, collection_scheduler_.ScheduledRunRecord)
    assert var_17.schedule_id == (-1629.1 + 2879.4j)
    assert var_17.executed_at == ""
    assert var_17.previous_scheduled_at == {}
    assert var_17.collection_result == ""
    var_17.__eq__(other={".2f": True})
    var_19 = "&R>-3_\x0bA/WxmN"
    assert var_19 == "&R>-3_\x0bA/WxmN"
    var_20 = 499
    assert var_20 == 499
    var_21 = lambda *args, **kwargs: 86400
    var_22 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_19, total_schedules=var_20, due_count=(), executed_count=var_21
    )
    assert isinstance(var_22, collection_scheduler_.SchedulerCycleResult)
    assert var_22.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_22.total_schedules == 499
    assert var_22.due_count == ()
    assert var_22.runs == []
    assert var_22.upcoming_runs == []
    var_17.__eq__(other=var_21)


def test_40():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = "&R>-3_\x0bA/WxmN"
    assert var_6 == "&R>-3_\x0bA/WxmN"
    var_7 = 499
    assert var_7 == 499
    var_8 = lambda *args, **kwargs: 86400
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_6, total_schedules=var_7, due_count=(), executed_count=var_8
    )
    assert isinstance(var_9, collection_scheduler_.SchedulerCycleResult)
    assert var_9.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_9.total_schedules == 499
    assert var_9.due_count == ()
    assert var_9.runs == []
    assert var_9.upcoming_runs == []
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        target_csv_path=var_10,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_12 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_12, collection_scheduler_.JsonScheduleRepository)
    var_12.load_all()
    with pytest.raises(ScheduleError):
        collection_scheduler_.CollectionSchedule.from_dict(payload=var_3)


def test_41():
    var_0 = collection_scheduler_.parse_weekdays
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_1,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_1,
        message=var_2,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_name == ""
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_3.next_scheduled_at == ""
    assert var_3.collection_result == [376.53, "num_bedrooms", True]
    assert var_3.status == ""
    assert var_3.message == ""
    var_3.__eq__(other=var_2)
    var_5 = "&R>-3_\x0bA/WxmN"
    assert var_5 == "&R>-3_\x0bA/WxmN"
    var_6 = 499
    assert var_6 == 499
    var_7 = lambda *args, **kwargs: 86400
    var_8 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_5, total_schedules=var_6, due_count=(), executed_count=var_7
    )
    assert isinstance(var_8, collection_scheduler_.SchedulerCycleResult)
    assert var_8.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_8.total_schedules == 499
    assert var_8.due_count == ()
    assert var_8.runs == []
    assert var_8.upcoming_runs == []
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.list_schedules()
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=var_0)


def test_42():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    with pytest.raises(ScheduleError):
        var_0.update_schedule(
            identifier=b"t",
            scheduled_dates=var_0,
            days_of_week=complex(-438.0, -943.0),
            reference_now=b"GQ\t\xf4\x9d\x93\x88jX",
        )


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = "l)^~"
    assert var_0 == "l)^~"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    collection_scheduler_.CollectionSchedule(
        name=var_0,
        frequency="Wr._7:XFc9&$",
        run_time=var_0,
        start_date=var_0,
        schedule_id=b"w\xc9\xea\xb8J\xf4\xee\x81[\xcc|\xed{\xcf$\xb1",
    )


def test_44():
    var_0 = collection_scheduler_.parse_weekdays
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_1,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_1,
        message=var_2,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_name == ""
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_3.next_scheduled_at == ""
    assert var_3.collection_result == [376.53, "num_bedrooms", True]
    assert var_3.status == ""
    assert var_3.message == ""
    var_3.__eq__(other=var_2)
    var_5 = dict
    var_6 = ""
    assert var_6 == ""
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_5,
        executed_at=var_6,
        previous_scheduled_at={},
        next_scheduled_at=var_5,
        collection_result=var_6,
        status=var_5,
        message=var_5,
    )
    assert isinstance(var_7, collection_scheduler_.ScheduledRunRecord)
    assert var_7.schedule_id == (-1629.1 + 2879.4j)
    assert var_7.executed_at == ""
    assert var_7.previous_scheduled_at == {}
    assert var_7.collection_result == ""
    var_7.__eq__(other={".2f": True})
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_date(raw_date=var_0)


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = collection_scheduler_.parse_weekdays
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_1,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_1,
        message=var_2,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_name == ""
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_3.next_scheduled_at == ""
    assert var_3.collection_result == [376.53, "num_bedrooms", True]
    assert var_3.status == ""
    assert var_3.message == ""
    var_3.__eq__(other=var_2)
    var_5 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_5, collection_scheduler_.JsonScheduleRepository)
    var_5.load_all()
    collection_scheduler_.CollectionSchedule(
        name=None, start_date=var_0, schedule_id=var_0, last_run_at=var_0
    )


@pytest.mark.xfail(strict=True)
def test_46():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.parse_weekdays
    var_5 = collection_scheduler_.CollectionScheduler(repository=var_4)
    assert isinstance(var_5, collection_scheduler_.CollectionScheduler)
    var_5.get_schedule(identifier=complex(-431.0, -1964.8))


def test_47():
    var_0 = collection_scheduler_.parse_weekdays
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_1,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_1,
        message=var_2,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_name == ""
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_3.next_scheduled_at == ""
    assert var_3.collection_result == [376.53, "num_bedrooms", True]
    assert var_3.status == ""
    assert var_3.message == ""
    var_3.__eq__(other=var_2)
    var_5 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_5, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_5.repository, collection_scheduler_.JsonScheduleRepository)
    var_5.run_due_collections(
        target_csv_path=var_5,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_7 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_7, collection_scheduler_.JsonScheduleRepository)
    var_7.load_all()
    var_9 = dict
    var_10 = ""
    assert var_10 == ""
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_9,
        executed_at=var_10,
        previous_scheduled_at={},
        next_scheduled_at=var_9,
        collection_result=var_10,
        status=var_9,
        message=var_9,
    )
    assert isinstance(var_11, collection_scheduler_.ScheduledRunRecord)
    assert var_11.schedule_id == (-1629.1 + 2879.4j)
    assert var_11.executed_at == ""
    assert var_11.previous_scheduled_at == {}
    assert var_11.collection_result == ""
    var_11.__eq__(other={".2f": True})
    var_13 = "&R>-3_\x0bA/WxmN"
    assert var_13 == "&R>-3_\x0bA/WxmN"
    var_14 = 499
    assert var_14 == 499
    var_15 = lambda *args, **kwargs: 86400
    var_16 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_13, total_schedules=var_14, due_count=(), executed_count=var_15
    )
    assert isinstance(var_16, collection_scheduler_.SchedulerCycleResult)
    assert var_16.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_16.total_schedules == 499
    assert var_16.due_count == ()
    assert var_16.runs == []
    assert var_16.upcoming_runs == []
    var_17 = dict
    var_18 = ""
    assert var_18 == ""
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_17,
        executed_at=var_18,
        previous_scheduled_at={},
        next_scheduled_at=var_17,
        collection_result=var_18,
        status=var_17,
        message=var_17,
    )
    assert isinstance(var_19, collection_scheduler_.ScheduledRunRecord)
    assert var_19.schedule_id == (-1629.1 + 2879.4j)
    assert var_19.executed_at == ""
    assert var_19.previous_scheduled_at == {}
    assert var_19.collection_result == ""
    var_19.__eq__(other={".2f": True})
    var_21 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_21, collection_scheduler_.JsonScheduleRepository)
    var_21.load_all()
    var_21.load_all()
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_dates(raw_dates=var_14)


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = collection_scheduler_.parse_weekdays
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_1,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_1,
        message=var_2,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_name == ""
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_3.next_scheduled_at == ""
    assert var_3.collection_result == [376.53, "num_bedrooms", True]
    assert var_3.status == ""
    assert var_3.message == ""
    var_3.__eq__(other=var_2)
    var_5 = dict
    var_6 = ""
    assert var_6 == ""
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_5,
        executed_at=var_6,
        previous_scheduled_at={},
        next_scheduled_at=var_5,
        collection_result=var_6,
        status=var_5,
        message=var_5,
    )
    assert isinstance(var_7, collection_scheduler_.ScheduledRunRecord)
    assert var_7.schedule_id == (-1629.1 + 2879.4j)
    assert var_7.executed_at == ""
    assert var_7.previous_scheduled_at == {}
    assert var_7.collection_result == ""
    var_7.__eq__(other={".2f": True})
    var_9 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_9, collection_scheduler_.JsonScheduleRepository)
    var_9.load_all()
    var_9.load_all()
    var_12 = dict
    var_13 = ""
    assert var_13 == ""
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_12,
        executed_at=var_13,
        previous_scheduled_at={},
        next_scheduled_at=var_12,
        collection_result=var_13,
        status=var_12,
        message=var_12,
    )
    assert isinstance(var_14, collection_scheduler_.ScheduledRunRecord)
    assert var_14.schedule_id == (-1629.1 + 2879.4j)
    assert var_14.executed_at == ""
    assert var_14.previous_scheduled_at == {}
    assert var_14.collection_result == ""
    var_14.__eq__(other={".2f": True})
    var_16 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_16, collection_scheduler_.JsonScheduleRepository)
    var_16.load_all()
    var_18 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_18, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_18.repository, collection_scheduler_.JsonScheduleRepository)
    var_18.run_due_collections(
        target_csv_path=var_18,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_20 = "&R>-3_\x0bA/WxmN"
    assert var_20 == "&R>-3_\x0bA/WxmN"
    var_21 = 499
    assert var_21 == 499
    var_22 = lambda *args, **kwargs: 86400
    var_23 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_20, total_schedules=var_21, due_count=(), executed_count=var_22
    )
    assert isinstance(var_23, collection_scheduler_.SchedulerCycleResult)
    assert var_23.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_23.total_schedules == 499
    assert var_23.due_count == ()
    assert var_23.runs == []
    assert var_23.upcoming_runs == []
    var_24 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_24, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_24.repository, collection_scheduler_.JsonScheduleRepository)
    var_24.list_schedules()
    var_26 = True
    assert var_26 is True
    collection_scheduler_.CollectionSchedule(
        name=var_2, scheduled_dates=var_12, is_active=var_26, created_at=var_2
    )


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.run_due_collections(
        target_csv_path=var_6,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_8 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_8, collection_scheduler_.JsonScheduleRepository)
    var_8.load_all()
    collection_scheduler_.compute_next_run_at(schedule=var_7)


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_0, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.load_all()
    var_2 = "&R>-3_\x0bA/WxmN"
    assert var_2 == "&R>-3_\x0bA/WxmN"
    var_3 = 499
    assert var_3 == 499
    var_4 = lambda *args, **kwargs: 86400
    var_5 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_2, total_schedules=var_3, due_count=(), executed_count=var_4
    )
    assert isinstance(var_5, collection_scheduler_.SchedulerCycleResult)
    assert var_5.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_5.total_schedules == 499
    assert var_5.due_count == ()
    assert var_5.runs == []
    assert var_5.upcoming_runs == []
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        target_csv_path=var_6,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_8 = "&R>-3_\x0bA/WxmN"
    assert var_8 == "&R>-3_\x0bA/WxmN"
    var_9 = 499
    assert var_9 == 499
    var_10 = lambda *args, **kwargs: 86400
    var_11 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_8, total_schedules=var_9, due_count=(), executed_count=var_10
    )
    assert isinstance(var_11, collection_scheduler_.SchedulerCycleResult)
    assert var_11.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_11.total_schedules == 499
    assert var_11.due_count == ()
    assert var_11.runs == []
    assert var_11.upcoming_runs == []
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.list_schedules()
    var_12.get_schedule(identifier=var_10)


def test_51():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_date(raw_date={True, 3})


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_0.remove_schedule(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = dict
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_0,
        executed_at=var_1,
        previous_scheduled_at={},
        next_scheduled_at=var_0,
        collection_result=var_1,
        status=var_0,
        message=var_0,
    )
    assert isinstance(var_2, collection_scheduler_.ScheduledRunRecord)
    assert var_2.schedule_id == (-1629.1 + 2879.4j)
    assert var_2.executed_at == ""
    assert var_2.previous_scheduled_at == {}
    assert var_2.collection_result == ""
    var_2.__eq__(other={".2f": True})
    var_4 = dict
    var_5 = ""
    assert var_5 == ""
    var_6 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_4,
        executed_at=var_5,
        previous_scheduled_at={},
        next_scheduled_at=var_4,
        collection_result=var_5,
        status=var_4,
        message=var_4,
    )
    assert isinstance(var_6, collection_scheduler_.ScheduledRunRecord)
    assert var_6.schedule_id == (-1629.1 + 2879.4j)
    assert var_6.executed_at == ""
    assert var_6.previous_scheduled_at == {}
    assert var_6.collection_result == ""
    var_6.__eq__(other={".2f": True})
    var_8 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_8, collection_scheduler_.JsonScheduleRepository)
    var_8.load_all()
    var_10 = var_8.load_all()
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_12, collection_scheduler_.JsonScheduleRepository)
    var_12.load_all()
    var_14 = "&R>-3_\x0bA/WxmN"
    assert var_14 == "&R>-3_\x0bA/WxmN"
    var_15 = 499
    assert var_15 == 499
    var_16 = lambda *args, **kwargs: 86400
    var_17 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_14, total_schedules=var_15, due_count=(), executed_count=var_16
    )
    assert isinstance(var_17, collection_scheduler_.SchedulerCycleResult)
    assert var_17.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_17.total_schedules == 499
    assert var_17.due_count == ()
    assert var_17.runs == []
    assert var_17.upcoming_runs == []
    var_18 = collection_scheduler_.parse_weekdays
    var_19 = ""
    assert var_19 == ""
    var_20 = ""
    assert var_20 == ""
    var_21 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_18,
        schedule_name=var_19,
        executed_at=var_20,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_19,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_19,
        message=var_20,
    )
    assert isinstance(var_21, collection_scheduler_.ScheduledRunRecord)
    assert var_21.schedule_name == ""
    assert var_21.executed_at == ""
    assert var_21.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_21.next_scheduled_at == ""
    assert var_21.collection_result == [376.53, "num_bedrooms", True]
    assert var_21.status == ""
    assert var_21.message == ""
    var_21.__eq__(other=var_20)
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.run_due_collections(
        target_csv_path=var_23,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_25 = "&R>-3_\x0bA/WxmN"
    assert var_25 == "&R>-3_\x0bA/WxmN"
    var_26 = 499
    assert var_26 == 499
    var_27 = lambda *args, **kwargs: 86400
    var_28 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_25, total_schedules=var_26, due_count=(), executed_count=var_27
    )
    assert isinstance(var_28, collection_scheduler_.SchedulerCycleResult)
    assert var_28.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_28.total_schedules == 499
    assert var_28.due_count == ()
    assert var_28.runs == []
    assert var_28.upcoming_runs == []
    var_29 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_29, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_29.repository, collection_scheduler_.JsonScheduleRepository)
    var_29.list_schedules()
    collection_scheduler_.format_next_schedule_summary(scheduler=var_10, now=True)


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = collection_scheduler_.parse_weekdays
    var_7 = ""
    assert var_7 == ""
    var_8 = ""
    assert var_8 == ""
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_6,
        schedule_name=var_7,
        executed_at=var_8,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_7,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_7,
        message=var_8,
    )
    assert isinstance(var_9, collection_scheduler_.ScheduledRunRecord)
    assert var_9.schedule_name == ""
    assert var_9.executed_at == ""
    assert var_9.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_9.next_scheduled_at == ""
    assert var_9.collection_result == [376.53, "num_bedrooms", True]
    assert var_9.status == ""
    assert var_9.message == ""
    var_9.__eq__(other=var_8)
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = dict
    var_13 = ""
    assert var_13 == ""
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_12,
        executed_at=var_13,
        previous_scheduled_at={},
        next_scheduled_at=var_12,
        collection_result=var_13,
        status=var_12,
        message=var_12,
    )
    assert isinstance(var_14, collection_scheduler_.ScheduledRunRecord)
    assert var_14.schedule_id == (-1629.1 + 2879.4j)
    assert var_14.executed_at == ""
    assert var_14.previous_scheduled_at == {}
    assert var_14.collection_result == ""
    var_14.__eq__(other={".2f": True})
    var_16 = dict
    var_17 = ""
    assert var_17 == ""
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_16,
        executed_at=var_17,
        previous_scheduled_at={},
        next_scheduled_at=var_16,
        collection_result=var_17,
        status=var_16,
        message=var_16,
    )
    assert isinstance(var_18, collection_scheduler_.ScheduledRunRecord)
    assert var_18.schedule_id == (-1629.1 + 2879.4j)
    assert var_18.executed_at == ""
    assert var_18.previous_scheduled_at == {}
    assert var_18.collection_result == ""
    var_18.__eq__(other={".2f": True})
    var_20 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_20, collection_scheduler_.JsonScheduleRepository)
    var_20.load_all()
    var_20.load_all()
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.run_due_collections(
        target_csv_path=var_23,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_23.is_due(schedule=var_6)


def test_55():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = dict
    var_2 = ""
    assert var_2 == ""
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_1,
        executed_at=var_2,
        previous_scheduled_at={},
        next_scheduled_at=var_1,
        collection_result=var_2,
        status=var_1,
        message=var_1,
    )
    assert isinstance(var_3, collection_scheduler_.ScheduledRunRecord)
    assert var_3.schedule_id == (-1629.1 + 2879.4j)
    assert var_3.executed_at == ""
    assert var_3.previous_scheduled_at == {}
    assert var_3.collection_result == ""
    var_3.__eq__(other={".2f": True})
    var_5 = "&R>-3_\x0bA/WxmN"
    assert var_5 == "&R>-3_\x0bA/WxmN"
    var_6 = 499
    assert var_6 == 499
    var_7 = lambda *args, **kwargs: 86400
    var_8 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_5, total_schedules=var_6, due_count=(), executed_count=var_7
    )
    assert isinstance(var_8, collection_scheduler_.SchedulerCycleResult)
    assert var_8.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_8.total_schedules == 499
    assert var_8.due_count == ()
    assert var_8.runs == []
    assert var_8.upcoming_runs == []
    var_9 = "&R>-3_\x0bA/WxmN"
    assert var_9 == "&R>-3_\x0bA/WxmN"
    var_10 = 499
    assert var_10 == 499
    var_11 = lambda *args, **kwargs: 86400
    var_12 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_9, total_schedules=var_10, due_count=(), executed_count=var_11
    )
    assert isinstance(var_12, collection_scheduler_.SchedulerCycleResult)
    assert var_12.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_12.total_schedules == 499
    assert var_12.due_count == ()
    assert var_12.runs == []
    assert var_12.upcoming_runs == []
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.list_schedules()
    var_15 = collection_scheduler_.parse_weekdays
    var_16 = ""
    assert var_16 == ""
    var_17 = ""
    assert var_17 == ""
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_15,
        schedule_name=var_16,
        executed_at=var_17,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_16,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_16,
        message=var_17,
    )
    assert isinstance(var_18, collection_scheduler_.ScheduledRunRecord)
    assert var_18.schedule_name == ""
    assert var_18.executed_at == ""
    assert var_18.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_18.next_scheduled_at == ""
    assert var_18.collection_result == [376.53, "num_bedrooms", True]
    assert var_18.status == ""
    assert var_18.message == ""
    var_18.__eq__(other=var_17)
    var_20 = dict
    var_21 = ""
    assert var_21 == ""
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_20,
        executed_at=var_21,
        previous_scheduled_at={},
        next_scheduled_at=var_20,
        collection_result=var_21,
        status=var_20,
        message=var_20,
    )
    assert isinstance(var_22, collection_scheduler_.ScheduledRunRecord)
    assert var_22.schedule_id == (-1629.1 + 2879.4j)
    assert var_22.executed_at == ""
    assert var_22.previous_scheduled_at == {}
    assert var_22.collection_result == ""
    var_22.__eq__(other={".2f": True})
    var_24 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_24, collection_scheduler_.JsonScheduleRepository)
    var_24.load_all()
    var_24.load_all()
    var_27 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_27, collection_scheduler_.JsonScheduleRepository)
    var_28 = var_27.load_all()
    var_29 = collection_scheduler_.parse_schedule_dates(raw_dates=var_28)
    with pytest.raises(ScheduleError):
        collection_scheduler_.CollectionSchedule.from_dict(payload=var_29)


def test_56():
    var_0 = dict
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_0,
        executed_at=var_1,
        previous_scheduled_at={},
        next_scheduled_at=var_0,
        collection_result=var_1,
        status=var_0,
        message=var_0,
    )
    assert isinstance(var_2, collection_scheduler_.ScheduledRunRecord)
    assert var_2.schedule_id == (-1629.1 + 2879.4j)
    assert var_2.executed_at == ""
    assert var_2.previous_scheduled_at == {}
    assert var_2.collection_result == ""
    var_2.__eq__(other={".2f": True})
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
    var_4.load_all()
    var_4.load_all()
    var_7 = "&R>-3_\x0bA/WxmN"
    assert var_7 == "&R>-3_\x0bA/WxmN"
    var_8 = 499
    assert var_8 == 499
    var_9 = lambda *args, **kwargs: 86400
    var_10 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_7, total_schedules=var_8, due_count=(), executed_count=var_9
    )
    assert isinstance(var_10, collection_scheduler_.SchedulerCycleResult)
    assert var_10.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_10.total_schedules == 499
    assert var_10.due_count == ()
    assert var_10.runs == []
    assert var_10.upcoming_runs == []
    var_11 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_11, collection_scheduler_.JsonScheduleRepository)
    var_11.load_all()
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.run_due_collections(
        target_csv_path=var_13,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_15 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_15, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_15.repository, collection_scheduler_.JsonScheduleRepository)
    var_16 = "&R>-3_\x0bA/WxmN"
    assert var_16 == "&R>-3_\x0bA/WxmN"
    var_17 = 499
    assert var_17 == 499
    var_18 = lambda *args, **kwargs: 86400
    var_19 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_16, total_schedules=var_17, due_count=(), executed_count=var_18
    )
    assert isinstance(var_19, collection_scheduler_.SchedulerCycleResult)
    assert var_19.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_19.total_schedules == 499
    assert var_19.due_count == ()
    assert var_19.runs == []
    assert var_19.upcoming_runs == []
    var_20 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_20, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_20.repository, collection_scheduler_.JsonScheduleRepository)
    var_20.list_schedules()
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_dates(raw_dates="monthly")


@pytest.mark.xfail(strict=True)
def test_57():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = lambda *args, **kwargs: ["dailyG", -752.01]
    collection_scheduler_.CollectionSchedule(
        name=var_1,
        scheduled_dates=1,
        days_of_week=var_1,
        min_reliability=var_0,
        source_type="wr._7:xfc9&$_ (",
        next_run_at=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_0.get_upcoming_runs(schedules=var_0)


def test_59():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_2 = collection_scheduler_.parse_weekdays
    var_3 = ""
    assert var_3 == ""
    var_4 = ""
    assert var_4 == ""
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_2,
        schedule_name=var_3,
        executed_at=var_4,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_3,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_3,
        message=var_4,
    )
    assert isinstance(var_5, collection_scheduler_.ScheduledRunRecord)
    assert var_5.schedule_name == ""
    assert var_5.executed_at == ""
    assert var_5.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_5.next_scheduled_at == ""
    assert var_5.collection_result == [376.53, "num_bedrooms", True]
    assert var_5.status == ""
    assert var_5.message == ""
    var_5.__eq__(other=var_4)
    var_5.__eq__(other=1)


@pytest.mark.xfail(strict=True)
def test_60():
    var_0 = dict
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_0,
        executed_at=var_1,
        previous_scheduled_at={},
        next_scheduled_at=var_0,
        collection_result=var_1,
        status=var_0,
        message=var_0,
    )
    assert isinstance(var_2, collection_scheduler_.ScheduledRunRecord)
    assert var_2.schedule_id == (-1629.1 + 2879.4j)
    assert var_2.executed_at == ""
    assert var_2.previous_scheduled_at == {}
    assert var_2.collection_result == ""
    var_2.__eq__(other={".2f": True})
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
    var_4.load_all()
    var_4.load_all()
    var_7 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_7, collection_scheduler_.JsonScheduleRepository)
    var_7.load_all()
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        target_csv_path=var_10,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_13 = var_12.run_due_collections(
        target_csv_path=var_12,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_13)
    var_15 = collection_scheduler_.parse_weekdays
    var_16 = ""
    assert var_16 == ""
    var_17 = ""
    assert var_17 == ""
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_15,
        schedule_name=var_16,
        executed_at=var_17,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_16,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_16,
        message=var_17,
    )
    assert isinstance(var_18, collection_scheduler_.ScheduledRunRecord)
    assert var_18.schedule_name == ""
    assert var_18.executed_at == ""
    assert var_18.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_18.next_scheduled_at == ""
    assert var_18.collection_result == [376.53, "num_bedrooms", True]
    assert var_18.status == ""
    assert var_18.message == ""
    var_18.__eq__(other=var_17)
    var_20 = dict
    var_21 = ""
    assert var_21 == ""
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_20,
        executed_at=var_21,
        previous_scheduled_at={},
        next_scheduled_at=var_20,
        collection_result=var_21,
        status=var_20,
        message=var_20,
    )
    assert isinstance(var_22, collection_scheduler_.ScheduledRunRecord)
    assert var_22.schedule_id == (-1629.1 + 2879.4j)
    assert var_22.executed_at == ""
    assert var_22.previous_scheduled_at == {}
    assert var_22.collection_result == ""
    var_22.__eq__(other={".2f": True})
    var_24 = "&R>-3_\x0bA/WxmN"
    assert var_24 == "&R>-3_\x0bA/WxmN"
    var_25 = 499
    assert var_25 == 499
    var_26 = lambda *args, **kwargs: 86400
    var_27 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_24, total_schedules=var_25, due_count=(), executed_count=var_26
    )
    assert isinstance(var_27, collection_scheduler_.SchedulerCycleResult)
    assert var_27.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_27.total_schedules == 499
    assert var_27.due_count == ()
    assert var_27.runs == []
    assert var_27.upcoming_runs == []
    var_7.save_all(schedules=3)


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = dict
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_0,
        executed_at=var_1,
        previous_scheduled_at={},
        next_scheduled_at=var_0,
        collection_result=var_1,
        status=var_0,
        message=var_0,
    )
    assert isinstance(var_2, collection_scheduler_.ScheduledRunRecord)
    assert var_2.schedule_id == (-1629.1 + 2879.4j)
    assert var_2.executed_at == ""
    assert var_2.previous_scheduled_at == {}
    assert var_2.collection_result == ""
    var_2.__eq__(other={".2f": True})
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
    var_4.load_all()
    var_4.load_all()
    var_7 = "&R>-3_\x0bA/WxmN"
    assert var_7 == "&R>-3_\x0bA/WxmN"
    var_8 = 499
    assert var_8 == 499
    var_9 = lambda *args, **kwargs: 86400
    var_10 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_7, total_schedules=var_8, due_count=(), executed_count=var_9
    )
    assert isinstance(var_10, collection_scheduler_.SchedulerCycleResult)
    assert var_10.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_10.total_schedules == 499
    assert var_10.due_count == ()
    assert var_10.runs == []
    assert var_10.upcoming_runs == []
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = var_11.list_schedules()
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_14 = var_13.run_due_collections(
        target_csv_path=var_13,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_14)
    var_16 = "&R>-3_\x0bA/WxmN"
    assert var_16 == "&R>-3_\x0bA/WxmN"
    var_17 = 499
    assert var_17 == 499
    var_18 = lambda *args, **kwargs: 86400
    var_19 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_16, total_schedules=var_17, due_count=(), executed_count=var_18
    )
    assert isinstance(var_19, collection_scheduler_.SchedulerCycleResult)
    assert var_19.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_19.total_schedules == 499
    assert var_19.due_count == ()
    assert var_19.runs == []
    assert var_19.upcoming_runs == []
    var_20 = dict
    var_21 = ""
    assert var_21 == ""
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_20,
        executed_at=var_21,
        previous_scheduled_at={},
        next_scheduled_at=var_20,
        collection_result=var_21,
        status=var_20,
        message=var_20,
    )
    assert isinstance(var_22, collection_scheduler_.ScheduledRunRecord)
    assert var_22.schedule_id == (-1629.1 + 2879.4j)
    assert var_22.executed_at == ""
    assert var_22.previous_scheduled_at == {}
    assert var_22.collection_result == ""
    var_22.__eq__(other={".2f": True})
    var_24 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_24, collection_scheduler_.JsonScheduleRepository)
    var_24.load_all()
    var_11.get_next_scheduled_run(after=var_12)


def test_62():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_2 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_2, collection_scheduler_.JsonScheduleRepository)
    var_2.load_all()
    var_4 = "&R>-3_\x0bA/WxmN"
    assert var_4 == "&R>-3_\x0bA/WxmN"
    var_5 = 499
    assert var_5 == 499
    var_6 = lambda *args, **kwargs: 86400
    var_7 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_4, total_schedules=var_5, due_count=(), executed_count=var_6
    )
    assert isinstance(var_7, collection_scheduler_.SchedulerCycleResult)
    assert var_7.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_7.total_schedules == 499
    assert var_7.due_count == ()
    assert var_7.runs == []
    assert var_7.upcoming_runs == []
    var_8 = collection_scheduler_.parse_weekdays
    var_9 = ""
    assert var_9 == ""
    var_10 = ""
    assert var_10 == ""
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_8,
        schedule_name=var_9,
        executed_at=var_10,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_9,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_9,
        message=var_10,
    )
    assert isinstance(var_11, collection_scheduler_.ScheduledRunRecord)
    assert var_11.schedule_name == ""
    assert var_11.executed_at == ""
    assert var_11.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_11.next_scheduled_at == ""
    assert var_11.collection_result == [376.53, "num_bedrooms", True]
    assert var_11.status == ""
    assert var_11.message == ""
    var_11.__eq__(other=var_10)
    var_13 = "&R>-3_\x0bA/WxmN"
    assert var_13 == "&R>-3_\x0bA/WxmN"
    var_14 = 499
    assert var_14 == 499
    var_15 = lambda *args, **kwargs: 86400
    var_16 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_13, total_schedules=var_14, due_count=(), executed_count=var_15
    )
    assert isinstance(var_16, collection_scheduler_.SchedulerCycleResult)
    assert var_16.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_16.total_schedules == 499
    assert var_16.due_count == ()
    assert var_16.runs == []
    assert var_16.upcoming_runs == []
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
    var_17.list_schedules()
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=var_8)


@pytest.mark.xfail(strict=True)
def test_63():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = "&R>-3_\x0bA/WxmN"
    assert var_6 == "&R>-3_\x0bA/WxmN"
    var_7 = 499
    assert var_7 == 499
    var_8 = lambda *args, **kwargs: 86400
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_6, total_schedules=var_7, due_count=(), executed_count=var_8
    )
    assert isinstance(var_9, collection_scheduler_.SchedulerCycleResult)
    assert var_9.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_9.total_schedules == 499
    assert var_9.due_count == ()
    assert var_9.runs == []
    assert var_9.upcoming_runs == []
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        target_csv_path=var_10,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_12 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_12, collection_scheduler_.JsonScheduleRepository)
    var_12.load_all()
    var_14 = collection_scheduler_.parse_weekdays
    var_15 = ""
    assert var_15 == ""
    var_16 = ""
    assert var_16 == ""
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_14,
        schedule_name=var_15,
        executed_at=var_16,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_15,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_15,
        message=var_16,
    )
    assert isinstance(var_17, collection_scheduler_.ScheduledRunRecord)
    assert var_17.schedule_name == ""
    assert var_17.executed_at == ""
    assert var_17.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_17.next_scheduled_at == ""
    assert var_17.collection_result == [376.53, "num_bedrooms", True]
    assert var_17.status == ""
    assert var_17.message == ""
    var_17.__eq__(other=var_16)
    var_19 = dict
    var_20 = ""
    assert var_20 == ""
    var_21 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_19,
        executed_at=var_20,
        previous_scheduled_at={},
        next_scheduled_at=var_19,
        collection_result=var_20,
        status=var_19,
        message=var_19,
    )
    assert isinstance(var_21, collection_scheduler_.ScheduledRunRecord)
    assert var_21.schedule_id == (-1629.1 + 2879.4j)
    assert var_21.executed_at == ""
    assert var_21.previous_scheduled_at == {}
    assert var_21.collection_result == ""
    var_21.__eq__(other={".2f": True})
    var_23 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_23, collection_scheduler_.JsonScheduleRepository)
    var_23.load_all()
    var_23.load_all()
    var_26 = dict
    var_27 = ""
    assert var_27 == ""
    var_28 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_26,
        executed_at=var_27,
        previous_scheduled_at={},
        next_scheduled_at=var_26,
        collection_result=var_27,
        status=var_26,
        message=var_26,
    )
    assert isinstance(var_28, collection_scheduler_.ScheduledRunRecord)
    assert var_28.schedule_id == (-1629.1 + 2879.4j)
    assert var_28.executed_at == ""
    assert var_28.previous_scheduled_at == {}
    assert var_28.collection_result == ""
    var_28.__eq__(other={".2f": True})
    var_30 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_30, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_30.repository, collection_scheduler_.JsonScheduleRepository)
    var_31 = var_30.run_due_collections(
        target_csv_path=var_30,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_31)
    var_33 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_33, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_33.repository, collection_scheduler_.JsonScheduleRepository)
    var_34 = True
    assert var_34 is True
    var_30.run_schedule_now(
        identifier=var_0, now={"5zWK>:L<D", -7515}, persist_to_properties_csv=var_34
    )


def test_64():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_1, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_1.repository, collection_scheduler_.JsonScheduleRepository)
    var_2 = var_1.run_due_collections(
        target_csv_path=var_1,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_2)
    var_4 = "&R>-3_\x0bA/WxmN"
    assert var_4 == "&R>-3_\x0bA/WxmN"
    var_5 = 499
    assert var_5 == 499
    var_6 = lambda *args, **kwargs: 86400
    var_7 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_4, total_schedules=var_5, due_count=(), executed_count=var_6
    )
    assert isinstance(var_7, collection_scheduler_.SchedulerCycleResult)
    assert var_7.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_7.total_schedules == 499
    assert var_7.due_count == ()
    assert var_7.runs == []
    assert var_7.upcoming_runs == []
    var_8 = "&R>-3_\x0bA/WxmN"
    assert var_8 == "&R>-3_\x0bA/WxmN"
    var_9 = 499
    assert var_9 == 499
    var_10 = lambda *args, **kwargs: 86400
    var_11 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_8, total_schedules=var_9, due_count=(), executed_count=var_10
    )
    assert isinstance(var_11, collection_scheduler_.SchedulerCycleResult)
    assert var_11.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_11.total_schedules == 499
    assert var_11.due_count == ()
    assert var_11.runs == []
    assert var_11.upcoming_runs == []
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.list_schedules()
    var_14 = dict
    var_15 = ""
    assert var_15 == ""
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_14,
        executed_at=var_15,
        previous_scheduled_at={},
        next_scheduled_at=var_14,
        collection_result=var_15,
        status=var_14,
        message=var_14,
    )
    assert isinstance(var_16, collection_scheduler_.ScheduledRunRecord)
    assert var_16.schedule_id == (-1629.1 + 2879.4j)
    assert var_16.executed_at == ""
    assert var_16.previous_scheduled_at == {}
    assert var_16.collection_result == ""
    var_16.__eq__(other={".2f": True})
    var_18 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_18, collection_scheduler_.JsonScheduleRepository)
    var_18.load_all()
    var_18.load_all()
    var_21 = collection_scheduler_.parse_weekdays
    var_22 = ""
    assert var_22 == ""
    var_23 = ""
    assert var_23 == ""
    var_24 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_21,
        schedule_name=var_22,
        executed_at=var_23,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_22,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_22,
        message=var_23,
    )
    assert isinstance(var_24, collection_scheduler_.ScheduledRunRecord)
    assert var_24.schedule_name == ""
    assert var_24.executed_at == ""
    assert var_24.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_24.next_scheduled_at == ""
    assert var_24.collection_result == [376.53, "num_bedrooms", True]
    assert var_24.status == ""
    assert var_24.message == ""
    var_24.__eq__(other=var_23)
    var_26 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_26, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_26.repository, collection_scheduler_.JsonScheduleRepository)
    var_26.run_due_collections(
        target_csv_path=var_26,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_28 = dict
    var_29 = ""
    assert var_29 == ""
    var_30 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_28,
        executed_at=var_29,
        previous_scheduled_at={},
        next_scheduled_at=var_28,
        collection_result=var_29,
        status=var_28,
        message=var_28,
    )
    assert isinstance(var_30, collection_scheduler_.ScheduledRunRecord)
    assert var_30.schedule_id == (-1629.1 + 2879.4j)
    assert var_30.executed_at == ""
    assert var_30.previous_scheduled_at == {}
    assert var_30.collection_result == ""
    var_30.__eq__(other={".2f": True})


def test_65():
    var_0 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_0, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.load_all()
    var_2 = dict
    var_3 = ""
    assert var_3 == ""
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_2,
        executed_at=var_3,
        previous_scheduled_at={},
        next_scheduled_at=var_2,
        collection_result=var_3,
        status=var_2,
        message=var_2,
    )
    assert isinstance(var_4, collection_scheduler_.ScheduledRunRecord)
    assert var_4.schedule_id == (-1629.1 + 2879.4j)
    assert var_4.executed_at == ""
    assert var_4.previous_scheduled_at == {}
    assert var_4.collection_result == ""
    var_4.__eq__(other={".2f": True})
    var_6 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_6, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.load_all()
    var_6.load_all()
    var_9 = "&R>-3_\x0bA/WxmN"
    assert var_9 == "&R>-3_\x0bA/WxmN"
    var_10 = 499
    assert var_10 == 499
    var_11 = lambda *args, **kwargs: 86400
    var_12 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_9, total_schedules=var_10, due_count=(), executed_count=var_11
    )
    assert isinstance(var_12, collection_scheduler_.SchedulerCycleResult)
    assert var_12.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_12.total_schedules == 499
    assert var_12.due_count == ()
    assert var_12.runs == []
    assert var_12.upcoming_runs == []
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.list_schedules()
    var_0.save_all(schedules=var_7)


def test_66():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_2 = dict
    var_3 = ""
    assert var_3 == ""
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_2,
        executed_at=var_3,
        previous_scheduled_at={},
        next_scheduled_at=var_2,
        collection_result=var_3,
        status=var_2,
        message=var_2,
    )
    assert isinstance(var_4, collection_scheduler_.ScheduledRunRecord)
    assert var_4.schedule_id == (-1629.1 + 2879.4j)
    assert var_4.executed_at == ""
    assert var_4.previous_scheduled_at == {}
    assert var_4.collection_result == ""
    var_4.__eq__(other={".2f": True})
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    with pytest.raises(ScheduleError):
        collection_scheduler_.CollectionSchedule.from_dict(payload=set())


@pytest.mark.xfail(strict=True)
def test_67():
    var_0 = dict
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = ""
    assert var_1 == ""
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_0,
        executed_at=var_1,
        previous_scheduled_at={},
        next_scheduled_at=var_0,
        collection_result=var_1,
        status=var_0,
        message=var_0,
    )
    assert isinstance(var_2, collection_scheduler_.ScheduledRunRecord)
    assert var_2.schedule_id == (-1629.1 + 2879.4j)
    assert var_2.executed_at == ""
    assert var_2.previous_scheduled_at == {}
    assert var_2.collection_result == ""
    var_2.__eq__(other={".2f": True})
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
    var_4.load_all()
    var_6 = var_4.load_all()
    var_7 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_7, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_7.repository, collection_scheduler_.JsonScheduleRepository)
    var_7.get_schedule(identifier=var_6)


def test_68():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_1)
    var_3 = dict
    var_4 = ""
    assert var_4 == ""
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_3,
        executed_at=var_4,
        previous_scheduled_at={},
        next_scheduled_at=var_3,
        collection_result=var_4,
        status=var_3,
        message=var_3,
    )
    assert isinstance(var_5, collection_scheduler_.ScheduledRunRecord)
    assert var_5.schedule_id == (-1629.1 + 2879.4j)
    assert var_5.executed_at == ""
    assert var_5.previous_scheduled_at == {}
    assert var_5.collection_result == ""
    var_5.__eq__(other={".2f": True})
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(
            raw_days=[2748.4, "\tg|J`a*5@ l(<[(", True]
        )


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = "&R>-3_\x0bA/WxmN"
    assert var_0 == "&R>-3_\x0bA/WxmN"
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = 499
    assert var_1 == 499
    var_2 = lambda *args, **kwargs: 86400
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0, total_schedules=var_1, due_count=(), executed_count=var_2
    )
    assert isinstance(var_3, collection_scheduler_.SchedulerCycleResult)
    assert var_3.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_3.total_schedules == 499
    assert var_3.due_count == ()
    assert var_3.runs == []
    assert var_3.upcoming_runs == []
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.list_schedules()
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        target_csv_path=var_6,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    var_8 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_8, collection_scheduler_.JsonScheduleRepository)
    var_8.load_all()
    var_10 = collection_scheduler_.parse_weekdays
    var_11 = ""
    assert var_11 == ""
    var_12 = ""
    assert var_12 == ""
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_10,
        schedule_name=var_11,
        executed_at=var_12,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_11,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_11,
        message=var_12,
    )
    assert isinstance(var_13, collection_scheduler_.ScheduledRunRecord)
    assert var_13.schedule_name == ""
    assert var_13.executed_at == ""
    assert var_13.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_13.next_scheduled_at == ""
    assert var_13.collection_result == [376.53, "num_bedrooms", True]
    assert var_13.status == ""
    assert var_13.message == ""
    var_13.__eq__(other=var_12)
    var_8.save_all(schedules=-2457.09)


def test_70():
    var_0 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_0.repository, collection_scheduler_.JsonScheduleRepository)
    assert collection_scheduler_.WEEKDAY_MAP == {
        "0": 0,
        "mon": 0,
        "monday": 0,
        "1": 1,
        "tue": 1,
        "tues": 1,
        "tuesday": 1,
        "2": 2,
        "wed": 2,
        "wednesday": 2,
        "3": 3,
        "thu": 3,
        "thur": 3,
        "thurs": 3,
        "thursday": 3,
        "4": 4,
        "fri": 4,
        "friday": 4,
        "5": 5,
        "sat": 5,
        "saturday": 5,
        "6": 6,
        "sun": 6,
        "sunday": 6,
    }
    assert collection_scheduler_.WEEKDAY_NAMES == (
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun",
    )
    var_1 = var_0.run_due_collections(
        target_csv_path=var_0,
        persist_to_properties_csv="Removed schedule '",
        fetch_fn=3051,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_1)
    var_3 = "&R>-3_\x0bA/WxmN"
    assert var_3 == "&R>-3_\x0bA/WxmN"
    var_4 = 499
    assert var_4 == 499
    var_5 = lambda *args, **kwargs: 86400
    var_6 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_3, total_schedules=var_4, due_count=(), executed_count=var_5
    )
    assert isinstance(var_6, collection_scheduler_.SchedulerCycleResult)
    assert var_6.evaluated_at == "&R>-3_\x0bA/WxmN"
    assert var_6.total_schedules == 499
    assert var_6.due_count == ()
    assert var_6.runs == []
    assert var_6.upcoming_runs == []
    var_7 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_7, collection_scheduler_.JsonScheduleRepository)
    var_7.load_all()
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_10 = collection_scheduler_.parse_weekdays
    var_11 = ""
    assert var_11 == ""
    var_12 = ""
    assert var_12 == ""
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_10,
        schedule_name=var_11,
        executed_at=var_12,
        previous_scheduled_at=b"\x7f\x8b\xa1y\xb1\xd5",
        next_scheduled_at=var_11,
        collection_result=[376.53, "num_bedrooms", True],
        status=var_11,
        message=var_12,
    )
    assert isinstance(var_13, collection_scheduler_.ScheduledRunRecord)
    assert var_13.schedule_name == ""
    assert var_13.executed_at == ""
    assert var_13.previous_scheduled_at == b"\x7f\x8b\xa1y\xb1\xd5"
    assert var_13.next_scheduled_at == ""
    assert var_13.collection_result == [376.53, "num_bedrooms", True]
    assert var_13.status == ""
    assert var_13.message == ""
    var_13.__eq__(other=var_12)
    var_15 = dict
    var_16 = ""
    assert var_16 == ""
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=complex(-1629.1, 2879.4),
        schedule_name=var_15,
        executed_at=var_16,
        previous_scheduled_at={},
        next_scheduled_at=var_15,
        collection_result=var_16,
        status=var_15,
        message=var_15,
    )
    assert isinstance(var_17, collection_scheduler_.ScheduledRunRecord)
    assert var_17.schedule_id == (-1629.1 + 2879.4j)
    assert var_17.executed_at == ""
    assert var_17.previous_scheduled_at == {}
    assert var_17.collection_result == ""
    var_17.__eq__(other={".2f": True})
    with pytest.raises(ScheduleError):
        var_9.set_schedule(
            name=True,
            scheduled_dates=var_17,
            days_of_week=None,
            day_of_month=1.0,
            is_active=complex(-2547.475, 5480.3647),
        )
