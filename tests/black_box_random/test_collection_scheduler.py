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
        x = 1798234030456650100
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
    _pynguin_random.seed(1798234030456650100)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1798234030456650100)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )


def test_1():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )


def test_2():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)


def test_3():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()


def test_4():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = var_0.list_schedules()
    var_9 = collection_scheduler_.format_schedules_table(schedules=var_8)
    assert var_9 == "No collection schedules configured."


def test_5():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = float
    var_9.__eq__(other=var_10)
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_13 = var_12.run_due_collections(
        manager=var_12,
        target_csv_path={},
        persist_to_properties_csv=var_12,
        fetch_fn=var_12,
    )
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_13)


def test_6():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )


def test_7():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = float
    var_13 = var_11.__eq__(other=var_12)
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_16 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_16, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_16.repository, collection_scheduler_.JsonScheduleRepository)
    var_16.run_due_collections(
        manager=var_16,
        target_csv_path={},
        persist_to_properties_csv=var_16,
        fetch_fn=var_16,
    )
    var_19 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_19 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_20 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_19,
        next_scheduled_at=var_19,
        collection_result=None,
        status=var_19,
        message={},
    )
    assert var_20 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_21 = float
    var_20.__eq__(other=var_21)
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.run_due_collections(
        manager=var_23,
        target_csv_path={},
        persist_to_properties_csv=var_23,
        fetch_fn=var_23,
    )
    var_25 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_21,
        schedule_name=complex(1470.16093, -1425.0183766),
        executed_at=var_13,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_7,
        collection_result={
            "Retry #": "I",
            "Invalid choice. Please enter a number from 1 to 6.": "Cq!",
            "Filter history by completion status (default: all).": "`%YPNQjLggwv;\tIbL]",
        },
        status=complex(762.3582, 1716.6),
        message=var_21,
    )
    assert isinstance(var_25, collection_scheduler_.ScheduledRunRecord)
    assert var_25.schedule_name == (1470.16093 - 1425.0183766j)
    assert var_25.previous_scheduled_at == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_25.next_scheduled_at == []
    assert var_25.collection_result == {
        "Retry #": "I",
        "Invalid choice. Please enter a number from 1 to 6.": "Cq!",
        "Filter history by completion status (default: all).": "`%YPNQjLggwv;\tIbL]",
    }
    assert var_25.status == (762.3582 + 1716.6j)


def test_8():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.list_schedules()
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = float
    var_11.__eq__(other=var_12)
    var_14 = -468
    assert var_14 == -468
    var_15 = 1045
    assert var_15 == 1045
    var_16 = -1718
    assert var_16 == -1718
    var_17 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0,
        total_schedules=var_14,
        due_count=var_15,
        executed_count=var_16,
    )
    assert var_17 == SchedulerCycleResult(
        evaluated_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        total_schedules=-468,
        due_count=1045,
        executed_count=-1718,
        runs=[],
        upcoming_runs=[],
    )


def test_9():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = float
    var_9.__eq__(other=var_10)
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_14 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_14, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_14.repository, collection_scheduler_.JsonScheduleRepository)
    var_14.run_due_collections(
        manager=var_14,
        target_csv_path={},
        persist_to_properties_csv=var_14,
        fetch_fn=var_14,
    )
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = float
    var_18.__eq__(other=var_19)
    var_21 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_21, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_21.repository, collection_scheduler_.JsonScheduleRepository)
    var_21.run_due_collections(
        manager=var_21,
        target_csv_path={},
        persist_to_properties_csv=var_21,
        fetch_fn=var_21,
    )
    var_23 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_23 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_24 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_23,
        next_scheduled_at=var_23,
        collection_result=None,
        status=var_23,
        message={},
    )
    assert var_24 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6.get_upcoming_runs()


def test_10():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.list_schedules()
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_10 = collection_scheduler_.JsonScheduleRepository(file_path=var_4)
    assert isinstance(var_10, collection_scheduler_.JsonScheduleRepository)
    var_10.save_all(schedules=var_7)


def test_11():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)


def test_12():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_9,
        next_scheduled_at=var_9,
        collection_result=None,
        status=var_9,
        message={},
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )


def test_13():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.format_schedules_table(schedules=var_7, now=None)
    assert var_10 == "No collection schedules configured."


def test_14():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = float
    var_9.__eq__(other=var_10)
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_14 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_14, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_14.repository, collection_scheduler_.JsonScheduleRepository)
    var_14.run_due_collections(
        manager=var_14,
        target_csv_path={},
        persist_to_properties_csv=var_14,
        fetch_fn=var_14,
    )
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = float
    var_18.__eq__(other=var_19)
    var_21 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_21,
        next_scheduled_at=var_21,
        collection_result=None,
        status=var_21,
        message={},
    )
    assert var_22 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.run_due_collections(
        manager=var_23,
        target_csv_path={},
        persist_to_properties_csv=var_23,
        fetch_fn=var_23,
    )
    var_25 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_21,
        schedule_name=[],
        executed_at=var_9,
        previous_scheduled_at=b"\xd5#\x90",
        next_scheduled_at=var_14,
        collection_result=var_13,
        status=var_17,
        message=var_10,
    )
    assert isinstance(var_25, collection_scheduler_.ScheduledRunRecord)
    assert var_25.schedule_id == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_25.schedule_name == []
    assert var_25.executed_at == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    assert var_25.previous_scheduled_at == b"\xd5#\x90"
    assert isinstance(
        var_25.next_scheduled_at, collection_scheduler_.CollectionScheduler
    )
    assert var_25.collection_result == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    assert var_25.status == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."


def test_15():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)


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
    var_0.run_due_collections(
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
    var_3 = False
    assert var_3 is False
    var_2.list_schedules(active_only=var_3)
    var_5 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_5 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_6 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_5,
        next_scheduled_at=var_5,
        collection_result=None,
        status=var_5,
        message={},
    )
    assert var_6 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = float
    var_8.__eq__(other=var_9)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.list_schedules()
    var_13.list_schedules()


def test_17():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_3 = var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = float
    var_7.__eq__(other=var_8)
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_13 = var_12.list_schedules()
    var_14 = 1414
    assert var_14 == 1414
    var_15 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_3,
        total_schedules=var_8,
        due_count=837,
        executed_count=var_14,
        runs=var_5,
        upcoming_runs=var_13,
    )
    assert isinstance(var_15, collection_scheduler_.SchedulerCycleResult)
    assert var_15.due_count == 837
    assert var_15.executed_count == 1414
    assert var_15.runs == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    assert var_15.upcoming_runs == []


def test_18():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_9 = False
    assert var_9 is False
    var_8.list_schedules(active_only=var_9)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = 0
    assert var_13 == 0
    var_14 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_4,
        total_schedules={},
        due_count=var_13,
        executed_count=var_9,
        runs=set(),
    )
    assert var_14 == SchedulerCycleResult(
        evaluated_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        total_schedules={},
        due_count=0,
        executed_count=False,
        runs=set(),
        upcoming_runs=[],
    )


def test_19():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6.get_next_scheduled_run()


def test_20():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = float
    var_9.__eq__(other=var_10)
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_14 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_14, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_14.repository, collection_scheduler_.JsonScheduleRepository)
    var_14.run_due_collections(
        manager=var_14,
        target_csv_path={},
        persist_to_properties_csv=var_14,
        fetch_fn=var_14,
    )


def test_21():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_9,
        next_scheduled_at=var_9,
        collection_result=None,
        status=var_9,
        message={},
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_11 = float
    var_10.__eq__(other=var_11)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_15, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_15.repository, collection_scheduler_.JsonScheduleRepository)
    var_15.list_schedules()
    var_17 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_17, collection_scheduler_.JsonScheduleRepository)
    var_17.load_all()


def test_22():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_11 = 5
    assert var_11 == 5
    var_12 = -309
    assert var_12 == -309
    var_13 = var_8.get_upcoming_runs()
    var_14 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=(),
        total_schedules=var_11,
        due_count=var_12,
        executed_count="+XfmMXo[Tq0G",
        upcoming_runs=var_13,
    )
    assert var_14 == SchedulerCycleResult(
        evaluated_at=(),
        total_schedules=5,
        due_count=-309,
        executed_count="+XfmMXo[Tq0G",
        runs=[],
        upcoming_runs=[],
    )


def test_23():
    var_0 = 3518
    assert var_0 == 3518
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
    var_1 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_0,
        executed_count=var_0,
        upcoming_runs=var_0,
    )
    assert var_1 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )


def test_24():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = 3518
    assert var_8 == 3518
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_8,
        executed_count=var_8,
        upcoming_runs=var_8,
    )
    assert var_9 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_10 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_10, collection_scheduler_.JsonScheduleRepository)
    var_10.load_all()


def test_25():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.run_due_collections(
        manager=var_4,
        target_csv_path={},
        persist_to_properties_csv=var_4,
        fetch_fn=var_4,
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = False
    assert var_7 is False
    var_6.list_schedules(active_only=var_7)
    var_9 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_9,
        next_scheduled_at=var_9,
        collection_result=None,
        status=var_9,
        message={},
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_11 = 3518
    assert var_11 == 3518
    var_12 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_11,
        executed_count=var_11,
        upcoming_runs=var_11,
    )
    assert var_12 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_19.list_schedules()
    var_21 = 4646
    assert var_21 == 4646
    var_22 = -1
    assert var_22 == -1
    var_23 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at={
            "Enter source ID or name to update: ": ".u\x0c@;fXtInX_",
            " ": 525,
        },
        total_schedules=var_21,
        due_count=var_22,
        executed_count=var_22,
        runs=var_12,
    )
    assert var_23 == SchedulerCycleResult(
        evaluated_at={
            "Enter source ID or name to update: ": ".u\x0c@;fXtInX_",
            " ": 525,
        },
        total_schedules=4646,
        due_count=-1,
        executed_count=-1,
        runs=SchedulerCycleResult(
            evaluated_at=[175],
            total_schedules=(-1679.284493 - 2144.9j),
            due_count=3518,
            executed_count=3518,
            runs=[],
            upcoming_runs=3518,
        ),
        upcoming_runs=[],
    )


def test_26():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.run_due_collections(
        manager=var_4,
        target_csv_path={},
        persist_to_properties_csv=var_4,
        fetch_fn=var_4,
    )
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = float
    var_7.__eq__(other=var_8)
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.run_due_collections(
        manager=var_12,
        target_csv_path={},
        persist_to_properties_csv=var_12,
        fetch_fn=var_12,
    )
    var_4.list_schedules()


def test_27():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = float
    var_11.__eq__(other=var_12)
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_16 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_16, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_16.repository, collection_scheduler_.JsonScheduleRepository)
    var_16.run_due_collections(
        manager=var_16,
        target_csv_path={},
        persist_to_properties_csv=var_16,
        fetch_fn=var_16,
    )
    var_19 = -4260
    assert var_19 == -4260
    var_20 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0,
        total_schedules=None,
        due_count=var_19,
        executed_count=var_19,
    )
    assert var_20 == SchedulerCycleResult(
        evaluated_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        total_schedules=None,
        due_count=-4260,
        executed_count=-4260,
        runs=[],
        upcoming_runs=[],
    )


def test_28():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.list_schedules()
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = float
    var_11.__eq__(other=var_12)
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_16 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_16, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_16.repository, collection_scheduler_.JsonScheduleRepository)
    var_16.run_due_collections(
        manager=var_16,
        target_csv_path={},
        persist_to_properties_csv=var_16,
        fetch_fn=var_16,
    )
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_20 = False
    assert var_20 is False
    var_19.list_schedules(active_only=var_20)


def test_29():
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


def test_30():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_3, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_3.repository, collection_scheduler_.JsonScheduleRepository)
    var_4 = var_3.run_due_collections(
        manager=var_3,
        target_csv_path={},
        persist_to_properties_csv=var_3,
        fetch_fn=var_3,
    )
    var_5 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_5, collection_scheduler_.JsonScheduleRepository)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = float
    var_7.__eq__(other=var_8)
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.list_schedules()
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = "l\r<4:tzD:,z7G,Y"
    assert var_15 == "l\r<4:tzD:,z7G,Y"
    var_16 = "e|"
    assert var_16 == "e|"
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_14,
        schedule_name=var_15,
        executed_at=var_4,
        previous_scheduled_at=var_14,
        next_scheduled_at=False,
        collection_result=var_3,
        status=45,
        message=var_16,
    )
    assert isinstance(var_17, collection_scheduler_.ScheduledRunRecord)
    assert var_17.schedule_id == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17.schedule_name == "l\r<4:tzD:,z7G,Y"
    assert var_17.previous_scheduled_at == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17.next_scheduled_at is False
    assert isinstance(
        var_17.collection_result, collection_scheduler_.CollectionScheduler
    )
    assert var_17.status == 45
    assert var_17.message == "e|"


