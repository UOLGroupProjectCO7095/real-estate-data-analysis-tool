
import pytest

from src.analytics.investment_opportunities import (
    get_comparable_investment_groups,
    calculate_investment_metrics,
    identify_investment_opportunities,
    display_investment_opportunities,
)


class TestInvestmentOpportunitiesWhiteBox:

    def test_empty_records_return_no_groups(self):
        assert get_comparable_investment_groups([]) == {}

    def test_malformed_records_are_ignored(self):
        records = [
            None,
            "invalid record",
            123,
            {},
        ]

        assert get_comparable_investment_groups(records) == {}

    @pytest.mark.parametrize(
        "missing_field",
        ["location", "property_type", "category"],
    )
    def test_records_missing_required_grouping_fields_are_ignored(
        self, missing_field
    ):
        sale = {
            "location": "Central, Leicester",
            "property_type": "apartment",
            "category": "residential",
            "listing_type": "Sale",
            "price": "200000",
        }

        rental = {
            "location": "Central, Leicester",
            "property_type": "apartment",
            "category": "residential",
            "listing_type": "Rental",
            "price": "200",
        }

        sale.pop(missing_field)

        groups = get_comparable_investment_groups([sale, rental])

        assert groups == {}

    def test_listing_types_are_case_insensitive(self):
        records = [
            {
                "location": "Central, Leicester",
                "property_type": "apartment",
                "category": "residential",
                "listing_type": "sAlE",
                "price": "200000",
            },
            {
                "location": "Central, Leicester",
                "property_type": "apartment",
                "category": "residential",
                "listing_type": "RENTAL",
                "price": "200",
            },
        ]

        groups = get_comparable_investment_groups(records)

        assert len(groups) == 1

    def test_whitespace_is_removed_from_grouping_fields(self):
        records = [
            {
                "location": " Central, Leicester ",
                "property_type": " apartment ",
                "category": " residential ",
                "listing_type": " Sale ",
                "price": "200000",
            },
            {
                "location": "Central, Leicester",
                "property_type": "apartment",
                "category": "residential",
                "listing_type": "Rental",
                "price": "200",
            },
        ]

        groups = get_comparable_investment_groups(records)

        assert len(groups) == 1

    def test_invalid_sale_and_rental_prices_are_excluded(self):
        groups = {
            ("Central, Leicester", "apartment", "residential"): {
                "Sale": [
                    {"price": "invalid"},
                    {"price": ""},
                    {"price": "-100"},
                    {"price": "0"},
                ],
                "Rental": [
                    {"price": "invalid"},
                    {"price": ""},
                    {"price": "-50"},
                    {"price": "0"},
                ],
            }
        }

        assert calculate_investment_metrics(groups) == {}

    def test_non_finite_prices_are_excluded(self):
        groups = {
            ("Central, Leicester", "apartment", "residential"): {
                "Sale": [
                    {"price": "nan"},
                    {"price": "inf"},
                ],
                "Rental": [
                    {"price": "200"},
                ],
            }
        }

        assert calculate_investment_metrics(groups) == {}

    def test_empty_metrics_return_no_opportunities(self):
        assert identify_investment_opportunities(
            {},
            maximum_purchase_price=300000,
            minimum_yield=5,
        ) == []

    def test_no_qualifying_opportunities_returns_empty_list(self):
        metrics = {
            ("Central, Leicester", "apartment", "residential"): {
                "location": "Central, Leicester",
                "property_type": "apartment",
                "category": "residential",
                "average_sale_price": 400000,
                "average_weekly_rent": 200,
                "estimated_gross_rental_yield": 2.6,
                "sale_listing_count": 2,
                "rental_listing_count": 3,
            }
        }

        result = identify_investment_opportunities(
            metrics,
            maximum_purchase_price=300000,
            minimum_yield=5,
        )

        assert result == []

    @pytest.mark.parametrize(
        "maximum_price, minimum_yield",
        [
            (0, 5),
            (-100000, 5),
            (float("nan"), 5),
            (float("inf"), 5),
            (300000, -1),
            (300000, float("nan")),
            (300000, float("inf")),
        ],
    )
    def test_invalid_investment_criteria_raise_value_error(
        self, maximum_price, minimum_yield
    ):
        with pytest.raises(ValueError):
            identify_investment_opportunities(
                {},
                maximum_purchase_price=maximum_price,
                minimum_yield=minimum_yield,
            )

    def test_displays_insufficient_comparable_data_message(self, capsys):
        display_investment_opportunities(
            [],
            comparable_data_available=False,
        )

        output = capsys.readouterr().out

        assert "Insufficient comparable data" in output
        assert "Matching Sale and Rental listings are required" in output

    def test_displays_no_matching_opportunities_message(self, capsys):
        display_investment_opportunities(
            [],
            comparable_data_available=True,
        )

        output = capsys.readouterr().out

        assert "No investment opportunities match your selected criteria" in output

