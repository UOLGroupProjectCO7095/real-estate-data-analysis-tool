# ==============================================================================
# File: test/white_box/test_collection_scheduler.py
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
        x = 1797621890767920600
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
from src.collection_scheduler import SchedulerCycleResult


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1797621890767920600)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797621890767920600)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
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
    var_0.get_upcoming_runs()


def test_1():
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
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
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
    var_12.run_due_collections(deduplicate=155)


def test_2():
    collection_scheduler_.parse_schedule_dates(raw_dates=[])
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


def test_3():
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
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


def test_4():
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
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
    var_4.list_schedules()


def test_5():
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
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
    var_5 = var_4.load_all()
    var_4.save_all(schedules=var_5)


@pytest.mark.xfail(strict=True)
def test_6():
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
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
    var_2.get_schedule(identifier={-209.12})


def test_7():
    var_2 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_2, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_2.repository, collection_scheduler_.JsonScheduleRepository)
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
    var_14 = collection_scheduler_.parse_weekdays(raw_days=set())
    var_15 = collection_scheduler_.format_schedules_table(schedules=var_14, now=var_14)
    assert var_15 == "No collection schedules configured."


@pytest.mark.xfail(strict=True)
def test_8():
    var_6 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_6, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_6.repository, collection_scheduler_.JsonScheduleRepository)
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
    var_7 = ""
    assert var_7 == ""
    var_6.remove_schedule(identifier=var_7)


@pytest.mark.xfail(strict=True)
def test_9():
    var_11 = collection_scheduler_.CollectionScheduler(repository="\nOzAd6 \ru']")
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert var_11.repository == "\nOzAd6 \ru']"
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
    var_12 = "@k"
    assert var_12 == "@k"
    collection_scheduler_.format_next_schedule_summary(scheduler=var_11, now=var_12)


@pytest.mark.xfail(strict=True)
def test_10():
    var_2 = "h\x0c\tW5-+bO"
    assert var_2 == "h\x0c\tW5-+bO"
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
    var_7 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_7, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_7.repository, collection_scheduler_.JsonScheduleRepository)
    var_7.run_due_collections(now=["PM+6)LH'hEzk6uXw", "Y/U", "0h"], manager=var_7)


def test_11():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_dates(raw_dates="ROW_")


def test_12():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_time(raw_time=b"\xb92\xb8|\xf5yo")


def test_13():
    var_0 = collection_scheduler_.CollectionScheduler(
        repository=b"P}\xd4\x8d\xbc\xa5\xd8\xb9\x07\xbcU"
    )
    assert isinstance(var_0, collection_scheduler_.CollectionScheduler)
    assert var_0.repository == b"P}\xd4\x8d\xbc\xa5\xd8\xb9\x07\xbcU"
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


def test_14():
    var_0 = list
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
    var_3 = collection_scheduler_.CollectionScheduler(repository=var_0)
    assert isinstance(var_3, collection_scheduler_.CollectionScheduler)
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_date(raw_date=var_3)


def test_15():
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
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
    var_5 = var_4.load_all()
    var_4.save_all(schedules=var_5)


@pytest.mark.xfail(strict=True)
def test_16():
    var_12 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_12, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_12.repository, collection_scheduler_.JsonScheduleRepository)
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
    var_15 = "Invalid CSV file '"
    assert var_15 == "Invalid CSV file '"
    var_12.run_schedule_now(
        identifier=var_15,
        target_csv_path={"postcode": 50, "CF": 2719, "Invalid source_type ": 768},
        persist_to_properties_csv=2426,
        fetch_fn=var_15,
    )


@pytest.mark.xfail(strict=True)
def test_17():
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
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
    var_4.list_schedules(active_only=True)
    collection_scheduler_.EnumDict()


def test_18():
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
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
    var_15 = ""
    assert var_15 == ""
    collection_scheduler_.parse_weekdays(raw_days=var_15)


def test_19():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_time(raw_time="description")


@pytest.mark.xfail(strict=True)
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
    var_28 = bool
    var_29 = collection_scheduler_.parse_weekdays(raw_days=set())
    collection_scheduler_.CollectionSchedule(
        name=var_28,
        run_time=var_28,
        days_of_week=var_29,
        source_type=[],
        last_run_at=var_28,
    )