def test_31():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = float
    var_11.__eq__(other=var_12)
    var_14 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_14, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_14.repository, collection_scheduler_.JsonScheduleRepository)
    var_14.run_due_collections(
        manager=var_14,
        target_csv_path={},
        persist_to_properties_csv=var_14,
        fetch_fn=var_14,
    )
    var_16 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_16 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_16,
        next_scheduled_at=var_16,
        collection_result=None,
        status=var_16,
        message={},
    )
    assert var_17 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_18 = float
    var_17.__eq__(other=var_18)
    var_20 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_20 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_21 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_20,
        next_scheduled_at=var_20,
        collection_result=None,
        status=var_20,
        message={},
    )
    assert var_21 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_22 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_22, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_22.repository, collection_scheduler_.JsonScheduleRepository)
    var_22.run_due_collections(
        manager=var_22,
        target_csv_path={},
        persist_to_properties_csv=var_22,
        fetch_fn=var_22,
    )
    var_25 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_25, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_25.repository, collection_scheduler_.JsonScheduleRepository)
    var_26 = False
    assert var_26 is False
    var_25.list_schedules(active_only=var_26)
    var_28 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_28, collection_scheduler_.JsonScheduleRepository)
    var_29 = 3518
    assert var_29 == 3518
    var_30 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_29,
        executed_count=var_29,
        upcoming_runs=var_29,
    )
    assert var_30 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_22.get_next_scheduled_run()


def test_32():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_9 = False
    assert var_9 is False
    var_8.list_schedules(active_only=var_9)
    var_11 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_11, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules(active_only=var_9)


def test_33():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_3 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_3,
        next_scheduled_at=var_3,
        collection_result=None,
        status=var_3,
        message={},
    )
    assert var_4 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_5 = float
    var_4.__eq__(other=var_5)
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.run_due_collections(
        manager=var_9,
        target_csv_path={},
        persist_to_properties_csv=var_9,
        fetch_fn=var_9,
    )
    var_12 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_12, collection_scheduler_.JsonScheduleRepository)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = float
    var_16.__eq__(other=var_17)
    var_19 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_19 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_20 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_19,
        next_scheduled_at=var_19,
        collection_result=None,
        status=var_19,
        message={},
    )
    assert var_20 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_21 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_21, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_21.repository, collection_scheduler_.JsonScheduleRepository)
    var_21.list_schedules()
    var_0.get_upcoming_runs(after=None)


def test_34():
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
    var_1 = False
    assert var_1 is False
    var_0.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_1,
    )


def test_35():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = 3518
    assert var_8 == 3518
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_8,
        executed_count=var_8,
        upcoming_runs=var_8,
    )
    assert var_9 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_11 = False
    assert var_11 is False
    var_10.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_11,
    )
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_17, collection_scheduler_.JsonScheduleRepository)
    var_18 = 378
    assert var_18 == 378
    var_19 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_0,
        total_schedules=var_14,
        due_count=var_18,
        executed_count=None,
        upcoming_runs=(),
    )
    assert var_19 == SchedulerCycleResult(
        evaluated_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        total_schedules=ScheduledRunRecord(
            schedule_id=(),
            schedule_name=[],
            executed_at=None,
            previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
            next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
            collection_result=None,
            status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
            message={},
        ),
        due_count=378,
        executed_count=None,
        runs=[],
        upcoming_runs=(),
    )


def test_36():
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
    var_1 = False
    assert var_1 is False
    var_0.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_1,
    )
    var_3 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_3, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_3.repository, collection_scheduler_.JsonScheduleRepository)
    var_4 = False
    assert var_4 is False
    var_3.list_schedules(active_only=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = float
    var_7.__eq__(other=var_8)
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        manager=var_10,
        target_csv_path={},
        persist_to_properties_csv=var_10,
        fetch_fn=var_10,
    )
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_14 = float
    var_13.__eq__(other=var_14)
    var_16 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_16 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_16,
        next_scheduled_at=var_16,
        collection_result=None,
        status=var_16,
        message={},
    )
    assert var_17 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_18 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_18, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_18.repository, collection_scheduler_.JsonScheduleRepository)
    var_18.run_due_collections(
        manager=var_18,
        target_csv_path={},
        persist_to_properties_csv=var_18,
        fetch_fn=var_18,
    )
    var_21 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_21, collection_scheduler_.JsonScheduleRepository)
    var_22 = var_21.load_all()
    var_23 = collection_scheduler_.format_schedules_table(schedules=var_22)
    assert var_23 == "No collection schedules configured."


def test_37():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = 3518
    assert var_8 == 3518
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_8,
        executed_count=var_8,
        upcoming_runs=var_8,
    )
    assert var_9 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_10 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_10, collection_scheduler_.JsonScheduleRepository)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = float
    var_12.__eq__(other=var_13)
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = float
    var_18.__eq__(other=var_19)
    var_21 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_21,
        next_scheduled_at=var_21,
        collection_result=None,
        status=var_21,
        message={},
    )
    assert var_22 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.run_due_collections(
        manager=var_23,
        target_csv_path={},
        persist_to_properties_csv=var_23,
        fetch_fn=var_23,
    )
    collection_scheduler_.parse_weekdays(raw_days=())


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
    var_1 = False
    assert var_1 is False
    var_0.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_1
    )


def test_39():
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
    var_1 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_1 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_1,
        next_scheduled_at=var_1,
        collection_result=None,
        status=var_1,
        message={},
    )
    assert var_2 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_3 = float
    var_2.__eq__(other=var_3)
    var_5 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_5 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_6 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_5,
        next_scheduled_at=var_5,
        collection_result=None,
        status=var_5,
        message={},
    )
    assert var_6 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_7 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_3,
        total_schedules=var_3,
        due_count=var_0,
        executed_count=var_1,
        runs=var_5,
    )
    assert isinstance(var_7, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_7.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_7.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7.upcoming_runs == []


def test_40():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.run_due_collections(
        manager=var_9,
        target_csv_path={},
        persist_to_properties_csv=var_9,
        fetch_fn=var_9,
    )
    var_11 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_11, collection_scheduler_.JsonScheduleRepository)
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_13 = False
    assert var_13 is False
    var_12.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_13
    )
    var_15 = 3518
    assert var_15 == 3518
    var_16 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_15,
        executed_count=var_15,
        upcoming_runs=var_15,
    )
    assert var_16 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_19, collection_scheduler_.JsonScheduleRepository)
    var_20 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_20 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_21 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_20,
        next_scheduled_at=var_20,
        collection_result=None,
        status=var_20,
        message={},
    )
    assert var_21 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_22 = float
    var_21.__eq__(other=var_22)
    var_24 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_24 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_25 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_24,
        next_scheduled_at=var_24,
        collection_result=None,
        status=var_24,
        message={},
    )
    assert var_25 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_26 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_22,
        total_schedules=var_22,
        due_count=var_19,
        executed_count=var_20,
        runs=var_24,
    )
    assert isinstance(var_26, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_26.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_26.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26.upcoming_runs == []
    var_6.list_schedules(active_only=var_13)


def test_41():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_9 = var_8.list_schedules()
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = collection_scheduler_.format_schedules_table(schedules=var_9)
    assert var_12 == "No collection schedules configured."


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
    var_0.run_due_collections(
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_0.get_next_scheduled_run()


def test_43():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_8, collection_scheduler_.JsonScheduleRepository)
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_10 = False
    assert var_10 is False
    var_9.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_10,
    )
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_13 = False
    assert var_13 is False
    var_12.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_13
    )
    var_15 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_15, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_15.repository, collection_scheduler_.JsonScheduleRepository)
    var_16 = False
    assert var_16 is False
    var_15.list_schedules(active_only=var_16)
    var_18 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_18, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_18.repository, collection_scheduler_.JsonScheduleRepository)
    var_18.run_due_collections(
        manager=var_18,
        target_csv_path={},
        persist_to_properties_csv=var_18,
        fetch_fn=var_18,
    )
    var_18.get_next_scheduled_run()
    var_21 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_21, collection_scheduler_.JsonScheduleRepository)
    var_22 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_22 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_23 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_22,
        next_scheduled_at=var_22,
        collection_result=None,
        status=var_22,
        message={},
    )
    assert var_23 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_24 = float
    var_23.__eq__(other=var_24)
    var_26 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_27 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_26,
        next_scheduled_at=var_26,
        collection_result=None,
        status=var_26,
        message={},
    )
    assert var_27 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_28 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_24,
        total_schedules=var_24,
        due_count=var_21,
        executed_count=var_22,
        runs=var_26,
    )
    assert isinstance(var_28, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_28.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_28.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_28.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_28.upcoming_runs == []
    var_29 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_29 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_30 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_29,
        next_scheduled_at=var_29,
        collection_result=None,
        status=var_29,
        message={},
    )
    assert var_30 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_31 = float
    var_30.__eq__(other=var_31)
    var_33 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_33, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_33.repository, collection_scheduler_.JsonScheduleRepository)
    var_33.run_due_collections(
        manager=var_33,
        target_csv_path={},
        persist_to_properties_csv=var_33,
        fetch_fn=var_33,
    )
    var_35 = 3518
    assert var_35 == 3518
    var_36 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_35,
        executed_count=var_35,
        upcoming_runs=var_35,
    )
    assert var_36 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_15.run_due_collections(fetch_fn="'. Use YYYY-MM-DD (or DD/MM/YYYY).")


def test_44():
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
    var_1 = False
    assert var_1 is False
    var_0.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_1,
    )
    var_3 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_3, collection_scheduler_.JsonScheduleRepository)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = float
    var_5.__eq__(other=var_6)
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_6,
        total_schedules=var_6,
        due_count=var_3,
        executed_count=var_4,
        runs=var_8,
    )
    assert isinstance(var_10, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_10.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_10.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10.upcoming_runs == []
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_11.run_due_collections(
        manager=var_11,
        target_csv_path={},
        persist_to_properties_csv=var_11,
        fetch_fn=var_11,
    )
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_14 = False
    assert var_14 is False
    var_13.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_14
    )
    var_16 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_16 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_16,
        next_scheduled_at=var_16,
        collection_result=None,
        status=var_16,
        message={},
    )
    assert var_17 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_18 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_18 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_18,
        next_scheduled_at=var_18,
        collection_result=None,
        status=var_18,
        message={},
    )
    assert var_19 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_20 = float
    var_21 = var_19.__eq__(other=var_20)
    var_22 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_22 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_23 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_22,
        next_scheduled_at=var_22,
        collection_result=None,
        status=var_22,
        message={},
    )
    assert var_23 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_24 = float
    var_23.__eq__(other=var_24)
    var_26 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_27 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_26,
        next_scheduled_at=var_26,
        collection_result=None,
        status=var_26,
        message={},
    )
    assert var_27 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_28 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_28, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_28.repository, collection_scheduler_.JsonScheduleRepository)
    var_28.list_schedules()
    var_0.run_due_collections(target_csv_path=var_21, persist_to_properties_csv=var_9)


def test_45():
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
    var_1 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_1 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_1,
        next_scheduled_at=var_1,
        collection_result=None,
        status=var_1,
        message={},
    )
    assert var_2 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_3 = float
    var_2.__eq__(other=var_3)
    var_5 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_5 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_6 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_5,
        next_scheduled_at=var_5,
        collection_result=None,
        status=var_5,
        message={},
    )
    assert var_6 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_7 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_3,
        total_schedules=var_3,
        due_count=var_0,
        executed_count=var_1,
        runs=var_5,
    )
    assert isinstance(var_7, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_7.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_7.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7.upcoming_runs == []
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = float
    var_9.__eq__(other=var_10)
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_14 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_14, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_14.repository, collection_scheduler_.JsonScheduleRepository)
    var_14.run_due_collections(
        manager=var_14,
        target_csv_path={},
        persist_to_properties_csv=var_14,
        fetch_fn=var_14,
    )
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
    var_18 = False
    assert var_18 is False
    var_17.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_18
    )
    var_20 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_20 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_21 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_20,
        next_scheduled_at=var_20,
        collection_result=None,
        status=var_20,
        message={},
    )
    assert var_21 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_22 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_14,
        total_schedules=var_12,
        due_count=complex(2392.044571, 3731.33691),
        executed_count=var_18,
    )
    assert isinstance(var_22, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_22.evaluated_at, collection_scheduler_.CollectionScheduler)
    assert var_22.total_schedules == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_22.due_count == (2392.044571 + 3731.33691j)
    assert var_22.executed_count is False
    assert var_22.runs == []
    assert var_22.upcoming_runs == []
    collection_scheduler_.format_scheduler_cycle_report(result=var_22)


def test_46():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_3, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_3.repository, collection_scheduler_.JsonScheduleRepository)
    var_4 = False
    assert var_4 is False
    var_3.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_4
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = False
    assert var_7 is False
    var_6.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_7,
    )
    var_9 = -1343
    assert var_9 == -1343
    var_10 = 244
    assert var_10 == 244
    var_11 = -4458
    assert var_11 == -4458
    var_12 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_4,
        total_schedules=var_9,
        due_count=var_10,
        executed_count=var_11,
    )
    assert var_12 == SchedulerCycleResult(
        evaluated_at=False,
        total_schedules=-1343,
        due_count=244,
        executed_count=-4458,
        runs=[],
        upcoming_runs=[],
    )


