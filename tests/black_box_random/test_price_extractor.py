# ==============================================================================
# File: test/black_box/test_price_extractor.py
# Purpose: Pynguin black-box random tests (--algorithm RANDOM) for src/price_extractor.py.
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
        x = 99
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import PriceExtractionError
import sys
import src.price_extractor

price_extractor_ = sys.modules["src.price_extractor"]
from src.price_extractor import PriceExtractionResult, PriceIssue


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(99)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(99)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"


def test_1():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)


def test_2():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = complex
    var_4 = price_extractor_.PriceIssue(
        index=var_3, property_id="id:", issue_type=var_3, raw_price=var_0, reason=var_1
    )
    assert isinstance(var_4, price_extractor_.PriceIssue)
    assert var_4.property_id == "id:"
    assert var_4.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_4.reason == "-1084.21"
    var_4.__eq__(other="_Y7g |/\x0c\tj:")


def test_3():
    var_0 = price_extractor_.PriceExtractionResult
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = "bn4L}P\x0bUtD@s@}Dd_"
    assert var_1 == "bn4L}P\x0bUtD@s@}Dd_"
    var_2 = price_extractor_.PriceIssue(
        index="H", property_id=var_0, issue_type=var_1, raw_price={}, reason=-1084.21
    )
    assert isinstance(var_2, price_extractor_.PriceIssue)
    assert var_2.index == "H"
    assert var_2.issue_type == "bn4L}P\x0bUtD@s@}Dd_"
    assert var_2.raw_price == {}
    assert var_2.reason == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_2.__eq__(other=var_1)


def test_4():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    var_2 = -1084.21
    assert var_2 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_3 = price_extractor_.format_extracted_price(price=var_2)
    assert var_3 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_3)
    var_5 = complex
    var_6 = price_extractor_.PriceIssue(
        index=var_5, property_id="id:", issue_type=var_5, raw_price=var_2, reason=var_3
    )
    assert isinstance(var_6, price_extractor_.PriceIssue)
    assert var_6.property_id == "id:"
    assert var_6.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_6.reason == "-1084.21"
    var_6.__eq__(other="_Y7g |/\x0c\tj:")
    var_8 = -934
    assert var_8 == -934
    var_9 = -1780
    assert var_9 == -1780
    var_10 = price_extractor_.PriceExtractionResult(
        total_records={},
        extracted_count=var_8,
        missing_count=var_8,
        invalid_count=var_5,
        persisted_count=var_9,
        target_csv_path=var_3,
        issues=var_2,
    )
    assert isinstance(var_10, price_extractor_.PriceExtractionResult)
    assert var_10.total_records == {}
    assert var_10.extracted_count == -934
    assert var_10.missing_count == -934
    assert var_10.persisted_count == -1780
    assert var_10.target_csv_path == "-1084.21"
    assert var_10.updated_records == []
    assert var_10.issues == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_10.__eq__(other=var_6)


def test_5():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = complex
    var_4 = price_extractor_.PriceIssue(
        index=var_3, property_id="id:", issue_type=var_3, raw_price=var_0, reason=var_1
    )
    assert isinstance(var_4, price_extractor_.PriceIssue)
    assert var_4.property_id == "id:"
    assert var_4.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_4.reason == "-1084.21"
    var_4.__eq__(other="_Y7g |/\x0c\tj:")
    var_6 = -1084.21
    assert var_6 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_7 = price_extractor_.format_extracted_price(price=var_6)
    assert var_7 == "-1084.21"
    var_8 = 1914
    assert var_8 == 1914
    var_9 = 3
    assert var_9 == 3
    var_10 = 370
    assert var_10 == 370
    var_11 = price_extractor_.PriceExtractionResult(
        total_records=None,
        extracted_count=var_8,
        missing_count=var_9,
        invalid_count=var_6,
        persisted_count=var_10,
        target_csv_path=complex(-600.21762, 4144.71),
        updated_records=var_8,
    )
    assert var_11 == PriceExtractionResult(
        total_records=None,
        extracted_count=1914,
        missing_count=3,
        invalid_count=-1084.21,
        persisted_count=370,
        target_csv_path=(-600.21762 + 4144.71j),
        updated_records=1914,
        issues=[],
    )


