# ==============================================================================
# File: test/white_box/test_price_extractor.py
# Purpose: Pynguin white-box branch-coverage tests (--algorithm DYNAMOSA) for src/price_extractor.py.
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
from src.exceptions import PriceExtractionError
import sys
import src.price_extractor

price_extractor_ = sys.modules["src.price_extractor"]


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
    price_extractor_.identify_price_info(record=(387,))
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "--",
            "na",
            "tbd",
            "n/a",
            "?",
            "poa",
            "null",
            "none",
            "nan",
            "unknown",
            "-",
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


def test_1():
    with pytest.raises(PriceExtractionError):
        price_extractor_.extract_prices_from_records(records=complex(3195.0, 3923.7))


@pytest.mark.xfail(strict=True)
def test_2():
    "M"
    assert price_extractor_.MISSING_PRICE_TOKENS == frozenset(
        {
            "",
            "--",
            "na",
            "tbd",
            "n/a",
            "?",
            "poa",
            "null",
            "none",
            "nan",
            "unknown",
            "-",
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
    var_41 = 2535.81
    var_42 = price_extractor_.format_extracted_price(price=var_41)
    assert var_42 == "2535.81"
    var_8 = 0.0
    var_9 = price_extractor_.format_extracted_price(price=var_8)
    assert var_9 == "0"
    price_extractor_.format_price_extraction_report(
        result=complex(-1244.81947, -2058.8388277)
    )