def test_47():
    var_0 = 0
    assert var_0 == 0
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
    var_1 = -1141
    assert var_1 == -1141
    var_2 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at={
            "'. Use YYYY-MM-DD (or DD/MM/YYYY)..data_sources_):",
            "'. Use YYYY-MM-DD (or DD/MM/YYYY).'. Use YYYY-MM-DD (or DD/MM/YYYY).",
            True,
        },
        total_schedules=var_0,
        due_count=var_1,
        executed_count=var_1,
    )
    assert var_2 == SchedulerCycleResult(
        evaluated_at={
            "'. Use YYYY-MM-DD (or DD/MM/YYYY)..data_sources_):",
            True,
            "'. Use YYYY-MM-DD (or DD/MM/YYYY).'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        },
        total_schedules=0,
        due_count=-1141,
        executed_count=-1141,
        runs=[],
        upcoming_runs=[],
    )
    var_3 = lambda *args, **kwargs: "`qK"
    var_2.__eq__(other=var_3)


def test_48():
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
    var_1 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_1 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_1,
        next_scheduled_at=var_1,
        collection_result=None,
        status=var_1,
        message={},
    )
    assert var_2 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_3 = float
    var_2.__eq__(other=var_3)
    var_5 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_5 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_6 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_5,
        next_scheduled_at=var_5,
        collection_result=None,
        status=var_5,
        message={},
    )
    assert var_6 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_7 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_3,
        total_schedules=var_3,
        due_count=var_0,
        executed_count=var_1,
        runs=var_5,
    )
    assert isinstance(var_7, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_7.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_7.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7.upcoming_runs == []
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_8.get_next_scheduled_run()
    var_11 = 0
    assert var_11 == 0
    var_12 = -1141
    assert var_12 == -1141
    var_13 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at={
            "'. Use YYYY-MM-DD (or DD/MM/YYYY)..data_sources_):",
            "'. Use YYYY-MM-DD (or DD/MM/YYYY).'. Use YYYY-MM-DD (or DD/MM/YYYY).",
            True,
        },
        total_schedules=var_11,
        due_count=var_12,
        executed_count=var_12,
    )
    assert var_13 == SchedulerCycleResult(
        evaluated_at={
            "'. Use YYYY-MM-DD (or DD/MM/YYYY)..data_sources_):",
            True,
            "'. Use YYYY-MM-DD (or DD/MM/YYYY).'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        },
        total_schedules=0,
        due_count=-1141,
        executed_count=-1141,
        runs=[],
        upcoming_runs=[],
    )
    var_14 = lambda *args, **kwargs: "`qK"
    var_13.__eq__(other=var_14)
    var_16 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_16, collection_scheduler_.JsonScheduleRepository)
    var_13.__eq__(other={"history-list": False, "--min-reliability": -219.22})


def test_49():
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
    var_1 = False
    assert var_1 is False
    var_0.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_1
    )
    var_3 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_3, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_3.repository, collection_scheduler_.JsonScheduleRepository)
    var_4 = False
    assert var_4 is False
    var_3.list_schedules(active_only=var_4)
    var_6 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_6, collection_scheduler_.JsonScheduleRepository)
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = float
    var_8.__eq__(other=var_9)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_9,
        total_schedules=var_9,
        due_count=var_6,
        executed_count=var_7,
        runs=var_11,
    )
    assert isinstance(var_13, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_13.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_13.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13.upcoming_runs == []
    var_14 = 3518
    assert var_14 == 3518
    var_15 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_14,
        executed_count=var_14,
        upcoming_runs=var_14,
    )
    assert var_15 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_16 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_16, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_16.repository, collection_scheduler_.JsonScheduleRepository)
    var_16.run_due_collections(
        manager=var_16,
        target_csv_path={},
        persist_to_properties_csv=var_16,
        fetch_fn=var_16,
    )
    var_16.get_next_scheduled_run()
    var_15.__eq__(other=complex(451.2, -2447.0419))


def test_50():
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
    var_1 = False
    assert var_1 is False
    var_0.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_1,
    )
    var_3 = 3518
    assert var_3 == 3518
    var_4 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_3,
        executed_count=var_3,
        upcoming_runs=var_3,
    )
    assert var_4 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_5 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_5, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_5.repository, collection_scheduler_.JsonScheduleRepository)
    var_5.run_due_collections(
        manager=var_5,
        target_csv_path={},
        persist_to_properties_csv=var_5,
        fetch_fn=var_5,
    )
    var_5.get_next_scheduled_run()
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_9 = False
    assert var_9 is False
    var_8.list_schedules(active_only=var_9)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.run_due_collections(
        manager=var_13,
        target_csv_path={},
        persist_to_properties_csv=var_13,
        fetch_fn=var_13,
    )
    var_15 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_15, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_15.repository, collection_scheduler_.JsonScheduleRepository)
    var_16 = False
    assert var_16 is False
    var_15.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_16
    )
    var_18 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_18 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_18,
        next_scheduled_at=var_18,
        collection_result=None,
        status=var_18,
        message={},
    )
    assert var_19 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_20 = float
    var_19.__eq__(other=var_20)
    var_22 = 0
    assert var_22 == 0
    var_23 = -1141
    assert var_23 == -1141
    var_24 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at={
            "'. Use YYYY-MM-DD (or DD/MM/YYYY)..data_sources_):",
            "'. Use YYYY-MM-DD (or DD/MM/YYYY).'. Use YYYY-MM-DD (or DD/MM/YYYY).",
            True,
        },
        total_schedules=var_22,
        due_count=var_23,
        executed_count=var_23,
    )
    assert var_24 == SchedulerCycleResult(
        evaluated_at={
            "'. Use YYYY-MM-DD (or DD/MM/YYYY)..data_sources_):",
            True,
            "'. Use YYYY-MM-DD (or DD/MM/YYYY).'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        },
        total_schedules=0,
        due_count=-1141,
        executed_count=-1141,
        runs=[],
        upcoming_runs=[],
    )
    var_25 = lambda *args, **kwargs: "`qK"
    var_24.__eq__(other=var_25)
    var_27 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_27, collection_scheduler_.JsonScheduleRepository)
    var_0.list_schedules()


def test_51():
    var_0 = 3518
    assert var_0 == 3518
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
    var_1 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_0,
        executed_count=var_0,
        upcoming_runs=var_0,
    )
    assert var_1 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_5 = var_4.run_due_collections(
        manager=var_4,
        target_csv_path={},
        persist_to_properties_csv=var_4,
        fetch_fn=var_4,
    )
    var_4.get_next_scheduled_run()
    var_7 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_7, collection_scheduler_.JsonScheduleRepository)
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_9 = False
    assert var_9 is False
    var_8.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_9,
    )
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = False
    assert var_12 is False
    var_11.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_12
    )
    var_14 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_14, collection_scheduler_.JsonScheduleRepository)
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = float
    var_16.__eq__(other=var_17)
    var_19 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_19 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_20 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_19,
        next_scheduled_at=var_19,
        collection_result=None,
        status=var_19,
        message={},
    )
    assert var_20 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_21 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_17,
        total_schedules=var_17,
        due_count=var_14,
        executed_count=var_15,
        runs=var_19,
    )
    assert isinstance(var_21, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_21.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_21.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21.upcoming_runs == []
    var_22 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_22 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_23 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_22,
        next_scheduled_at=var_22,
        collection_result=None,
        status=var_22,
        message={},
    )
    assert var_23 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_24 = float
    var_23.__eq__(other=var_24)
    var_26 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_27 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_26,
        next_scheduled_at=var_26,
        collection_result=None,
        status=var_26,
        message={},
    )
    assert var_27 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_28 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_28, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_28.repository, collection_scheduler_.JsonScheduleRepository)
    var_28.run_due_collections(
        manager=var_28,
        target_csv_path={},
        persist_to_properties_csv=var_28,
        fetch_fn=var_28,
    )
    var_31 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_31, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_31.repository, collection_scheduler_.JsonScheduleRepository)
    var_31.run_due_collections(
        manager=var_31,
        target_csv_path={},
        persist_to_properties_csv=var_31,
        fetch_fn=var_31,
    )
    var_33 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_33 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_34 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_33,
        next_scheduled_at=var_33,
        collection_result=None,
        status=var_33,
        message={},
    )
    assert var_34 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_35 = float
    var_34.__eq__(other=var_35)
    var_37 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_22,
        schedule_name=complex(-2913.6058099, -1354.5682828),
        executed_at=var_11,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=var_22,
        status=var_5,
        message=complex(1057.31791, 570.6),
    )
    assert isinstance(var_37, collection_scheduler_.ScheduledRunRecord)
    assert var_37.schedule_id == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_37.schedule_name == (-2913.6058099 - 1354.5682828j)
    assert isinstance(var_37.executed_at, collection_scheduler_.CollectionScheduler)
    assert isinstance(
        var_37.previous_scheduled_at, collection_scheduler_.JsonScheduleRepository
    )
    assert isinstance(
        var_37.next_scheduled_at, collection_scheduler_.JsonScheduleRepository
    )
    assert var_37.collection_result == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_37.message == (1057.31791 + 570.6j)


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
    var_0.run_due_collections(
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.CollectionSchedule.from_dict(payload=[True, 12, -391])


def test_53():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
    var_2.run_due_collections(
        manager=var_2,
        target_csv_path={},
        persist_to_properties_csv=var_2,
        fetch_fn=var_2,
    )
    var_4 = "a3'SxJG{"
    assert var_4 == "a3'SxJG{"
    with pytest.raises(ScheduleError):
        var_2.set_schedule(
            name=None,
            frequency=var_2,
            scheduled_dates=var_0,
            start_date=var_4,
            min_reliability=var_1,
        )


@pytest.mark.xfail(strict=True)
def test_54():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_0.get_schedule(identifier=var_2)


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_8, collection_scheduler_.JsonScheduleRepository)
    var_8.save_all(schedules=var_6)


def test_56():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_time(raw_time=None)


@pytest.mark.xfail(strict=True)
def test_57():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = float
    var_9.__eq__(other=var_10)
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_14 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_14, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_14.repository, collection_scheduler_.JsonScheduleRepository)
    var_14.run_due_collections(
        manager=var_14,
        target_csv_path={},
        persist_to_properties_csv=var_14,
        fetch_fn=var_14,
    )
    var_14.get_next_scheduled_run(after=var_2)


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.run_due_collections(
        now=var_2, target_csv_path=419.67, deduplicate=var_2, fetch_fn=var_1
    )


@pytest.mark.xfail(strict=True)
def test_59():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    collection_scheduler_.compute_next_run_at(schedule=var_2)


@pytest.mark.xfail(strict=True)
def test_60():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    collection_scheduler_.compute_next_run_at(schedule=var_6)


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_8.get_schedule(identifier=var_4)


@pytest.mark.xfail(strict=True)
def test_62():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
    var_3 = ""
    assert var_3 == ""
    var_2.get_schedule(identifier=var_3)


def test_63():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_9,
        next_scheduled_at=var_9,
        collection_result=None,
        status=var_9,
        message={},
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_11.run_due_collections(
        manager=var_11,
        target_csv_path={},
        persist_to_properties_csv=var_11,
        fetch_fn=var_11,
    )
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_19.list_schedules()
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=var_2)


@pytest.mark.xfail(strict=True)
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
    var_0.run_due_collections(
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    collection_scheduler_.JsonScheduleRepository(
        file_path=b"\xf56\x81\xfe\xd9\x18,Xqe\x08Ab"
    )


def test_65():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.run_due_collections(
        manager=var_9,
        target_csv_path={},
        persist_to_properties_csv=var_9,
        fetch_fn=var_9,
    )
    with pytest.raises(ScheduleError):
        var_9.set_schedule(name=(2, -982.85, -2028))


@pytest.mark.xfail(strict=True)
def test_66():
    var_0 = collection_scheduler_.CollectionScheduler(repository=b"\x03I[")
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert var_0.repository == b"\x03I["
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
    var_0.run_schedule_now(identifier=var_0, manager=var_0, fetch_fn=var_0)


@pytest.mark.xfail(strict=True)
def test_67():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.list_schedules()
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = float
    var_11.__eq__(other=var_12)
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_16 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_16, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_16.repository, collection_scheduler_.JsonScheduleRepository)
    var_16.run_due_collections(
        manager=var_16,
        target_csv_path={},
        persist_to_properties_csv=var_16,
        fetch_fn=var_16,
    )
    var_19 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_19, collection_scheduler_.JsonScheduleRepository)
    var_19.save_all(schedules="*:t+c&|")