def test_6():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = bool
    var_4 = 0
    assert var_4 == 0
    var_5 = "Source ID or name to update."
    assert var_5 == "Source ID or name to update."
    var_6 = price_extractor_.PriceExtractionResult(
        total_records=var_3,
        extracted_count=var_0,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_4,
        target_csv_path=var_5,
    )
    assert isinstance(var_6, price_extractor_.PriceExtractionResult)
    assert var_6.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_6.missing_count == ()
    assert var_6.invalid_count == (1970.92209 - 51.535091j)
    assert var_6.persisted_count == 0
    assert var_6.target_csv_path == "Source ID or name to update."
    assert var_6.updated_records == []
    assert var_6.issues == []


def test_7():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    var_2 = -1084.21
    assert var_2 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_3 = price_extractor_.format_extracted_price(price=var_2)
    assert var_3 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_3)
    var_5 = -1084.21
    assert var_5 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_6 = price_extractor_.format_extracted_price(price=var_5)
    assert var_6 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_6)
    var_8 = bool
    var_9 = 0
    assert var_9 == 0
    var_10 = "Source ID or name to update."
    assert var_10 == "Source ID or name to update."
    var_11 = price_extractor_.PriceExtractionResult(
        total_records=var_8,
        extracted_count=var_5,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_9,
        target_csv_path=var_10,
    )
    assert isinstance(var_11, price_extractor_.PriceExtractionResult)
    assert var_11.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_11.missing_count == ()
    assert var_11.invalid_count == (1970.92209 - 51.535091j)
    assert var_11.persisted_count == 0
    assert var_11.target_csv_path == "Source ID or name to update."
    assert var_11.updated_records == []
    assert var_11.issues == []
    var_12 = -1084.21
    assert var_12 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_13 = price_extractor_.format_extracted_price(price=var_12)
    assert var_13 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_13)
    var_15 = complex
    var_16 = price_extractor_.PriceIssue(
        index=var_15,
        property_id="id:",
        issue_type=var_15,
        raw_price=var_12,
        reason=var_13,
    )
    assert isinstance(var_16, price_extractor_.PriceIssue)
    assert var_16.property_id == "id:"
    assert var_16.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_16.reason == "-1084.21"
    var_16.__eq__(other="_Y7g |/\x0c\tj:")
    var_18 = price_extractor_.PriceIssue(
        index=var_9,
        property_id=var_13,
        issue_type=var_10,
        raw_price=var_2,
        reason=var_15,
    )
    assert isinstance(var_18, price_extractor_.PriceIssue)
    assert var_18.index == 0
    assert var_18.property_id == "-1084.21"
    assert var_18.issue_type == "Source ID or name to update."
    assert var_18.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)