@pytest.mark.xfail(strict=True)
def test_21():
    var_17 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_17, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_17.repository, collection_scheduler_.JsonScheduleRepository)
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
    var_19 = False
    assert var_19 is False
    collection_scheduler_.CollectionSchedule(
        name="p_{4w^usUn",
        min_reliability=var_17,
        source_type=b"\xe0\x9aZ",
        is_active=var_19,
        last_run_at=['C[zzHh\x0c"M5Zs:L', 2334.11],
        next_run_at=var_19,
        updated_at=var_17,
    )


def test_22():
    var_0 = collection_scheduler_.CollectionScheduler(repository="")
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
    var_18 = 60
    assert var_18 == 60
    var_21 = '$"4}0,m]{0vT+X)Q'
    assert var_21 == '$"4}0,m]{0vT+X)Q'
    var_22 = 4461.88
    assert var_22 == pytest.approx(4461.88, abs=0.01, rel=0.01)
    with pytest.raises(ScheduleError):
        var_0.set_schedule(
            name=var_18,
            run_time=complex(-2612.0, 2288.841),
            start_date=var_21,
            min_reliability=var_22,
        )


@pytest.mark.xfail(strict=True)
def test_23():
    var_33 = collection_scheduler_.parse_schedule_dates(raw_dates=None)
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
    var_34 = "IVALID"
    assert var_34 == "IVALID"
    collection_scheduler_.CollectionSchedule(
        name="\na",
        days_of_week=[var_33, var_34],
        start_date=var_34,
        source_type=("C^VcfolE0o", var_33, -1816.22),
        is_active=False,
        last_run_at=var_33,
        next_run_at=var_34,
        updated_at="\nkBh0",
    )


def test_24():
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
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
    var_11 = collection_scheduler_.CollectionScheduler(repository="")
    assert isinstance(var_11, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_11.repository, collection_scheduler_.JsonScheduleRepository)
    var_12 = "@k"
    assert var_12 == "@k"
    with pytest.raises(ScheduleError):
        var_11.set_schedule(
            name=var_12, min_reliability=None, source_type=var_4, reference_now=var_12
        )


def test_25():
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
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
    var_15 = "\n"
    assert var_15 == "\n"
    collection_scheduler_.parse_weekdays(raw_days=var_15)


def test_26():
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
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
    var_7 = var_4.load_all()
    var_4.save_all(schedules=var_7)
    var_10 = lambda *args, **kwargs: True
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=var_10)


def test_27():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_dates(
            raw_dates=complex(1075.694739, 1644.923811)
        )


@pytest.mark.xfail(strict=True)
def test_28():
    collection_scheduler_.JsonScheduleRepository(
        file_path=complex(164.18331, -431.6265956)
    )


def test_29():
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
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
    var_15 = "Invalid CSV file '"
    assert var_15 == "Invalid CSV file '"
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_weekdays(raw_days=var_15)


def test_30():
    var_4 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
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
        collection_scheduler_.CollectionSchedule.from_dict(payload=var_4)


@pytest.mark.xfail(strict=True)
def test_31():
    var_33 = collection_scheduler_.parse_schedule_dates(raw_dates=[])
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
    var_34 = "uYW(,\t"
    assert var_34 == "uYW(,\t"
    collection_scheduler_.CollectionSchedule(
        name="\na",
        days_of_week=[var_33, var_34],
        start_date=var_34,
        source_type=("C^VcfolE0o", var_33, -1816.22),
        is_active=False,
        last_run_at=var_33,
        next_run_at=var_34,
        updated_at="\nkBh0",
    )


@pytest.mark.xfail(strict=True)
def test_32():
    var_33 = collection_scheduler_.parse_schedule_dates(raw_dates=[])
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
    var_34 = ""
    assert var_34 == ""
    collection_scheduler_.CollectionSchedule(
        name="\na",
        days_of_week=[var_33, var_34],
        start_date=var_34,
        source_type=("C^VcfolE0o", var_33, -1816.22),
        is_active=False,
        last_run_at=var_33,
        next_run_at=var_34,
        updated_at="\nkBh0",
    )


@pytest.mark.xfail(strict=True)
def test_33():
    collection_scheduler_.parse_schedule_dates(raw_dates="\x0b")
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
    var_21 = collection_scheduler_.JsonScheduleRepository()
    assert isinstance(var_21, collection_scheduler_.JsonScheduleRepository)
    var_21.save_all(schedules=b"M\xf1\xcc")