@pytest.mark.xfail(strict=True)
def test_68():
    var_0 = collection_scheduler_.CollectionScheduler(repository=2160.27)
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert var_0.repository == pytest.approx(2160.27, abs=0.01, rel=0.01)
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
    var_1 = set
    var_0.run_schedule_now(
        identifier=var_1, target_csv_path={}, persist_to_properties_csv=var_0
    )


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = collection_scheduler_.ScheduleFrequency
    assert f"{type(var_4).__module__}.{type(var_4).__qualname__}" == "enum.EnumType"
    assert len(var_4) == 4
    var_5 = collection_scheduler_.CollectionScheduler(repository=var_4)
    assert isinstance(var_5, collection_scheduler_.CollectionScheduler)
    var_5.get_schedule(identifier=b"\xdc\xf7\xdd\xf3\x18")


def test_70():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = float
    var_9.__eq__(other=var_10)
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_14 = float
    var_13.__eq__(other=var_14)
    var_16 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_16 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_16,
        next_scheduled_at=var_16,
        collection_result=None,
        status=var_16,
        message={},
    )
    assert var_17 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_18 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_18, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_18.repository, collection_scheduler_.JsonScheduleRepository)
    var_18.run_due_collections(
        manager=var_18,
        target_csv_path={},
        persist_to_properties_csv=var_18,
        fetch_fn=var_18,
    )
    var_21 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_21,
        next_scheduled_at=var_21,
        collection_result=None,
        status=var_21,
        message={},
    )
    assert var_22 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.CollectionSchedule.from_dict(payload=var_0)


@pytest.mark.xfail(strict=True)
def test_71():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    collection_scheduler_.JsonScheduleRepository(file_path=complex(299.661, -302.098))


def test_72():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = float
    var_5.__eq__(other=var_6)
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        manager=var_10,
        target_csv_path={},
        persist_to_properties_csv=var_10,
        fetch_fn=var_10,
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=var_2)


@pytest.mark.xfail(strict=True)
def test_73():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = collection_scheduler_.CollectionScheduler(repository=var_2)
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    var_4.is_due(schedule=True)


@pytest.mark.xfail(strict=True)
def test_74():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = float
    var_5.__eq__(other=var_6)
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        manager=var_10,
        target_csv_path={},
        persist_to_properties_csv=var_10,
        fetch_fn=var_10,
    )
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_19.list_schedules()
    var_21 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_21, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_21.repository, collection_scheduler_.JsonScheduleRepository)
    var_21.run_due_collections(
        manager=var_21,
        target_csv_path={},
        persist_to_properties_csv=var_21,
        fetch_fn=var_21,
    )
    var_19.remove_schedule(identifier=var_15)


@pytest.mark.xfail(strict=True)
def test_75():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_8 = var_7.__eq__(other=var_1)
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.run_due_collections(
        manager=var_9,
        target_csv_path={},
        persist_to_properties_csv=var_9,
        fetch_fn=var_9,
    )
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    collection_scheduler_.format_schedules_table(
        schedules=var_8,
        now="'. Use YYYY-MM-DD (or DD/MM/YYYY).:'. Use YYYY-MM-DD (or DD/MM/YYYY).",
    )


def test_76():
    with pytest.raises(ScheduleError):
        collection_scheduler_.CollectionSchedule.from_dict(payload=None)


@pytest.mark.xfail(strict=True)
def test_77():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.run_due_collections(
        manager=var_4,
        target_csv_path={},
        persist_to_properties_csv=var_4,
        fetch_fn=var_4,
    )
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = float
    var_9 = var_7.__eq__(other=var_8)
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_13 = var_12.list_schedules()
    var_14 = ""
    assert var_14 == ""
    collection_scheduler_.CollectionSchedule(
        name=var_9,
        frequency={-2825, "=m\\o"},
        scheduled_dates=var_13,
        days_of_week=var_8,
        start_date=var_14,
        source_type=set(),
        schedule_id=var_13,
        created_at=var_2,
    )


def test_78():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_11 = False
    assert var_11 is False
    var_10.list_schedules(active_only=var_11)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_19.run_due_collections(
        manager=var_19,
        target_csv_path={},
        persist_to_properties_csv=var_19,
        fetch_fn=var_19,
    )
    var_22 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_22 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_23 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_22,
        next_scheduled_at=var_22,
        collection_result=None,
        status=var_22,
        message={},
    )
    assert var_23 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_24 = float
    var_23.__eq__(other=var_24)
    with pytest.raises(ScheduleError):
        var_19.set_schedule(name=var_17, scheduled_dates=set(), day_of_month=var_2)


@pytest.mark.xfail(strict=True)
def test_79():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = float
    var_5.__eq__(other=var_6)
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.list_schedules()
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_13 = False
    assert var_13 is False
    var_12.list_schedules(active_only=var_13)
    var_15 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_15, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_15.repository, collection_scheduler_.JsonScheduleRepository)
    var_15.run_due_collections(
        manager=var_15,
        target_csv_path={},
        persist_to_properties_csv=var_15,
        fetch_fn=var_15,
    )
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_19 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_20 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_19,
        next_scheduled_at=var_19,
        collection_result=None,
        status=var_19,
        message={},
    )
    assert var_20 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_21 = float
    var_20.__eq__(other=var_21)
    var_23 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_23 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_24 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_23,
        next_scheduled_at=var_23,
        collection_result=None,
        status=var_23,
        message={},
    )
    assert var_24 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_25 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_25, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_25.repository, collection_scheduler_.JsonScheduleRepository)
    var_25.run_due_collections(
        manager=var_25,
        target_csv_path={},
        persist_to_properties_csv=var_25,
        fetch_fn=var_25,
    )
    var_28 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_28, collection_scheduler_.JsonScheduleRepository)
    var_28.save_all(schedules=var_6)


def test_80():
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
    var_1 = 'n?63J.CuS)7"'
    assert var_1 == 'n?63J.CuS)7"'
    var_2 = lambda *args, **kwargs: "#^FT=}Sj\\H{Ks}IC@jW"
    with pytest.raises(ScheduleError):
        var_0.set_schedule(name=var_1, days_of_week=var_2, is_active=var_2)


def test_81():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = float
    var_9.__eq__(other=var_10)
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_14 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_14, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_14.repository, collection_scheduler_.JsonScheduleRepository)
    var_15 = var_14.run_due_collections(
        manager=var_14,
        target_csv_path={},
        persist_to_properties_csv=var_14,
        fetch_fn=var_14,
    )
    var_16 = var_15.__eq__(other=var_9)
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
    var_18 = False
    assert var_18 is False
    var_17.list_schedules(active_only=var_18)
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=var_16)


def test_82():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = collection_scheduler_.ScheduledRunRecord
    var_4 = 773.48
    assert var_4 == pytest.approx(773.48, abs=0.01, rel=0.01)
    with pytest.raises(ScheduleError):
        var_0.set_schedule(
            name=var_3, scheduled_dates=var_3, day_of_month=var_1, min_reliability=var_4
        )


@pytest.mark.xfail(strict=True)
def test_83():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        manager=var_10,
        target_csv_path={},
        persist_to_properties_csv=var_10,
        fetch_fn=var_10,
    )
    var_10.get_next_scheduled_run(after=0)


@pytest.mark.xfail(strict=True)
def test_84():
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
    var_1 = "(6: _&\\Mu?nf)l=yf#"
    assert var_1 == "(6: _&\\Mu?nf)l=yf#"
    var_2 = False
    assert var_2 is False
    var_0.run_schedule_now(
        identifier=var_1, manager=[], deduplicate=var_2, fetch_fn=var_2
    )


@pytest.mark.xfail(strict=True)
def test_85():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = float
    var_5.__eq__(other=var_6)
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.list_schedules()
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_13 = False
    assert var_13 is False
    var_12.list_schedules(active_only=var_13)
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = float
    var_16.__eq__(other=var_17)
    var_19 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_19 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_20 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_19,
        next_scheduled_at=var_19,
        collection_result=None,
        status=var_19,
        message={},
    )
    assert var_20 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_21 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_21, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_21.repository, collection_scheduler_.JsonScheduleRepository)
    var_21.run_due_collections(
        manager=var_21,
        target_csv_path={},
        persist_to_properties_csv=var_21,
        fetch_fn=var_21,
    )
    var_21.get_schedule(identifier=var_8)


@pytest.mark.xfail(strict=True)
def test_86():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.list_schedules()
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_11 = False
    assert var_11 is False
    var_10.list_schedules(active_only=var_11)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_19.run_due_collections(
        manager=var_19,
        target_csv_path={},
        persist_to_properties_csv=var_19,
        fetch_fn=var_19,
    )
    var_22 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_22 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_23 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_22,
        next_scheduled_at=var_22,
        collection_result=None,
        status=var_22,
        message={},
    )
    assert var_23 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_24 = float
    var_23.__eq__(other=var_24)
    var_26 = "Display configured collection schedules and upcoming run times."
    assert var_26 == "Display configured collection schedules and upcoming run times."
    var_19.get_schedule(identifier=var_26)


@pytest.mark.xfail(strict=True)
def test_87():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.list_schedules()
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_11 = False
    assert var_11 is False
    var_10.list_schedules(active_only=var_11)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_19.run_due_collections(
        manager=var_19,
        target_csv_path={},
        persist_to_properties_csv=var_19,
        fetch_fn=var_19,
    )
    var_22 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_22 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_23 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_22,
        next_scheduled_at=var_22,
        collection_result=None,
        status=var_22,
        message={},
    )
    assert var_23 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_0.get_schedule(identifier=var_0)


@pytest.mark.xfail(strict=True)
def test_88():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    collection_scheduler_.JsonScheduleRepository(file_path=var_1)


def test_89():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.list_schedules()
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_11 = False
    assert var_11 is False
    var_10.list_schedules(active_only=var_11)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = float
    var_16.__eq__(other=var_17)
    var_19 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_19 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_20 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_19,
        next_scheduled_at=var_19,
        collection_result=None,
        status=var_19,
        message={},
    )
    assert var_20 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_21 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_21, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_21.repository, collection_scheduler_.JsonScheduleRepository)
    var_21.run_due_collections(
        manager=var_21,
        target_csv_path={},
        persist_to_properties_csv=var_21,
        fetch_fn=var_21,
    )
    var_24 = collection_scheduler_.JsonScheduleRepository
    var_25 = set
    with pytest.raises(ScheduleError):
        var_6.update_schedule(
            identifier=var_24,
            name=complex(-1025.0, -1677.374),
            frequency=var_7,
            source_type=var_25,
            is_active=False,
        )


def test_90():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = float
    var_12.__eq__(other=var_13)
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=False)


def test_91():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_3 = var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_11 = False
    assert var_11 is False
    var_10.list_schedules(active_only=var_11)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
    var_17.run_due_collections(
        manager=var_17,
        target_csv_path={},
        persist_to_properties_csv=var_17,
        fetch_fn=var_17,
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_time(raw_time=var_3)


@pytest.mark.xfail(strict=True)
def test_92():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_9 = False
    assert var_9 is False
    var_8.list_schedules(active_only=var_9)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = float
    var_18.__eq__(other=var_19)
    var_21 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_21,
        next_scheduled_at=var_21,
        collection_result=None,
        status=var_21,
        message={},
    )
    assert var_22 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_24 = var_23.run_due_collections(
        manager=var_23,
        target_csv_path={},
        persist_to_properties_csv=var_23,
        fetch_fn=var_23,
    )
    var_25 = var_24.__eq__(other=var_18)
    var_26 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_26, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_26.repository, collection_scheduler_.JsonScheduleRepository)
    var_26.run_due_collections(
        manager=var_26,
        target_csv_path={},
        persist_to_properties_csv=var_26,
        fetch_fn=var_26,
    )
    collection_scheduler_.format_scheduler_cycle_report(result=var_25)


def test_93():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = float
    var_5.__eq__(other=var_6)
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        manager=var_10,
        target_csv_path={},
        persist_to_properties_csv=var_10,
        fetch_fn=var_10,
    )
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.run_due_collections(
        manager=var_13,
        target_csv_path={},
        persist_to_properties_csv=var_13,
        fetch_fn=var_13,
    )
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
    var_18 = False
    assert var_18 is False
    var_17.list_schedules(active_only=var_18)
    with pytest.raises(ScheduleError):
        var_10.set_schedule(
            name={"  ": 511, "(none)": 1773.14, "Collection failure record '": True},
            run_time="'. Use YYYY-MM-DD (or DD/MM/YYYY).-, resolved: ",
            days_of_week=var_16,
            source_type=(312.55, "Ikg!EF", ""),
        )