def test_8():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = bool
    var_4 = 0
    assert var_4 == 0
    var_5 = "Source ID or name to update."
    assert var_5 == "Source ID or name to update."
    var_6 = price_extractor_.PriceExtractionResult(
        total_records=var_3,
        extracted_count=var_0,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_4,
        target_csv_path=var_5,
    )
    assert isinstance(var_6, price_extractor_.PriceExtractionResult)
    assert var_6.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_6.missing_count == ()
    assert var_6.invalid_count == (1970.92209 - 51.535091j)
    assert var_6.persisted_count == 0
    assert var_6.target_csv_path == "Source ID or name to update."
    assert var_6.updated_records == []
    assert var_6.issues == []
    var_7 = -1084.21
    assert var_7 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_8 = price_extractor_.format_extracted_price(price=var_7)
    assert var_8 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_8)
    var_10 = -1084.21
    assert var_10 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_11 = price_extractor_.format_extracted_price(price=var_10)
    assert var_11 == "-1084.21"
    var_12 = 2732
    assert var_12 == 2732
    var_13 = "Endpoint URL (http/https) or feed path (for csv_feed)."
    assert var_13 == "Endpoint URL (http/https) or feed path (for csv_feed)."
    var_14 = price_extractor_.PriceIssue(
        index=var_12,
        property_id=var_1,
        issue_type=var_13,
        raw_price=var_6,
        reason=var_3,
    )
    assert isinstance(var_14, price_extractor_.PriceIssue)
    assert var_14.index == 2732
    assert var_14.property_id == "-1084.21"
    assert var_14.issue_type == "Endpoint URL (http/https) or feed path (for csv_feed)."
    assert isinstance(var_14.raw_price, price_extractor_.PriceExtractionResult)
    var_14.__eq__(other=0)


def test_9():
    var_0 = price_extractor_.format_extracted_price(price=4723.19)
    assert var_0 == "4723.19"
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )


def test_10():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = complex
    var_4 = price_extractor_.PriceIssue(
        index=var_3, property_id="id:", issue_type=var_3, raw_price=var_0, reason=var_1
    )
    assert isinstance(var_4, price_extractor_.PriceIssue)
    assert var_4.property_id == "id:"
    assert var_4.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_4.reason == "-1084.21"
    var_4.__eq__(other="_Y7g |/\x0c\tj:")
    var_6 = -1084.21
    assert var_6 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_7 = price_extractor_.format_extracted_price(price=var_6)
    assert var_7 == "-1084.21"
    var_8 = price_extractor_.format_extracted_price(price=4723.19)
    assert var_8 == "4723.19"
    var_9 = -1084.21
    assert var_9 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_10 = price_extractor_.format_extracted_price(price=var_9)
    assert var_10 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_10)
    var_12 = bool
    var_13 = 0
    assert var_13 == 0
    var_14 = "Source ID or name to update."
    assert var_14 == "Source ID or name to update."
    var_15 = price_extractor_.PriceExtractionResult(
        total_records=var_12,
        extracted_count=var_9,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_13,
        target_csv_path=var_14,
    )
    assert isinstance(var_15, price_extractor_.PriceExtractionResult)
    assert var_15.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_15.missing_count == ()
    assert var_15.invalid_count == (1970.92209 - 51.535091j)
    assert var_15.persisted_count == 0
    assert var_15.target_csv_path == "Source ID or name to update."
    assert var_15.updated_records == []
    assert var_15.issues == []
    var_16 = 'Z@8"Cu\x0c'
    assert var_16 == 'Z@8"Cu\x0c'
    var_17 = price_extractor_.PriceExtractionResult(
        total_records=var_13,
        extracted_count=var_3,
        missing_count=-711.02,
        invalid_count=var_3,
        persisted_count=complex(4290.96, -207.297922),
        target_csv_path=var_16,
    )
    assert isinstance(var_17, price_extractor_.PriceExtractionResult)
    assert var_17.total_records == 0
    assert var_17.missing_count == pytest.approx(-711.02, abs=0.01, rel=0.01)
    assert var_17.persisted_count == (4290.96 - 207.297922j)
    assert var_17.target_csv_path == 'Z@8"Cu\x0c'
    assert var_17.updated_records == []
    assert var_17.issues == []