def test_34():
    var_4 = collection_scheduler_.JsonScheduleRepository(file_path=None)
    assert isinstance(var_4, collection_scheduler_.JsonScheduleRepository)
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
    var_5 = "E"
    assert var_5 == "E"
    var_6 = 306
    assert var_6 == 306
    var_7 = collection_scheduler_.SchedulerCycleResult(
        evaluated_at=var_5,
        total_schedules=[],
        due_count=complex(1280.1233, -418.683047),
        executed_count=var_6,
    )
    assert var_7 == SchedulerCycleResult(
        evaluated_at="E",
        total_schedules=[],
        due_count=(1280.1233 - 418.683047j),
        executed_count=306,
        runs=[],
        upcoming_runs=[],
    )
    var_8 = collection_scheduler_.format_scheduler_cycle_report(result=var_7)
    assert (
        var_8
        == "======================================================================\n                 SCHEDULED COLLECTION EXECUTION REPORT                \n======================================================================\nEvaluated At       : E\nTotal Schedules    : []\nDue Schedules      : (1280.1233-418.683047j)\nExecuted Runs      : 306\n----------------------------------------------------------------------\nNo scheduled collections were due at this time.\n======================================================================"
    )


@pytest.mark.xfail(strict=True)
def test_35():
    var_0 = "+.diOnN$\x0c`+[*"
    assert var_0 == "+.diOnN$\x0c`+[*"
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
    var_1 = lambda *args, **kwargs: "\na"
    var_2 = collection_scheduler_.ScheduledRunRecord(
        schedule_id=var_0,
        schedule_name=("H5Dw|vr_HZeiK-F",),
        executed_at=var_0,
        previous_scheduled_at=var_0,
        next_scheduled_at="PQL0a@\x0bp",
        collection_result=b"'P",
        status=var_1,
        message=complex(1644.4716, 1977.362574),
    )
    assert isinstance(var_2, collection_scheduler_.ScheduledRunRecord)
    assert var_2.schedule_id == "+.diOnN$\x0c`+[*"
    assert var_2.schedule_name == ("H5Dw|vr_HZeiK-F",)
    assert var_2.executed_at == "+.diOnN$\x0c`+[*"
    assert var_2.previous_scheduled_at == "+.diOnN$\x0c`+[*"
    assert var_2.next_scheduled_at == "PQL0a@\x0bp"
    assert var_2.collection_result == b"'P"
    assert var_2.message == (1644.4716 + 1977.362574j)
    collection_scheduler_.format_schedules_table(schedules=[0.0])


def test_36():
    with pytest.raises(ScheduleError):
        collection_scheduler_.parse_schedule_time(raw_time="")


def test_37():
    var_4 = collection_scheduler_.CollectionScheduler()
    assert isinstance(var_4, collection_scheduler_.CollectionScheduler)
    assert isinstance(var_4.repository, collection_scheduler_.JsonScheduleRepository)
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
    var_8 = "b!An8/@'l?wQx|"
    assert var_8 == "b!An8/@'l?wQx|"
    var_9 = "UWiIa\"Ol+!'5"
    assert var_9 == "UWiIa\"Ol+!'5"
    var_10 = 149.7
    assert var_10 == pytest.approx(149.7, abs=0.01, rel=0.01)
    with pytest.raises(ScheduleError):
        var_4.set_schedule(
            name=var_8,
            frequency=False,
            run_time=var_9,
            day_of_month=['"e""n G2<?N`UFD<', "ZT*|{UJJz~bJoPe", 10.0],
            min_reliability=var_10,
        )


@pytest.mark.xfail(strict=True)
def test_38():
    var_8 = collection_scheduler_.parse_schedule_dates(raw_dates="\x0b")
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
    var_13 = collection_scheduler_.SchedulerCycleResult
    var_14 = "\nkBh0 \nkB \nkBh0Wot"
    assert var_14 == "\nkBh0 \nkB \nkBh0Wot"
    collection_scheduler_.CollectionSchedule(
        name="",
        frequency=[var_13],
        scheduled_dates=var_8,
        day_of_month=187,
        last_run_at=[True, var_13],
    )