@pytest.mark.xfail(strict=True)
def test_94():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_9,
        next_scheduled_at=var_9,
        collection_result=None,
        status=var_9,
        message={},
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_11 = float
    var_10.__eq__(other=var_11)
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.run_due_collections(
        manager=var_13,
        target_csv_path={},
        persist_to_properties_csv=var_13,
        fetch_fn=var_13,
    )
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
    var_18 = False
    assert var_18 is False
    var_17.list_schedules(active_only=var_18)
    var_20 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_20 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_21 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_20,
        next_scheduled_at=var_20,
        collection_result=None,
        status=var_20,
        message={},
    )
    assert var_21 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_22 = float
    var_21.__eq__(other=var_22)
    var_24 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_24 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_25 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_24,
        next_scheduled_at=var_24,
        collection_result=None,
        status=var_24,
        message={},
    )
    assert var_25 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_26 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_26, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_26.repository, collection_scheduler_.JsonScheduleRepository)
    var_26.list_schedules()
    var_28 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_28 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_29 = 1976.07
    assert var_29 == pytest.approx(1976.07, abs=0.01, rel=0.01)
    var_6.set_schedule(name=var_28, min_reliability=var_29, source_type=var_16)


@pytest.mark.xfail(strict=True)
def test_95():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_8 = var_7.__eq__(other=var_1)
    var_9 = collection_scheduler_.JsonScheduleRepository(file_path=var_4)
    assert isinstance(var_9, collection_scheduler_.JsonScheduleRepository)
    var_9.save_all(schedules=var_8)


@pytest.mark.xfail(strict=True)
def test_96():
    var_0 = collection_scheduler_.CollectionScheduler(repository=[])
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert var_0.repository == []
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
    var_0.list_schedules()


@pytest.mark.xfail(strict=True)
def test_97():
    var_0 = collection_scheduler_.CollectionScheduler(repository=None)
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
    var_0.remove_schedule(identifier=var_0)


def test_98():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_5 = False
    assert var_5 is False
    var_4.list_schedules(active_only=var_5)
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = float
    var_8.__eq__(other=var_9)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.run_due_collections(
        manager=var_13,
        target_csv_path={},
        persist_to_properties_csv=var_13,
        fetch_fn=var_13,
    )
    var_16 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_16 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_16,
        next_scheduled_at=var_16,
        collection_result=None,
        status=var_16,
        message={},
    )
    assert var_17 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_18 = float
    var_17.__eq__(other=var_18)
    var_20 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_20 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_21 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_20,
        next_scheduled_at=var_20,
        collection_result=None,
        status=var_20,
        message={},
    )
    assert var_21 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_22 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_22, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_22.repository, collection_scheduler_.JsonScheduleRepository)
    var_22.list_schedules()
    var_24 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_24 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_25 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_24,
        next_scheduled_at=var_24,
        collection_result=None,
        status=var_24,
        message={},
    )
    assert var_25 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_26 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_26, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_26.repository, collection_scheduler_.JsonScheduleRepository)
    var_26.run_due_collections(
        manager=var_26,
        target_csv_path={},
        persist_to_properties_csv=var_26,
        fetch_fn=var_26,
    )
    var_17.__eq__(other=1)


def test_99():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_1.__eq__(other=var_6)


@pytest.mark.xfail(strict=True)
def test_100():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = float
    var_12.__eq__(other=var_13)
    var_15 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_15, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_15.repository, collection_scheduler_.JsonScheduleRepository)
    var_16 = False
    assert var_16 is False
    var_15.list_schedules(active_only=var_16)
    var_18 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_18 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_18,
        next_scheduled_at=var_18,
        collection_result=None,
        status=var_18,
        message={},
    )
    assert var_19 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_20 = float
    var_19.__eq__(other=var_20)
    var_22 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_22 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_23 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_22,
        next_scheduled_at=var_22,
        collection_result=None,
        status=var_22,
        message={},
    )
    assert var_23 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_24 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_24, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_24.repository, collection_scheduler_.JsonScheduleRepository)
    var_24.list_schedules()
    var_26 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_27 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_26,
        next_scheduled_at=var_26,
        collection_result=None,
        status=var_26,
        message={},
    )
    assert var_27 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_28 = True
    assert var_28 is True
    var_8.run_schedule_now(identifier=var_13, now=var_1, deduplicate=var_28)


def test_101():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_3 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_3,
        next_scheduled_at=var_3,
        collection_result=None,
        status=var_3,
        message={},
    )
    assert var_4 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_5 = float
    var_4.__eq__(other=var_5)
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.list_schedules()
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = float
    var_12.__eq__(other=var_13)
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
    var_17.run_due_collections(
        manager=var_17,
        target_csv_path={},
        persist_to_properties_csv=var_17,
        fetch_fn=var_17,
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_time(raw_time=())


def test_102():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = "Inactive-.html-'. Use YYYY-MM-DD (or DD/MM/YYYY).-Source identifier must be a non-empty string."
    assert (
        var_3
        == "Inactive-.html-'. Use YYYY-MM-DD (or DD/MM/YYYY).-Source identifier must be a non-empty string."
    )
    with pytest.raises(ScheduleError):
        var_0.update_schedule(
            identifier=var_3,
            scheduled_dates=859,
            days_of_week=var_0,
            day_of_month={-331.66, 1239.12},
            source_type=-394,
            reference_now=b"\xa9A",
        )


@pytest.mark.xfail(strict=True)
def test_103():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = float
    var_7.__eq__(other=var_8)
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.list_schedules()
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_16 = float
    var_15.__eq__(other=var_16)
    var_18 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_18 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_18,
        next_scheduled_at=var_18,
        collection_result=None,
        status=var_18,
        message={},
    )
    assert var_19 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_20 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_20, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_20.repository, collection_scheduler_.JsonScheduleRepository)
    var_20.run_due_collections(
        manager=var_20,
        target_csv_path={},
        persist_to_properties_csv=var_20,
        fetch_fn=var_20,
    )
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_24 = False
    assert var_24 is False
    var_23.list_schedules(active_only=var_24)
    var_26 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_26, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_26.repository, collection_scheduler_.JsonScheduleRepository)
    var_26.run_due_collections(
        manager=var_26,
        target_csv_path={},
        persist_to_properties_csv=var_26,
        fetch_fn=var_26,
    )
    collection_scheduler_.format_schedules_table(schedules=-1728.57)


def test_104():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_date(raw_date=complex(3254.0, 356.89))


@pytest.mark.xfail(strict=True)
def test_105():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = False
    assert var_12 is False
    var_11.list_schedules(active_only=var_12)
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_16 = "]C*v\rb0LZM2(N\nS$IQ8"
    assert var_16 == "]C*v\rb0LZM2(N\nS$IQ8"
    collection_scheduler_.CollectionSchedule(
        name=var_16,
        scheduled_dates=var_4,
        is_active=var_2,
        schedule_id=var_12,
        next_run_at=-3097,
        updated_at=var_14,
    )


def test_106():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_3 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_3,
        next_scheduled_at=var_3,
        collection_result=None,
        status=var_3,
        message={},
    )
    assert var_4 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_5 = float
    var_4.__eq__(other=var_5)
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_dates(raw_dates=var_0)


def test_107():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    with pytest.raises(ScheduleError):
        collection_scheduler_.CollectionSchedule.from_dict(payload=var_4)


@pytest.mark.xfail(strict=True)
def test_108():
    collection_scheduler_.JsonScheduleRepository(file_path=3)


def test_109():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_dates(raw_dates=-2044)


def test_110():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.list_schedules()
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_11 = False
    assert var_11 is False
    var_10.list_schedules(active_only=var_11)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_time(raw_time=var_7)


@pytest.mark.xfail(strict=True)
def test_111():
    var_0 = 3518
    assert var_0 == 3518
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
    var_1 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_0,
        executed_count=var_0,
        upcoming_runs=var_0,
    )
    assert var_1 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
    var_2.run_due_collections(
        manager=var_2,
        target_csv_path={},
        persist_to_properties_csv=var_2,
        fetch_fn=var_2,
    )
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = float
    var_7.__eq__(other=var_8)
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.list_schedules()
    collection_scheduler_.format_scheduler_cycle_report(result=var_7)


@pytest.mark.xfail(strict=True)
def test_112():
    var_0 = collection_scheduler_.CollectionScheduler(repository=())
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert var_0.repository == ()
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
    var_0.list_schedules()


@pytest.mark.xfail(strict=True)
def test_113():
    collection_scheduler_.format_schedules_table(schedules="'x$:L_)\"<cO1c>@j")


def test_114():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=var_5)


@pytest.mark.xfail(strict=True)
def test_115():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = float
    var_12.__eq__(other=var_13)
    var_15 = 3518
    assert var_15 == 3518
    var_16 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_15,
        executed_count=var_15,
        upcoming_runs=var_15,
    )
    assert var_16 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_20 = False
    assert var_20 is False
    var_19.list_schedules(active_only=var_20)
    var_22 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_22 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_23 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_22,
        next_scheduled_at=var_22,
        collection_result=None,
        status=var_22,
        message={},
    )
    assert var_23 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_24 = float
    var_23.__eq__(other=var_24)
    var_26 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_27 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_26,
        next_scheduled_at=var_26,
        collection_result=None,
        status=var_26,
        message={},
    )
    assert var_27 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_28 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_28, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_28.repository, collection_scheduler_.JsonScheduleRepository)
    var_28.list_schedules()
    var_30 = set
    var_19.get_schedule(identifier=var_30)


@pytest.mark.xfail(strict=True)
def test_116():
    collection_scheduler_.EnumDict()


def test_117():
    var_0 = 3518
    assert var_0 == 3518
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
    var_1 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_0,
        executed_count=var_0,
        upcoming_runs=var_0,
    )
    assert var_1 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.list_schedules()
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = float
    var_11.__eq__(other=var_12)
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_16 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_16, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_16.repository, collection_scheduler_.JsonScheduleRepository)
    var_17 = var_16.run_due_collections(
        manager=var_16,
        target_csv_path={},
        persist_to_properties_csv=var_16,
        fetch_fn=var_16,
    )
    var_18 = var_17.__eq__(other=var_11)
    var_19 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_19 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_20 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_19,
        next_scheduled_at=var_19,
        collection_result=None,
        status=var_19,
        message={},
    )
    assert var_20 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_21 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_21, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_21.repository, collection_scheduler_.JsonScheduleRepository)
    var_21.run_due_collections(
        manager=var_21,
        target_csv_path={},
        persist_to_properties_csv=var_21,
        fetch_fn=var_21,
    )
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_24 = False
    assert var_24 is False
    var_23.list_schedules(active_only=var_24)
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_dates(raw_dates=var_18)


def test_118():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_date(
            raw_date={
                "Unable to read CSV file '": "\n        Retry a previously failed property data collection task by failure ID, source ID, or source name.\n        Persists newly recovered unique records and updates failure status ('resolved' or 'permanently_failed').\n        B'. Use YYYY-MM-DD (or DD/MM/YYYY).B'. Use YYYY-MM-DD (or DD/MM/YYYY).",
                "Active": False,
            }
        )


@pytest.mark.xfail(strict=True)
def test_119():
    var_0 = collection_scheduler_.CollectionScheduler(repository="aBWA\\T")
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert var_0.repository == "aBWA\\T"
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
    var_1 = True
    assert var_1 is True
    var_0.run_due_collections(now=(960,), deduplicate=var_1)


@pytest.mark.xfail(strict=True)
def test_120():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler(repository=var_5)
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert var_6.repository == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    collection_scheduler_.format_next_schedule_summary(scheduler=var_6, now=var_2)


def test_121():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_3 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_3,
        next_scheduled_at=var_3,
        collection_result=None,
        status=var_3,
        message={},
    )
    assert var_4 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_5 = float
    var_4.__eq__(other=var_5)
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.run_due_collections(
        manager=var_9,
        target_csv_path={},
        persist_to_properties_csv=var_9,
        fetch_fn=var_9,
    )
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    with pytest.raises(ScheduleError):
        var_0.set_schedule(
            name=var_5,
            frequency=-1696,
            days_of_week=var_1,
            reference_now=complex(3198.01, -15.8557),
        )


def test_122():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.list_schedules()
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_11 = False
    assert var_11 is False
    var_10.list_schedules(active_only=var_11)
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.run_due_collections(
        manager=var_13,
        target_csv_path={},
        persist_to_properties_csv=var_13,
        fetch_fn=var_13,
    )
    var_15 = 3518
    assert var_15 == 3518
    var_16 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_15,
        executed_count=var_15,
        upcoming_runs=var_15,
    )
    assert var_16 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = float
    var_18.__eq__(other=var_19)
    var_21 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_21,
        next_scheduled_at=var_21,
        collection_result=None,
        status=var_21,
        message={},
    )
    assert var_22 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.run_due_collections(
        manager=var_23,
        target_csv_path={},
        persist_to_properties_csv=var_23,
        fetch_fn=var_23,
    )
    var_26 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_27 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_26,
        next_scheduled_at=var_26,
        collection_result=None,
        status=var_26,
        message={},
    )
    assert var_27 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_28 = float
    var_27.__eq__(other=var_28)
    with pytest.raises(ScheduleError):
        var_10.update_schedule(
            identifier=complex(-546.90481, 3244.2763),
            start_date=complex(2840.0, 1395.593),
            is_active={True, -1190.14, True},
        )