def test_11():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = complex
    var_4 = price_extractor_.PriceIssue(
        index=var_3, property_id="id:", issue_type=var_3, raw_price=var_0, reason=var_1
    )
    assert isinstance(var_4, price_extractor_.PriceIssue)
    assert var_4.property_id == "id:"
    assert var_4.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_4.reason == "-1084.21"
    var_4.__eq__(other="_Y7g |/\x0c\tj:")
    var_6 = price_extractor_.PriceExtractionResult
    var_7 = "bn4L}P\x0bUtD@s@}Dd_"
    assert var_7 == "bn4L}P\x0bUtD@s@}Dd_"
    var_8 = price_extractor_.PriceIssue(
        index="H", property_id=var_6, issue_type=var_7, raw_price={}, reason=-1084.21
    )
    assert isinstance(var_8, price_extractor_.PriceIssue)
    assert var_8.index == "H"
    assert var_8.issue_type == "bn4L}P\x0bUtD@s@}Dd_"
    assert var_8.raw_price == {}
    assert var_8.reason == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_8.__eq__(other=var_7)
    var_10 = -1084.21
    assert var_10 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_11 = price_extractor_.format_extracted_price(price=var_10)
    assert var_11 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_11)
    var_13 = -1084.21
    assert var_13 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_14 = price_extractor_.format_extracted_price(price=var_13)
    assert var_14 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_14)
    var_16 = bool
    var_17 = 0
    assert var_17 == 0
    var_18 = "Source ID or name to update."
    assert var_18 == "Source ID or name to update."
    var_19 = price_extractor_.PriceExtractionResult(
        total_records=var_16,
        extracted_count=var_13,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_17,
        target_csv_path=var_18,
    )
    assert isinstance(var_19, price_extractor_.PriceExtractionResult)
    assert var_19.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_19.missing_count == ()
    assert var_19.invalid_count == (1970.92209 - 51.535091j)
    assert var_19.persisted_count == 0
    assert var_19.target_csv_path == "Source ID or name to update."
    assert var_19.updated_records == []
    assert var_19.issues == []
    var_20 = price_extractor_.format_extracted_price(price=4723.19)
    assert var_20 == "4723.19"
    var_21 = -1084.21
    assert var_21 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_22 = price_extractor_.format_extracted_price(price=var_21)
    assert var_22 == "-1084.21"
    var_23 = 2175.93
    assert var_23 == pytest.approx(2175.93, abs=0.01, rel=0.01)
    var_24 = price_extractor_.format_extracted_price(price=var_23)
    assert var_24 == "2175.93"


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = set
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    price_extractor_.format_extracted_price(price=var_0)


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = complex
    var_4 = price_extractor_.PriceIssue(
        index=var_3, property_id="id:", issue_type=var_3, raw_price=var_0, reason=var_1
    )
    assert isinstance(var_4, price_extractor_.PriceIssue)
    assert var_4.property_id == "id:"
    assert var_4.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_4.reason == "-1084.21"
    var_4.__eq__(other="_Y7g |/\x0c\tj:")
    price_extractor_.format_price_extraction_report(result=[])


def test_14():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = complex
    var_4 = price_extractor_.PriceIssue(
        index=var_3, property_id="id:", issue_type=var_3, raw_price=var_0, reason=var_1
    )
    assert isinstance(var_4, price_extractor_.PriceIssue)
    assert var_4.property_id == "id:"
    assert var_4.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_4.reason == "-1084.21"
    var_4.__eq__(other="_Y7g |/\x0c\tj:")
    var_6 = -1084.21
    assert var_6 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_7 = price_extractor_.format_extracted_price(price=var_6)
    assert var_7 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_3)


@pytest.mark.xfail(strict=True)
def test_15():
    var_0 = repr
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    price_extractor_.format_extracted_price(price=var_0)


def test_16():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = price_extractor_.PriceExtractionResult
    var_4 = "bn4L}P\x0bUtD@s@}Dd_"
    assert var_4 == "bn4L}P\x0bUtD@s@}Dd_"
    var_5 = price_extractor_.PriceIssue(
        index="H", property_id=var_3, issue_type=var_4, raw_price={}, reason=-1084.21
    )
    assert isinstance(var_5, price_extractor_.PriceIssue)
    assert var_5.index == "H"
    assert var_5.issue_type == "bn4L}P\x0bUtD@s@}Dd_"
    assert var_5.raw_price == {}
    assert var_5.reason == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_5.__eq__(other=var_4)
    with pytest.raises(PriceExtractionError):
        price_extractor_.extract_and_store_prices(records=True)


