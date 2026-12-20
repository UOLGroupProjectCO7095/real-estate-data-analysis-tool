"""White-box tests for average property price calculation."""

import math

import pytest

from src.analytics.average_price import (
    _parse_valid_price,
    calculate_average_prices,
)


def test_valid_price_is_parsed():
    assert _parse_valid_price("£450,000") == 450000.0


@pytest.mark.parametrize("value", [None, "", "not-a-price", "abc", True])
def test_invalid_price_returns_none(value):
    assert _parse_valid_price(value) is None


@pytest.mark.parametrize("value", [0, -1, "0", "-25"])
def test_zero_or_negative_price_returns_none(value):
    assert _parse_valid_price(value) is None


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
def test_non_finite_price_returns_none(value):
    assert _parse_valid_price(value) is None


def test_sale_and_rental_follow_separate_calculation_branches():
    properties = [
        {"listing_type": "Sale", "price": "100000"},
        {"listing_type": "Rental", "price": "100"},
    ]

    assert calculate_average_prices(properties) == {
        "Sale": 100000.0,
        "Rental": 100.0,
    }


def test_invalid_listing_type_is_ignored():
    properties = [
        {"listing_type": "Other", "price": "500"},
        {"listing_type": "Sale", "price": "100000"},
    ]

    assert calculate_average_prices(properties) == {
        "Sale": 100000.0,
        "Rental": None,
    }


def test_empty_input_returns_none_for_both_types():
    assert calculate_average_prices([]) == {"Sale": None, "Rental": None}


def test_non_dictionary_record_is_skipped():
    properties = [
        None,
        "not a property record",
        {"listing_type": "Sale", "price": "120000"},
    ]

    assert calculate_average_prices(properties) == {
        "Sale": 120000.0,
        "Rental": None,
    }


def test_missing_listing_type_is_skipped():
    properties = [
        {"price": "500000"},
        {"listing_type": "Sale", "price": "250000"},
    ]

    assert calculate_average_prices(properties) == {
        "Sale": 250000.0,
        "Rental": None,
    }


def test_listing_type_is_case_and_whitespace_insensitive():
    properties = [
        {"listing_type": " sale ", "price": "100000"},
        {"listing_type": "RENTAL", "price": "100"},
    ]

    assert calculate_average_prices(properties) == {
        "Sale": 100000.0,
        "Rental": 100.0,
    }