@pytest.mark.xfail(strict=True)
def test_123():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = False
    assert var_12 is False
    var_11.list_schedules(active_only=var_12)
    var_14 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_14, collection_scheduler_.JsonScheduleRepository)
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = float
    var_16.__eq__(other=var_17)
    var_19 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_19 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_20 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_19,
        next_scheduled_at=var_19,
        collection_result=None,
        status=var_19,
        message={},
    )
    assert var_20 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_21 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_21, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_21.repository, collection_scheduler_.JsonScheduleRepository)
    var_21.list_schedules()
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.run_due_collections(
        manager=var_23,
        target_csv_path={},
        persist_to_properties_csv=var_23,
        fetch_fn=var_23,
    )
    var_25 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_25 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_26 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_25,
        next_scheduled_at=var_25,
        collection_result=None,
        status=var_25,
        message={},
    )
    assert var_26 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_27 = float
    var_26.__eq__(other=var_27)
    collection_scheduler_.format_scheduler_cycle_report(result=var_4)


@pytest.mark.xfail(strict=True)
def test_124():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_9,
        next_scheduled_at=var_9,
        collection_result=None,
        status=var_9,
        message={},
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = False
    assert var_12 is False
    var_11.list_schedules(active_only=var_12)
    var_14 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_14, collection_scheduler_.JsonScheduleRepository)
    var_11.remove_schedule(identifier=var_10)


@pytest.mark.xfail(strict=True)
def test_125():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = float
    var_9.__eq__(other=var_10)
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.run_due_collections(
        manager=var_12,
        target_csv_path={},
        persist_to_properties_csv=var_12,
        fetch_fn=var_12,
    )
    var_14 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_14, collection_scheduler_.JsonScheduleRepository)
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
    var_18 = False
    assert var_18 is False
    var_17.list_schedules(active_only=var_18)
    var_20 = 3518
    assert var_20 == 3518
    var_21 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_20,
        executed_count=var_20,
        upcoming_runs=var_20,
    )
    assert var_21 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_22 = ""
    assert var_22 == ""
    var_6.remove_schedule(identifier=var_22)


@pytest.mark.xfail(strict=True)
def test_126():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_0.get_schedule(identifier=b"\xdb\xd3dY(\xf4@\x9f\x9f\x0f\x0e\xe5")


@pytest.mark.xfail(strict=True)
def test_127():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    collection_scheduler_.compute_next_run_at(schedule=var_1)


@pytest.mark.xfail(strict=True)
def test_128():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = 3518
    assert var_4 == 3518
    var_5 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_4,
        executed_count=var_4,
        upcoming_runs=var_4,
    )
    assert var_5 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    collection_scheduler_.format_next_schedule_summary(scheduler=True)


@pytest.mark.xfail(strict=True)
def test_129():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_4.run_due_collections(
        manager=var_4,
        target_csv_path={},
        persist_to_properties_csv=var_4,
        fetch_fn=var_4,
    )
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = 3518
    assert var_8 == 3518
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_8,
        executed_count=var_8,
        upcoming_runs=var_8,
    )
    assert var_9 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_11 = False
    assert var_11 is False
    var_10.list_schedules(active_only=var_11)
    var_13 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_13, collection_scheduler_.JsonScheduleRepository)
    collection_scheduler_.CollectionSchedule(
        name=var_2, is_active=b"s\x9b\x88\xc9\x9b\t"
    )


@pytest.mark.xfail(strict=True)
def test_130():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_3 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_3,
        next_scheduled_at=var_3,
        collection_result=None,
        status=var_3,
        message={},
    )
    assert var_4 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_5 = float
    var_4.__eq__(other=var_5)
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.run_due_collections(
        manager=var_9,
        target_csv_path={},
        persist_to_properties_csv=var_9,
        fetch_fn=var_9,
    )
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    collection_scheduler_.format_schedules_table(schedules=var_5)


@pytest.mark.xfail(strict=True)
def test_131():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = float
    var_5.__eq__(other=var_6)
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        manager=var_10,
        target_csv_path={},
        persist_to_properties_csv=var_10,
        fetch_fn=var_10,
    )
    collection_scheduler_.format_next_schedule_summary(scheduler=var_10, now=-1243)


def test_132():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_3 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_3,
        next_scheduled_at=var_3,
        collection_result=None,
        status=var_3,
        message={},
    )
    assert var_4 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_5 = float
    var_6 = var_4.__eq__(other=var_5)
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.run_due_collections(
        manager=var_9,
        target_csv_path={},
        persist_to_properties_csv=var_9,
        fetch_fn=var_9,
    )
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_14 = float
    var_13.__eq__(other=var_14)
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_dates(raw_dates=var_6)


@pytest.mark.xfail(strict=True)
def test_133():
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
    var_1 = True
    assert var_1 is True
    var_0.run_schedule_now(
        identifier=var_0, manager=[], persist_to_properties_csv=var_1
    )


def test_134():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = False
    assert var_7 is False
    var_6.list_schedules(active_only=var_7)
    var_9 = 3518
    assert var_9 == 3518
    var_10 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_9,
        executed_count=var_9,
        upcoming_runs=var_9,
    )
    assert var_10 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_13, collection_scheduler_.JsonScheduleRepository)
    var_14 = "D\"+e]?z'5k"
    assert var_14 == "D\"+e]?z'5k"
    with pytest.raises(ScheduleError):
        var_6.update_schedule(
            identifier=var_14, frequency=[], scheduled_dates=[], start_date=None
        )


@pytest.mark.xfail(strict=True)
def test_135():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_9,
        next_scheduled_at=var_9,
        collection_result=None,
        status=var_9,
        message={},
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_11 = float
    var_10.__eq__(other=var_11)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_15, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_15.repository, collection_scheduler_.JsonScheduleRepository)
    var_15.list_schedules()
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_19.run_due_collections(
        manager=var_19,
        target_csv_path={},
        persist_to_properties_csv=var_19,
        fetch_fn=var_19,
    )
    var_21 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_21, collection_scheduler_.JsonScheduleRepository)
    var_22 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_22, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_22.repository, collection_scheduler_.JsonScheduleRepository)
    var_23 = False
    assert var_23 is False
    var_22.list_schedules(active_only=var_23)
    collection_scheduler_.format_next_schedule_summary(scheduler=var_2)


def test_136():
    var_0 = collection_scheduler_.format_schedules_table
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
        collection_scheduler_.CollectionSchedule.from_dict(payload=var_0)


@pytest.mark.xfail(strict=True)
def test_137():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = 3518
    assert var_2 == 3518
    var_3 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_2,
        executed_count=var_2,
        upcoming_runs=var_2,
    )
    assert var_3 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_5 = False
    assert var_5 is False
    var_4.list_schedules(active_only=var_5)
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = float
    var_8.__eq__(other=var_9)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.list_schedules()
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = float
    var_16.__eq__(other=var_17)
    var_19 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_19 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_20 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_19,
        next_scheduled_at=var_19,
        collection_result=None,
        status=var_19,
        message={},
    )
    assert var_20 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_21 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_21, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_21.repository, collection_scheduler_.JsonScheduleRepository)
    var_21.run_due_collections(
        manager=var_21,
        target_csv_path={},
        persist_to_properties_csv=var_21,
        fetch_fn=var_21,
    )
    var_4.is_due(schedule=var_9)


def test_138():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = var_6.list_schedules()
    var_8 = 3518
    assert var_8 == 3518
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_8,
        executed_count=var_8,
        upcoming_runs=var_8,
    )
    assert var_9 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    with pytest.raises(ScheduleError):
        var_6.set_schedule(name=var_7, days_of_week=var_2)


@pytest.mark.xfail(strict=True)
def test_139():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
    var_3 = False
    assert var_3 is False
    var_2.list_schedules(active_only=var_3)
    var_5 = 3518
    assert var_5 == 3518
    var_6 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_5,
        executed_count=var_5,
        upcoming_runs=var_5,
    )
    assert var_6 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = float
    var_8.__eq__(other=var_9)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.run_due_collections(
        manager=var_13,
        target_csv_path={},
        persist_to_properties_csv=var_13,
        fetch_fn=var_13,
    )
    var_16 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_16, collection_scheduler_.JsonScheduleRepository)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = float
    var_18.__eq__(other=var_19)
    var_21 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_21,
        next_scheduled_at=var_21,
        collection_result=None,
        status=var_21,
        message={},
    )
    assert var_22 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.list_schedules()
    var_25 = "WECE?["
    assert var_25 == "WECE?["
    var_26 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_27 = 10.0
    assert var_27 == pytest.approx(10.0, abs=0.01, rel=0.01)
    collection_scheduler_.CollectionSchedule(
        name=var_25,
        run_time=1031.03,
        days_of_week="\nAdded source ',(?:gbp|usd|eur|[Â£$â‚¬])\\s*([+-]?\\d+(?:,\\d{3})*(?:\\.\\d+)?)\\s*([km])?(?:\\s*(?:per\\s+(?:week|month)|pw|pcm|/week|/month))?",
        start_date=var_26,
        min_reliability=var_27,
        last_run_at={},
    )


@pytest.mark.xfail(strict=True)
def test_140():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_10 = var_9.run_due_collections(
        manager=var_9,
        target_csv_path={},
        persist_to_properties_csv=var_9,
        fetch_fn=var_9,
    )
    var_11 = 3518
    assert var_11 == 3518
    var_12 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_11,
        executed_count=var_11,
        upcoming_runs=var_11,
    )
    assert var_12 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_19.list_schedules()
    var_21 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_21,
        next_scheduled_at=var_21,
        collection_result=None,
        status=var_21,
        message={},
    )
    assert var_22 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_23 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_23, collection_scheduler_.JsonScheduleRepository)
    var_24 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_24, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_24.repository, collection_scheduler_.JsonScheduleRepository)
    var_25 = False
    assert var_25 is False
    var_24.list_schedules(active_only=var_25)
    var_6.run_schedule_now(identifier=var_10, fetch_fn=None)


@pytest.mark.xfail(strict=True)
def test_141():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.list_schedules()
    var_6.get_schedule(identifier=set())


@pytest.mark.xfail(strict=True)
def test_142():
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
    var_1 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_1 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_1,
        next_scheduled_at=var_1,
        collection_result=None,
        status=var_1,
        message={},
    )
    assert var_2 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_3 = float
    var_4 = var_2.__eq__(other=var_3)
    var_5 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_5 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_6 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_5,
        next_scheduled_at=var_5,
        collection_result=None,
        status=var_5,
        message={},
    )
    assert var_6 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = float
    var_8.__eq__(other=var_9)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.run_due_collections(
        manager=var_13,
        target_csv_path={},
        persist_to_properties_csv=var_13,
        fetch_fn=var_13,
    )
    var_13.run_schedule_now(
        identifier=var_11,
        now=var_6,
        target_csv_path=b"\x848x\xbe2\x81\x81>\x9d\x8d\x10 -\xd6\x8e",
        persist_to_properties_csv=var_4,
    )


@pytest.mark.xfail(strict=True)
def test_143():
    var_0 = 3518
    assert var_0 == 3518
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
    var_1 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_0,
        executed_count=var_0,
        upcoming_runs=var_0,
    )
    assert var_1 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = float
    var_7.__eq__(other=var_8)
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.run_due_collections(
        manager=var_12,
        target_csv_path={},
        persist_to_properties_csv=var_12,
        fetch_fn=var_12,
    )
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12.remove_schedule(identifier=var_2)


@pytest.mark.xfail(strict=True)
def test_144():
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
    var_1 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_1 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_1,
        next_scheduled_at=var_1,
        collection_result=None,
        status=var_1,
        message={},
    )
    assert var_2 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_3 = 3518
    assert var_3 == 3518
    var_4 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_3,
        executed_count=var_3,
        upcoming_runs=var_3,
    )
    assert var_4 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_5 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_5, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_5.repository, collection_scheduler_.JsonScheduleRepository)
    var_6 = False
    assert var_6 is False
    var_5.list_schedules(active_only=var_6)
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_9 = False
    assert var_9 is False
    var_8.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_9,
    )
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_11.run_due_collections(
        manager=var_11,
        target_csv_path={},
        persist_to_properties_csv=var_11,
        fetch_fn=var_11,
    )
    var_11.remove_schedule(identifier=var_3)


def test_145():
    var_0 = 3518
    assert var_0 == 3518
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
    var_1 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_0,
        executed_count=var_0,
        upcoming_runs=var_0,
    )
    assert var_1 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_8.run_due_collections(
        manager=var_8,
        target_csv_path={},
        persist_to_properties_csv=var_8,
        fetch_fn=var_8,
    )
    with pytest.raises(ScheduleError):
        var_8.update_schedule(
            identifier=var_2,
            name=var_0,
            is_active=b"L\xec\xde:~\xb1;",
            reference_now=-790,
        )