def test_17():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    var_2 = price_extractor_.PriceExtractionResult
    var_3 = "bn4L}P\x0bUtD@s@}Dd_"
    assert var_3 == "bn4L}P\x0bUtD@s@}Dd_"
    var_4 = price_extractor_.PriceIssue(
        index="H", property_id=var_2, issue_type=var_3, raw_price={}, reason=-1084.21
    )
    assert isinstance(var_4, price_extractor_.PriceIssue)
    assert var_4.index == "H"
    assert var_4.issue_type == "bn4L}P\x0bUtD@s@}Dd_"
    assert var_4.raw_price == {}
    assert var_4.reason == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_4.__eq__(other=var_3)
    var_6 = -1084.21
    assert var_6 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_7 = price_extractor_.format_extracted_price(price=var_6)
    assert var_7 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_7)
    var_9 = bool
    var_10 = 0
    assert var_10 == 0
    var_11 = "Source ID or name to update."
    assert var_11 == "Source ID or name to update."
    var_12 = price_extractor_.PriceExtractionResult(
        total_records=var_9,
        extracted_count=var_6,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_10,
        target_csv_path=var_11,
    )
    assert isinstance(var_12, price_extractor_.PriceExtractionResult)
    assert var_12.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_12.missing_count == ()
    assert var_12.invalid_count == (1970.92209 - 51.535091j)
    assert var_12.persisted_count == 0
    assert var_12.target_csv_path == "Source ID or name to update."
    assert var_12.updated_records == []
    assert var_12.issues == []
    var_13 = -1084.21
    assert var_13 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_14 = price_extractor_.format_extracted_price(price=var_13)
    assert var_14 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_14)
    var_16 = -1084.21
    assert var_16 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_17 = price_extractor_.format_extracted_price(price=var_16)
    assert var_17 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_17)
    var_19 = complex
    var_20 = price_extractor_.PriceIssue(
        index=var_19,
        property_id="id:",
        issue_type=var_19,
        raw_price=var_16,
        reason=var_17,
    )
    assert isinstance(var_20, price_extractor_.PriceIssue)
    assert var_20.property_id == "id:"
    assert var_20.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_20.reason == "-1084.21"
    var_20.__eq__(other="_Y7g |/\x0c\tj:")
    var_20.__eq__(other=194)


def test_18():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    var_2 = -1084.21
    assert var_2 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_3 = price_extractor_.format_extracted_price(price=var_2)
    assert var_3 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_3)
    var_5 = complex
    var_6 = price_extractor_.PriceIssue(
        index=var_5, property_id="id:", issue_type=var_5, raw_price=var_2, reason=var_3
    )
    assert isinstance(var_6, price_extractor_.PriceIssue)
    assert var_6.property_id == "id:"
    assert var_6.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_6.reason == "-1084.21"
    var_6.__eq__(other="_Y7g |/\x0c\tj:")
    var_8 = -1084.21
    assert var_8 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_9 = price_extractor_.format_extracted_price(price=var_8)
    assert var_9 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_9)
    var_11 = bool
    var_12 = 0
    assert var_12 == 0
    var_13 = "Source ID or name to update."
    assert var_13 == "Source ID or name to update."
    var_14 = price_extractor_.PriceExtractionResult(
        total_records=var_11,
        extracted_count=var_8,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_12,
        target_csv_path=var_13,
    )
    assert isinstance(var_14, price_extractor_.PriceExtractionResult)
    assert var_14.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_14.missing_count == ()
    assert var_14.invalid_count == (1970.92209 - 51.535091j)
    assert var_14.persisted_count == 0
    assert var_14.target_csv_path == "Source ID or name to update."
    assert var_14.updated_records == []
    assert var_14.issues == []
    var_15 = -1084.21
    assert var_15 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_16 = price_extractor_.format_extracted_price(price=var_15)
    assert var_16 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_16)
    with pytest.raises(PriceExtractionError):
        price_extractor_.extract_prices_from_records(records=var_14)


