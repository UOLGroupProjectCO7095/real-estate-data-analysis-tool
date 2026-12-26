from src.analytics.investment_opportunities import (
    get_comparable_investment_groups,
    calculate_investment_metrics,
    identify_investment_opportunities,
)


class TestInvestmentOpportunitiesBlackBox:

    def test_groups_matching_sale_and_rental_listings(self):
        records = [
            {
                "location": "Central, London",
                "property_type": "apartment",
                "category": "Residential",
                "listing_type": "Sale",
                "price": "200000",
            },
            {
                "location": "Central, London",
                "property_type": "apartment",
                "category": "Residential",
                "listing_type": "Rental",
                "price": "100",
            },
        ]

        groups = get_comparable_investment_groups(records)

        assert len(groups) == 1
        key = ("Central, London", "apartment", "residential")
        assert len(groups[key]["Sale"]) == 1
        assert len(groups[key]["Rental"]) == 1

    def test_does_not_group_different_locations(self):
        records = [
            {
                "location": "Central, London",
                "property_type": "apartment",
                "category": "Residential",
                "listing_type": "Sale",
                "price": "200000",
            },
            {
                "location": "Central, Manchester",
                "property_type": "apartment",
                "category": "Residential",
                "listing_type": "Rental",
                "price": "100",
            },
        ]

        assert get_comparable_investment_groups(records) == {}

    def test_does_not_group_different_property_types(self):
        records = [
            {
                "location": "Central, London",
                "property_type": "apartment",
                "category": "Residential",
                "listing_type": "Sale",
                "price": "200000",
            },
            {
                "location": "Central, London",
                "property_type": "house",
                "category": "Residential",
                "listing_type": "Rental",
                "price": "100",
            },
        ]

        assert get_comparable_investment_groups(records) == {}

    def test_does_not_mix_accommodation_categories(self):
        records = [
            {
                "location": "Central, London",
                "property_type": "studio",
                "category": "Residential",
                "listing_type": "Sale",
                "price": "200000",
            },
            {
                "location": "Central, London",
                "property_type": "studio",
                "category": "Student Accommodation",
                "listing_type": "Rental",
                "price": "150",
            },
        ]

        assert get_comparable_investment_groups(records) == {}

    def test_calculates_average_prices_and_estimated_yield(self):
        groups = {
            ("Central, London", "apartment", "residential"): {
                "Sale": [
                    {"price": "200000"},
                    {"price": "300000"},
                ],
                "Rental": [
                    {"price": "100"},
                    {"price": "150"},
                ],
            }
        }

        metrics = calculate_investment_metrics(groups)

        result = metrics[
            ("Central, London", "apartment", "residential")
        ]

        assert result["average_sale_price"] == 250000
        assert result["average_weekly_rent"] == 125
        assert result["estimated_gross_rental_yield"] == 2.6

    def test_identifies_qualifying_investment(self):
        metrics = {
            ("Central, London", "apartment", "residential"): {
                "location": "Central, London",
                "property_type": "apartment",
                "category": "residential",
                "average_sale_price": 200000,
                "average_weekly_rent": 150,
                "estimated_gross_rental_yield": 3.9,
                "sale_listing_count": 2,
                "rental_listing_count": 2,
            }
        }

        results = identify_investment_opportunities(
            metrics,
            maximum_purchase_price=250000,
            minimum_yield=3.5,
        )

        assert len(results) == 1
        assert results[0]["location"] == "Central, London"
        assert len(results[0]["reasons"]) == 2

    def test_excludes_opportunity_above_maximum_price(self):
        metrics = {
            ("Central, London", "apartment", "residential"): {
                "location": "Central, London",
                "property_type": "apartment",
                "category": "residential",
                "average_sale_price": 300000,
                "average_weekly_rent": 150,
                "estimated_gross_rental_yield": 3.9,
            }
        }

        results = identify_investment_opportunities(
            metrics,
            maximum_purchase_price=250000,
            minimum_yield=3.5,
        )

        assert results == []

    def test_excludes_opportunity_below_minimum_yield(self):
        metrics = {
            ("Central, London", "apartment", "residential"): {
                "location": "Central, London",
                "property_type": "apartment",
                "category": "residential",
                "average_sale_price": 200000,
                "average_weekly_rent": 100,
                "estimated_gross_rental_yield": 2.6,
            }
        }

        results = identify_investment_opportunities(
            metrics,
            maximum_purchase_price=250000,
            minimum_yield=3.5,
        )

        assert results == []

    def test_sorts_opportunities_by_highest_yield(self):
        metrics = {
            ("Location A", "apartment", "residential"): {
                "location": "Location A",
                "average_sale_price": 200000,
                "estimated_gross_rental_yield": 3.0,
            },
            ("Location B", "apartment", "residential"): {
                "location": "Location B",
                "average_sale_price": 200000,
                "estimated_gross_rental_yield": 5.0,
            },
        }

        results = identify_investment_opportunities(
            metrics,
            maximum_purchase_price=250000,
            minimum_yield=2.0,
        )

        assert results[0]["location"] == "Location B"
        assert results[1]["location"] == "Location A"

    def test_excludes_group_with_only_invalid_sale_prices(self):
        groups = {
            ("Central, London", "apartment", "residential"): {
                "Sale": [{"price": "invalid"}],
                "Rental": [{"price": "100"}],
            }
        }

        assert calculate_investment_metrics(groups) == {}

    def test_excludes_group_with_only_invalid_rental_prices(self):
        groups = {
            ("Central, London", "apartment", "residential"): {
                "Sale": [{"price": "200000"}],
                "Rental": [{"price": "invalid"}],
            }
        }

        assert calculate_investment_metrics(groups) == {}