def test_146():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_8, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_8.repository, collection_scheduler_.JsonScheduleRepository)
    var_9 = False
    assert var_9 is False
    var_8.list_schedules(active_only=var_9)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = float
    var_12.__eq__(other=var_13)
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
    var_17.run_due_collections(
        manager=var_17,
        target_csv_path={},
        persist_to_properties_csv=var_17,
        fetch_fn=var_17,
    )
    var_20 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_20, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_20.repository, collection_scheduler_.JsonScheduleRepository)
    var_21 = False
    assert var_21 is False
    var_20.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_21,
    )
    with pytest.raises(ScheduleError):
        var_17.set_schedule(
            name="9'. Use YYYY-MM-DD (or DD/MM/YYYY).9'. Use YYYY-MM-DD (or DD/MM/YYYY).9apartment",
            run_time=var_4,
            scheduled_dates=var_0,
            day_of_month=var_21,
            start_date=2810,
            source_type=var_21,
            reference_now='n08"P',
        )


def test_147():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=-1343)


@pytest.mark.xfail(strict=True)
def test_148():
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
    var_1 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_1, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_1.repository, collection_scheduler_.JsonScheduleRepository)
    var_2 = False
    assert var_2 is False
    var_1.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_2,
    )
    var_4 = ":a(il@1\r&$A4"
    assert var_4 == ":a(il@1\r&$A4"
    var_1.remove_schedule(identifier=var_4)


def test_149():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
    var_3 = False
    assert var_3 is False
    var_2.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_3,
    )
    var_5 = 3518
    assert var_5 == 3518
    var_6 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_5,
        executed_count=var_5,
        upcoming_runs=var_5,
    )
    assert var_6 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_7 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_7, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_7.repository, collection_scheduler_.JsonScheduleRepository)
    var_8 = False
    assert var_8 is False
    var_7.list_schedules(active_only=var_8)
    var_10 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_10, collection_scheduler_.JsonScheduleRepository)
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_11.run_due_collections(
        manager=var_11,
        target_csv_path={},
        persist_to_properties_csv=var_11,
        fetch_fn=var_11,
    )
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = float
    var_14.__eq__(other=var_15)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = float
    var_18.__eq__(other=var_19)
    var_21 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_21,
        next_scheduled_at=var_21,
        collection_result=None,
        status=var_21,
        message={},
    )
    assert var_22 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.list_schedules()
    var_25 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_25 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_26 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_25,
        next_scheduled_at=var_25,
        collection_result=None,
        status=var_25,
        message={},
    )
    assert var_26 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_27 = float
    var_26.__eq__(other=var_27)
    var_29 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_29 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_30 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_29,
        next_scheduled_at=var_29,
        collection_result=None,
        status=var_29,
        message={},
    )
    assert var_30 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_31 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_31, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_31.repository, collection_scheduler_.JsonScheduleRepository)
    var_31.run_due_collections(
        manager=var_31,
        target_csv_path={},
        persist_to_properties_csv=var_31,
        fetch_fn=var_31,
    )
    with pytest.raises(ScheduleError):
        var_11.update_schedule(
            identifier=var_25,
            frequency=(),
            run_time=complex(34.789549, -1110.4758),
            scheduled_dates=var_6,
            start_date=complex(2524.1315838, -1827.74214),
        )


@pytest.mark.xfail(strict=True)
def test_150():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_3 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_3,
        next_scheduled_at=var_3,
        collection_result=None,
        status=var_3,
        message={},
    )
    assert var_4 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_5 = float
    var_4.__eq__(other=var_5)
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.run_due_collections(
        manager=var_9,
        target_csv_path={},
        persist_to_properties_csv=var_9,
        fetch_fn=var_9,
    )
    var_12 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_12 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_13 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_12,
        next_scheduled_at=var_12,
        collection_result=None,
        status=var_12,
        message={},
    )
    assert var_13 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_14 = float
    var_13.__eq__(other=var_14)
    var_16 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_16 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_17 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_16,
        next_scheduled_at=var_16,
        collection_result=None,
        status=var_16,
        message={},
    )
    assert var_17 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_18 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_18, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_18.repository, collection_scheduler_.JsonScheduleRepository)
    var_18.list_schedules()
    var_20 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_20, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_20.repository, collection_scheduler_.JsonScheduleRepository)
    var_21 = False
    assert var_21 is False
    var_20.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_21,
    )
    var_23 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_23 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_24 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_23,
        next_scheduled_at=var_23,
        collection_result=None,
        status=var_23,
        message={},
    )
    assert var_24 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_25 = 3518
    assert var_25 == 3518
    var_26 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_25,
        executed_count=var_25,
        upcoming_runs=var_25,
    )
    assert var_26 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_27 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_27, collection_scheduler_.JsonScheduleRepository)
    var_28 = "Invalid failure status '"
    assert var_28 == "Invalid failure status '"
    var_29 = "U_0}Glyk8d5.A_%"
    assert var_29 == "U_0}Glyk8d5.A_%"
    collection_scheduler_.CollectionSchedule(
        name=var_23,
        scheduled_dates=var_23,
        day_of_month=False,
        start_date=var_28,
        is_active=2594,
        schedule_id=var_16,
        updated_at=var_29,
    )


@pytest.mark.xfail(strict=True)
def test_151():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_6 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_7 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_6,
        next_scheduled_at=var_6,
        collection_result=None,
        status=var_6,
        message={},
    )
    assert var_7 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_8 = float
    var_7.__eq__(other=var_8)
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.list_schedules()
    var_14 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_14, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_14.repository, collection_scheduler_.JsonScheduleRepository)
    var_14.run_due_collections(
        manager=var_14,
        target_csv_path={},
        persist_to_properties_csv=var_14,
        fetch_fn=var_14,
    )
    var_16 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_16, collection_scheduler_.JsonScheduleRepository)
    var_17 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_18 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_17,
        next_scheduled_at=var_17,
        collection_result=None,
        status=var_17,
        message={},
    )
    assert var_18 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_19 = float
    var_18.__eq__(other=var_19)
    var_21 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_21,
        next_scheduled_at=var_21,
        collection_result=None,
        status=var_21,
        message={},
    )
    assert var_22 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_23.run_due_collections(
        manager=var_23,
        target_csv_path={},
        persist_to_properties_csv=var_23,
        fetch_fn=var_23,
    )
    var_26 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_26, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_26.repository, collection_scheduler_.JsonScheduleRepository)
    var_27 = False
    assert var_27 is False
    var_26.list_schedules(active_only=var_27)
    collection_scheduler_.format_next_schedule_summary(scheduler=True)


@pytest.mark.xfail(strict=True)
def test_152():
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
    var_0.save_all(schedules=b"\xe8t\xb24\xde\xa2")


def test_153():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_3 = var_1.__eq__(other=var_2)
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_date(raw_date=var_3)


@pytest.mark.xfail(strict=True)
def test_154():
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
    var_1 = 3518
    assert var_1 == 3518
    var_2 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_1,
        executed_count=var_1,
        upcoming_runs=var_1,
    )
    assert var_2 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    collection_scheduler_.JsonScheduleRepository(file_path=var_2)


def test_155():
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
        manager=var_0,
        target_csv_path={},
        persist_to_properties_csv=var_0,
        fetch_fn=var_0,
    )
    var_2 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_2, collection_scheduler_.JsonScheduleRepository)
    var_3 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_3 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_3,
        next_scheduled_at=var_3,
        collection_result=None,
        status=var_3,
        message={},
    )
    assert var_4 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_5 = float
    var_4.__eq__(other=var_5)
    var_7 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_8 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_7,
        next_scheduled_at=var_7,
        collection_result=None,
        status=var_7,
        message={},
    )
    assert var_8 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_5,
        total_schedules=var_5,
        due_count=var_2,
        executed_count=var_3,
        runs=var_7,
    )
    assert isinstance(var_9, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_9.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_9.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9.upcoming_runs == []
    var_10 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_10, collection_scheduler_.JsonScheduleRepository)
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = False
    assert var_12 is False
    var_11.list_schedules(active_only=var_12)
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_16 = float
    var_15.__eq__(other=var_16)
    var_18 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_18 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_18,
        next_scheduled_at=var_18,
        collection_result=None,
        status=var_18,
        message={},
    )
    assert var_19 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_20 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_20, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_20.repository, collection_scheduler_.JsonScheduleRepository)
    var_20.list_schedules()
    with pytest.raises(ScheduleError):
        var_20.set_schedule(
            name=var_3,
            run_time=var_5,
            scheduled_dates=var_5,
            days_of_week=var_5,
            min_reliability=1390.64,
            is_active=var_0,
        )


@pytest.mark.xfail(strict=True)
def test_156():
    var_0 = collection_scheduler_.CollectionScheduler(repository="M4M-+-")
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert var_0.repository == "M4M-+-"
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
    var_0.get_next_scheduled_run()


@pytest.mark.xfail(strict=True)
def test_157():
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
    var_1 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_1 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_1,
        next_scheduled_at=var_1,
        collection_result=None,
        status=var_1,
        message={},
    )
    assert var_2 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_3 = float
    var_2.__eq__(other=var_3)
    var_5 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_5 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_6 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_5,
        next_scheduled_at=var_5,
        collection_result=None,
        status=var_5,
        message={},
    )
    assert var_6 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_7 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_3,
        total_schedules=var_3,
        due_count=var_0,
        executed_count=var_1,
        runs=var_5,
    )
    assert isinstance(var_7, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_7.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_7.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_7.upcoming_runs == []
    var_8 = 3518
    assert var_8 == 3518
    var_9 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_8,
        executed_count=var_8,
        upcoming_runs=var_8,
    )
    assert var_9 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.is_due(schedule=var_5, now={})


@pytest.mark.xfail(strict=True)
def test_158():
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
    var_1 = False
    assert var_1 is False
    var_0.list_schedules(active_only=var_1)
    var_3 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_3 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_4 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_3,
        next_scheduled_at=var_3,
        collection_result=None,
        status=var_3,
        message={},
    )
    assert var_4 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_5 = float
    var_4.__eq__(other=var_5)
    var_7 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_7, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_7.repository, collection_scheduler_.JsonScheduleRepository)
    var_8 = False
    assert var_8 is False
    var_7.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_8
    )
    var_10 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_10 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_11 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_10,
        next_scheduled_at=var_10,
        collection_result=None,
        status=var_10,
        message={},
    )
    assert var_11 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_12 = float
    var_11.__eq__(other=var_12)
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_16 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_16, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_16.repository, collection_scheduler_.JsonScheduleRepository)
    var_16.run_due_collections(
        manager=var_16,
        target_csv_path={},
        persist_to_properties_csv=var_16,
        fetch_fn=var_16,
    )
    var_19 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_19, collection_scheduler_.JsonScheduleRepository)
    var_20 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_20, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_20.repository, collection_scheduler_.JsonScheduleRepository)
    var_20.run_due_collections(
        manager=var_20,
        target_csv_path={},
        persist_to_properties_csv=var_20,
        fetch_fn=var_20,
    )
    var_20.get_next_scheduled_run()
    var_23 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_23 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_24 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_23,
        next_scheduled_at=var_23,
        collection_result=None,
        status=var_23,
        message={},
    )
    assert var_24 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_25 = 3518
    assert var_25 == 3518
    var_26 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_25,
        executed_count=var_25,
        upcoming_runs=var_25,
    )
    assert var_26 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    collection_scheduler_.compute_next_run_at(schedule=var_5)


@pytest.mark.xfail(strict=True)
def test_159():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
    var_5 = False
    assert var_5 is False
    var_4.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_5
    )
    var_7 = 3518
    assert var_7 == 3518
    var_8 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_7,
        executed_count=var_7,
        upcoming_runs=var_7,
    )
    assert var_8 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_4.run_due_collections(
        now=b"\xb6-\x12\xed\xef,\x8c\xd1\xb76\x85\x08\x04\xb6\n\xb9\xbc*\x97",
        manager="lTf@]2R",
        target_csv_path=b'"\x8d\xa8:\xedN}h\xdd\xd6',
        fetch_fn=var_5,
    )


def test_160():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
    var_2.run_due_collections(
        manager=var_2,
        target_csv_path={},
        persist_to_properties_csv=var_2,
        fetch_fn=var_2,
    )
    var_2.get_next_scheduled_run()
    var_5 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_5, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_5.repository, collection_scheduler_.JsonScheduleRepository)
    var_6 = False
    assert var_6 is False
    var_5.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_6
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.CollectionSchedule.from_dict(payload=var_2)