def test_19():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = -1084.21
    assert var_3 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_4 = price_extractor_.format_extracted_price(price=var_3)
    assert var_4 == "-1084.21"
    var_5 = -1084.21
    assert var_5 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_6 = price_extractor_.format_extracted_price(price=var_5)
    assert var_6 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_6)
    var_8 = bool
    var_9 = 0
    assert var_9 == 0
    var_10 = "Source ID or name to update."
    assert var_10 == "Source ID or name to update."
    var_11 = price_extractor_.PriceExtractionResult(
        total_records=var_8,
        extracted_count=var_5,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_9,
        target_csv_path=var_10,
    )
    assert isinstance(var_11, price_extractor_.PriceExtractionResult)
    assert var_11.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_11.missing_count == ()
    assert var_11.invalid_count == (1970.92209 - 51.535091j)
    assert var_11.persisted_count == 0
    assert var_11.target_csv_path == "Source ID or name to update."
    assert var_11.updated_records == []
    assert var_11.issues == []
    var_12 = -1084.21
    assert var_12 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_13 = price_extractor_.format_extracted_price(price=var_12)
    assert var_13 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_13)
    var_15 = complex
    var_16 = price_extractor_.PriceIssue(
        index=var_15,
        property_id="id:",
        issue_type=var_15,
        raw_price=var_12,
        reason=var_13,
    )
    assert isinstance(var_16, price_extractor_.PriceIssue)
    assert var_16.property_id == "id:"
    assert var_16.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_16.reason == "-1084.21"
    var_16.__eq__(other="_Y7g |/\x0c\tj:")
    price_extractor_.extract_property_price(raw_value=())


def test_20():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = tuple
    price_extractor_.extract_property_price(raw_value=var_3)


@pytest.mark.xfail(strict=True)
def test_21():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = complex
    var_4 = price_extractor_.PriceIssue(
        index=var_3, property_id="id:", issue_type=var_3, raw_price=var_0, reason=var_1
    )
    assert isinstance(var_4, price_extractor_.PriceIssue)
    assert var_4.property_id == "id:"
    assert var_4.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_4.reason == "-1084.21"
    var_4.__eq__(other="_Y7g |/\x0c\tj:")
    var_6 = -1084.21
    assert var_6 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_7 = price_extractor_.format_extracted_price(price=var_6)
    assert var_7 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_7)
    var_9 = bool
    var_10 = 0
    assert var_10 == 0
    var_11 = "Source ID or name to update."
    assert var_11 == "Source ID or name to update."
    var_12 = price_extractor_.PriceExtractionResult(
        total_records=var_9,
        extracted_count=var_6,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_10,
        target_csv_path=var_11,
    )
    assert isinstance(var_12, price_extractor_.PriceExtractionResult)
    assert var_12.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_12.missing_count == ()
    assert var_12.invalid_count == (1970.92209 - 51.535091j)
    assert var_12.persisted_count == 0
    assert var_12.target_csv_path == "Source ID or name to update."
    assert var_12.updated_records == []
    assert var_12.issues == []
    var_13 = price_extractor_.PriceExtractionResult
    var_14 = "bn4L}P\x0bUtD@s@}Dd_"
    assert var_14 == "bn4L}P\x0bUtD@s@}Dd_"
    var_15 = price_extractor_.PriceIssue(
        index="H", property_id=var_13, issue_type=var_14, raw_price={}, reason=-1084.21
    )
    assert isinstance(var_15, price_extractor_.PriceIssue)
    assert var_15.index == "H"
    assert var_15.issue_type == "bn4L}P\x0bUtD@s@}Dd_"
    assert var_15.raw_price == {}
    assert var_15.reason == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_15.__eq__(other=var_14)
    var_17 = -1084.21
    assert var_17 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_18 = price_extractor_.format_extracted_price(price=var_17)
    assert var_18 == "-1084.21"
    price_extractor_.EnumDict()


