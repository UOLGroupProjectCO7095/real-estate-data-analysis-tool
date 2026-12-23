
import pytest

from src.analytics.rental_yield import calculate_gross_rental_yield


class TestCalculateGrossRentalYieldWhiteBox:
    """White-box tests for calculation logic and validation branches."""

    def test_calculates_correct_yield(self):
        assert calculate_gross_rental_yield(200000, 100) == pytest.approx(2.6)

    def test_accepts_integer_and_float_inputs(self):
        assert calculate_gross_rental_yield(200000, 100.5) == pytest.approx(2.613)

    def test_zero_weekly_rent_returns_zero(self):
        assert calculate_gross_rental_yield(200000, 0) == 0

    def test_zero_purchase_price_returns_none(self):
        assert calculate_gross_rental_yield(0, 100) is None

    def test_negative_purchase_price_returns_none(self):
        assert calculate_gross_rental_yield(-200000, 100) is None

    def test_negative_weekly_rent_returns_none(self):
        assert calculate_gross_rental_yield(200000, -100) is None

    def test_invalid_purchase_price_returns_none(self):
        assert calculate_gross_rental_yield("invalid", 100) is None

    def test_invalid_weekly_rent_returns_none(self):
        assert calculate_gross_rental_yield(200000, "invalid") is None

    def test_missing_purchase_price_returns_none(self):
        assert calculate_gross_rental_yield(None, 100) is None

    def test_missing_weekly_rent_returns_none(self):
        assert calculate_gross_rental_yield(200000, None) is None