@pytest.mark.xfail(strict=True)
def test_161():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_9,
        next_scheduled_at=var_9,
        collection_result=None,
        status=var_9,
        message={},
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_11 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = False
    assert var_12 is False
    var_11.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_12
    )
    var_14 = 0
    assert var_14 == 0
    var_15 = -1141
    assert var_15 == -1141
    var_16 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at={
            "'. Use YYYY-MM-DD (or DD/MM/YYYY)..data_sources_):",
            "'. Use YYYY-MM-DD (or DD/MM/YYYY).'. Use YYYY-MM-DD (or DD/MM/YYYY).",
            True,
        },
        total_schedules=var_14,
        due_count=var_15,
        executed_count=var_15,
    )
    assert var_16 == SchedulerCycleResult(
        evaluated_at={
            "'. Use YYYY-MM-DD (or DD/MM/YYYY)..data_sources_):",
            True,
            "'. Use YYYY-MM-DD (or DD/MM/YYYY).'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        },
        total_schedules=0,
        due_count=-1141,
        executed_count=-1141,
        runs=[],
        upcoming_runs=[],
    )
    var_17 = lambda *args, **kwargs: "`qK"
    var_16.__eq__(other=var_17)
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_20 = False
    assert var_20 is False
    var_19.list_schedules(active_only=var_20)
    var_22 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_22, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_22.repository, collection_scheduler_.JsonScheduleRepository)
    var_23 = False
    assert var_23 is False
    var_22.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_23,
    )
    var_25 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_25, collection_scheduler_.JsonScheduleRepository)
    var_26 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_27 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_26,
        next_scheduled_at=var_26,
        collection_result=None,
        status=var_26,
        message={},
    )
    assert var_27 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_28 = float
    var_27.__eq__(other=var_28)
    var_30 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_30 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_31 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_30,
        next_scheduled_at=var_30,
        collection_result=None,
        status=var_30,
        message={},
    )
    assert var_31 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_32 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_28,
        total_schedules=var_28,
        due_count=var_25,
        executed_count=var_26,
        runs=var_30,
    )
    assert isinstance(var_32, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_32.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_32.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_32.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_32.upcoming_runs == []
    var_33 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_33, collection_scheduler_.JsonScheduleRepository)
    var_34 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_34, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_34.repository, collection_scheduler_.JsonScheduleRepository)
    var_34.run_due_collections(
        manager=var_34,
        target_csv_path={},
        persist_to_properties_csv=var_34,
        fetch_fn=var_34,
    )
    var_36 = 3518
    assert var_36 == 3518
    var_37 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_36,
        executed_count=var_36,
        upcoming_runs=var_36,
    )
    assert var_37 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_34.run_due_collections(
        now=var_28, deduplicate=complex(-328.633, 1264.7), fetch_fn=None
    )


@pytest.mark.xfail(strict=True)
def test_162():
    var_0 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_0 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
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
    var_1 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_0,
        next_scheduled_at=var_0,
        collection_result=None,
        status=var_0,
        message={},
    )
    assert var_1 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_2 = float
    var_1.__eq__(other=var_2)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_6.run_due_collections(
        manager=var_6,
        target_csv_path={},
        persist_to_properties_csv=var_6,
        fetch_fn=var_6,
    )
    var_9 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_9, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_9.repository, collection_scheduler_.JsonScheduleRepository)
    var_9.run_due_collections(
        manager=var_9,
        target_csv_path={},
        persist_to_properties_csv=var_9,
        fetch_fn=var_9,
    )
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_13, collection_scheduler_.JsonScheduleRepository)
    var_14 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_14 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_15 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_14,
        next_scheduled_at=var_14,
        collection_result=None,
        status=var_14,
        message={},
    )
    assert var_15 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_16 = float
    var_15.__eq__(other=var_16)
    var_18 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_18 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_18,
        next_scheduled_at=var_18,
        collection_result=None,
        status=var_18,
        message={},
    )
    assert var_19 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_20 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_16,
        total_schedules=var_16,
        due_count=var_13,
        executed_count=var_14,
        runs=var_18,
    )
    assert isinstance(var_20, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_20.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_20.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_20.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_20.upcoming_runs == []
    var_21 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_21 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_22 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_21,
        next_scheduled_at=var_21,
        collection_result=None,
        status=var_21,
        message={},
    )
    assert var_22 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_23 = float
    var_22.__eq__(other=var_23)
    var_25 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_25 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_26 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_25,
        next_scheduled_at=var_25,
        collection_result=None,
        status=var_25,
        message={},
    )
    assert var_26 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_27 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_27, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_27.repository, collection_scheduler_.JsonScheduleRepository)
    var_27.list_schedules()
    var_29 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_29, collection_scheduler_.JsonScheduleRepository)
    var_30 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_30, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_30.repository, collection_scheduler_.JsonScheduleRepository)
    var_31 = False
    assert var_31 is False
    var_30.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_31,
    )
    var_33 = 3518
    assert var_33 == 3518
    var_34 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_33,
        executed_count=var_33,
        upcoming_runs=var_33,
    )
    assert var_34 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_35 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_35 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_36 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_35,
        next_scheduled_at=var_35,
        collection_result=None,
        status=var_35,
        message={},
    )
    assert var_36 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_37 = float
    var_36.__eq__(other=var_37)
    var_39 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_39, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_39.repository, collection_scheduler_.JsonScheduleRepository)
    var_39.run_due_collections(
        manager=var_39,
        target_csv_path={},
        persist_to_properties_csv=var_39,
        fetch_fn=var_39,
    )
    var_39.get_next_scheduled_run()
    var_42 = lambda *args, **kwargs: -1089
    var_27.run_schedule_now(identifier=var_42, now=var_2)


def test_163():
    with pytest.raises(ScheduleError):
        collection_scheduler_.CollectionSchedule.from_dict(payload=(-3211, 174.44, 2))


@pytest.mark.xfail(strict=True)
def test_164():
    collection_scheduler_.format_schedules_table(schedules="\x0cE1", now=set())


def test_165():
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
    var_1 = False
    assert var_1 is False
    var_0.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_1,
    )
    var_3 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_3, collection_scheduler_.JsonScheduleRepository)
    var_4 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_4 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_5 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_4,
        next_scheduled_at=var_4,
        collection_result=None,
        status=var_4,
        message={},
    )
    assert var_5 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_6 = float
    var_5.__eq__(other=var_6)
    var_8 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_8 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_9 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_8,
        next_scheduled_at=var_8,
        collection_result=None,
        status=var_8,
        message={},
    )
    assert var_9 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_10 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_10, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_10.repository, collection_scheduler_.JsonScheduleRepository)
    var_10.run_due_collections(
        manager=var_10,
        target_csv_path={},
        persist_to_properties_csv=var_10,
        fetch_fn=var_10,
    )
    var_13 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_13, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_13.repository, collection_scheduler_.JsonScheduleRepository)
    var_13.run_due_collections(
        manager=var_13,
        target_csv_path={},
        persist_to_properties_csv=var_13,
        fetch_fn=var_13,
    )
    var_13.get_next_scheduled_run()
    var_16 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_16, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_16.repository, collection_scheduler_.JsonScheduleRepository)
    var_17 = False
    assert var_17 is False
    var_16.list_schedules(active_only=var_17)
    var_19 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_19, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_19.repository, collection_scheduler_.JsonScheduleRepository)
    var_19.run_due_collections(
        manager=var_19,
        target_csv_path={},
        persist_to_properties_csv=var_19,
        fetch_fn=var_19,
    )
    var_21 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_21, collection_scheduler_.JsonScheduleRepository)
    var_22 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_22 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_23 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_22,
        next_scheduled_at=var_22,
        collection_result=None,
        status=var_22,
        message={},
    )
    assert var_23 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_24 = float
    var_23.__eq__(other=var_24)
    var_26 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_26 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_27 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_26,
        next_scheduled_at=var_26,
        collection_result=None,
        status=var_26,
        message={},
    )
    assert var_27 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_28 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_24,
        total_schedules=var_24,
        due_count=var_21,
        executed_count=var_22,
        runs=var_26,
    )
    assert isinstance(var_28, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_28.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_28.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_28.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_28.upcoming_runs == []
    var_29 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_29 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_30 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_29,
        next_scheduled_at=var_29,
        collection_result=None,
        status=var_29,
        message={},
    )
    assert var_30 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    with pytest.raises(ScheduleError):
        var_13.update_schedule(identifier=var_9, name=var_13, day_of_month=-1834)


def test_166():
    var_0 = 3518
    assert var_0 == 3518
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
    var_1 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_0,
        executed_count=var_0,
        upcoming_runs=var_0,
    )
    assert var_1 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = False
    assert var_7 is False
    var_6.list_schedules(active_only=var_7)
    var_9 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_9, collection_scheduler_.JsonScheduleRepository)
    var_10 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_10, collection_scheduler_.JsonScheduleRepository)
    var_11 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_11 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_12 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_11,
        next_scheduled_at=var_11,
        collection_result=None,
        status=var_11,
        message={},
    )
    assert var_12 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_13 = float
    var_12.__eq__(other=var_13)
    var_15 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_15 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_16 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_15,
        next_scheduled_at=var_15,
        collection_result=None,
        status=var_15,
        message={},
    )
    assert var_16 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_17 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_13,
        total_schedules=var_13,
        due_count=var_10,
        executed_count=var_11,
        runs=var_15,
    )
    assert isinstance(var_17, collection_scheduler_.SchedulerCycleResult)
    assert isinstance(var_17.due_count, collection_scheduler_.JsonScheduleRepository)
    assert var_17.executed_count == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17.runs == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_17.upcoming_runs == []
    var_18 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_18 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_18,
        next_scheduled_at=var_18,
        collection_result=None,
        status=var_18,
        message={},
    )
    assert var_19 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_20 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_20, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_20.repository, collection_scheduler_.JsonScheduleRepository)
    var_20.run_due_collections(
        manager=var_20,
        target_csv_path={},
        persist_to_properties_csv=var_20,
        fetch_fn=var_20,
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=var_13)


@pytest.mark.xfail(strict=True)
def test_167():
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
    var_1 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_1 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_1,
        next_scheduled_at=var_1,
        collection_result=None,
        status=var_1,
        message={},
    )
    assert var_2 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_3 = float
    var_2.__eq__(other=var_3)
    var_5 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_5 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_6 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_5,
        next_scheduled_at=var_5,
        collection_result=None,
        status=var_5,
        message={},
    )
    assert var_6 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_7 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_7, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_7.repository, collection_scheduler_.JsonScheduleRepository)
    var_7.list_schedules()
    var_9 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_9,
        next_scheduled_at=var_9,
        collection_result=None,
        status=var_9,
        message={},
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_11 = float
    var_10.__eq__(other=var_11)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_15, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_15.repository, collection_scheduler_.JsonScheduleRepository)
    var_15.run_due_collections(
        manager=var_15,
        target_csv_path={},
        persist_to_properties_csv=var_15,
        fetch_fn=var_15,
    )
    var_18 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_18 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_19 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_18,
        next_scheduled_at=var_18,
        collection_result=None,
        status=var_18,
        message={},
    )
    assert var_19 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_20 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_20, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_20.repository, collection_scheduler_.JsonScheduleRepository)
    var_21 = False
    assert var_21 is False
    var_20.run_due_collections(
        manager=complex(674.06517, -2132.832), persist_to_properties_csv=var_21
    )
    var_23 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_23, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_23.repository, collection_scheduler_.JsonScheduleRepository)
    var_24 = False
    assert var_24 is False
    var_23.run_due_collections(
        target_csv_path=complex(-1384.6447173, -1240.2283),
        persist_to_properties_csv=var_24,
    )
    var_26 = False
    assert var_26 is False
    var_7.run_schedule_now(identifier=var_5, deduplicate=var_26)


def test_168():
    var_0 = 3518
    assert var_0 == 3518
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
    var_1 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=complex(-1679.284493, -2144.9),
        due_count=var_0,
        executed_count=var_0,
        upcoming_runs=var_0,
    )
    assert var_1 == SchedulerCycleResult(
        evaluated_at=[175],
        total_schedules=(-1679.284493 - 2144.9j),
        due_count=3518,
        executed_count=3518,
        runs=[],
        upcoming_runs=3518,
    )
    var_2 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_2 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_3 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_2,
        next_scheduled_at=var_2,
        collection_result=None,
        status=var_2,
        message={},
    )
    assert var_3 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_4 = float
    var_3.__eq__(other=var_4)
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
    var_7 = False
    assert var_7 is False
    var_6.list_schedules(active_only=var_7)
    var_9 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_9 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_10 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_9,
        next_scheduled_at=var_9,
        collection_result=None,
        status=var_9,
        message={},
    )
    assert var_10 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_11 = float
    var_10.__eq__(other=var_11)
    var_13 = "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    assert var_13 == "'. Use YYYY-MM-DD (or DD/MM/YYYY)."
    var_14 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at=var_13,
        next_scheduled_at=var_13,
        collection_result=None,
        status=var_13,
        message={},
    )
    assert var_14 == ScheduledRunRecord(
        schedule_id=(),
        schedule_name=[],
        executed_at=None,
        previous_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        next_scheduled_at="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        collection_result=None,
        status="'. Use YYYY-MM-DD (or DD/MM/YYYY).",
        message={},
    )
    var_15 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_15, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_15.repository, collection_scheduler_.JsonScheduleRepository)
    var_15.run_due_collections(
        manager=var_15,
        target_csv_path={},
        persist_to_properties_csv=var_15,
        fetch_fn=var_15,
    )
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=var_11)


def test_169():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_time(raw_time=False)