def test_22():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_1)
    var_3 = bool
    var_4 = 0
    assert var_4 == 0
    var_5 = "Source ID or name to update."
    assert var_5 == "Source ID or name to update."
    var_6 = price_extractor_.PriceExtractionResult(
        total_records=var_3,
        extracted_count=var_0,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_4,
        target_csv_path=var_5,
    )
    assert isinstance(var_6, price_extractor_.PriceExtractionResult)
    assert var_6.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_6.missing_count == ()
    assert var_6.invalid_count == (1970.92209 - 51.535091j)
    assert var_6.persisted_count == 0
    assert var_6.target_csv_path == "Source ID or name to update."
    assert var_6.updated_records == []
    assert var_6.issues == []
    var_7 = price_extractor_.PriceIssue(
        index=b"\xb5O,\xd3\x8e\xad\xa40\x16",
        property_id=var_1,
        issue_type=var_1,
        raw_price=var_0,
        reason=99999,
    )
    assert var_7 == PriceIssue(
        index=b"\xb5O,\xd3\x8e\xad\xa40\x16",
        property_id="-1084.21",
        issue_type="-1084.21",
        raw_price=-1084.21,
        reason=99999,
    )
    var_7.__eq__(other=())


def test_23():
    var_0 = -1084.21
    assert var_0 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = price_extractor_.format_extracted_price(price=var_0)
    assert var_1 == "-1084.21"
    var_2 = -1084.21
    assert var_2 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_3 = price_extractor_.format_extracted_price(price=var_2)
    assert var_3 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_3)
    var_5 = complex
    var_6 = price_extractor_.PriceIssue(
        index=var_5, property_id="id:", issue_type=var_5, raw_price=var_2, reason=var_3
    )
    assert isinstance(var_6, price_extractor_.PriceIssue)
    assert var_6.property_id == "id:"
    assert var_6.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_6.reason == "-1084.21"
    var_6.__eq__(other="_Y7g |/\x0c\tj:")
    var_8 = -1084.21
    assert var_8 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_9 = price_extractor_.format_extracted_price(price=var_8)
    assert var_9 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_9)
    var_11 = -1084.21
    assert var_11 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_12 = price_extractor_.format_extracted_price(price=var_11)
    assert var_12 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_12)
    var_14 = bool
    var_15 = 0
    assert var_15 == 0
    var_16 = "Source ID or name to update."
    assert var_16 == "Source ID or name to update."
    var_17 = price_extractor_.PriceExtractionResult(
        total_records=var_14,
        extracted_count=var_11,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_15,
        target_csv_path=var_16,
    )
    assert isinstance(var_17, price_extractor_.PriceExtractionResult)
    assert var_17.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_17.missing_count == ()
    assert var_17.invalid_count == (1970.92209 - 51.535091j)
    assert var_17.persisted_count == 0
    assert var_17.target_csv_path == "Source ID or name to update."
    assert var_17.updated_records == []
    assert var_17.issues == []
    var_18 = price_extractor_.PriceExtractionResult
    var_19 = "bn4L}P\x0bUtD@s@}Dd_"
    assert var_19 == "bn4L}P\x0bUtD@s@}Dd_"
    var_20 = price_extractor_.PriceIssue(
        index="H", property_id=var_18, issue_type=var_19, raw_price={}, reason=-1084.21
    )
    assert isinstance(var_20, price_extractor_.PriceIssue)
    assert var_20.index == "H"
    assert var_20.issue_type == "bn4L}P\x0bUtD@s@}Dd_"
    assert var_20.raw_price == {}
    assert var_20.reason == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_20.__eq__(other=var_19)
    var_22 = price_extractor_.format_extracted_price(price=4723.19)
    assert var_22 == "4723.19"
    with pytest.raises(PriceExtractionError):
        price_extractor_.extract_prices_from_records(records=var_0)


@pytest.mark.xfail(strict=True)
def test_24():
    var_0 = price_extractor_.PriceExtractionResult
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "na",
            "null",
            "--",
            "nan",
            "?",
            "unknown",
            "n/a",
            "tbd",
            "poa",
            "-",
            "none",
        }
    )
    assert price_extractor_.PRICE_FIELD_ALIASES == (
        "price",
        "asking_price",
        "rent",
        "weekly_rent",
        "monthly_rent",
        "amount",
        "cost",
        "price_text",
        "raw_price",
    )
    assert price_extractor_.TEXT_PRICE_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    var_1 = "bn4L}P\x0bUtD@s@}Dd_"
    assert var_1 == "bn4L}P\x0bUtD@s@}Dd_"
    var_2 = price_extractor_.PriceIssue(
        index="H", property_id=var_0, issue_type=var_1, raw_price={}, reason=-1084.21
    )
    assert isinstance(var_2, price_extractor_.PriceIssue)
    assert var_2.index == "H"
    assert var_2.issue_type == "bn4L}P\x0bUtD@s@}Dd_"
    assert var_2.raw_price == {}
    assert var_2.reason == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_2.__eq__(other=var_1)
    var_4 = price_extractor_.format_extracted_price(price=4723.19)
    assert var_4 == "4723.19"
    var_5 = -1084.21
    assert var_5 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_6 = price_extractor_.format_extracted_price(price=var_5)
    assert var_6 == "-1084.21"
    var_7 = -1084.21
    assert var_7 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_8 = price_extractor_.format_extracted_price(price=var_7)
    assert var_8 == "-1084.21"
    var_9 = price_extractor_.extract_property_price(raw_value=var_8)
    var_10 = bool
    var_11 = 0
    assert var_11 == 0
    var_12 = "Source ID or name to update."
    assert var_12 == "Source ID or name to update."
    var_13 = price_extractor_.PriceExtractionResult(
        total_records=var_10,
        extracted_count=var_7,
        missing_count=(),
        invalid_count=complex(1970.92209, -51.535091),
        persisted_count=var_11,
        target_csv_path=var_12,
    )
    assert isinstance(var_13, price_extractor_.PriceExtractionResult)
    assert var_13.extracted_count == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_13.missing_count == ()
    assert var_13.invalid_count == (1970.92209 - 51.535091j)
    assert var_13.persisted_count == 0
    assert var_13.target_csv_path == "Source ID or name to update."
    assert var_13.updated_records == []
    assert var_13.issues == []
    var_14 = -1084.21
    assert var_14 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_15 = price_extractor_.format_extracted_price(price=var_14)
    assert var_15 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_15)
    var_17 = complex
    var_18 = price_extractor_.PriceIssue(
        index=var_17,
        property_id="id:",
        issue_type=var_17,
        raw_price=var_14,
        reason=var_15,
    )
    assert isinstance(var_18, price_extractor_.PriceIssue)
    assert var_18.property_id == "id:"
    assert var_18.raw_price == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    assert var_18.reason == "-1084.21"
    var_18.__eq__(other="_Y7g |/\x0c\tj:")
    var_20 = -1084.21
    assert var_20 == pytest.approx(-1084.21, abs=0.01, rel=0.01)
    var_21 = price_extractor_.format_extracted_price(price=var_20)
    assert var_21 == "-1084.21"
    price_extractor_.extract_property_price(raw_value=var_21)
    price_extractor_.extract_and_store_prices(source_csv_path=var_9)
