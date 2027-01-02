
import random

import pytest

import src.analytics.analytical_report as analytical_report
import src.analytics.investment_opportunities as investment_opportunities
import src.analytics.market_visualisation as market_visualisation

from src.analytics.average_price import calculate_average_prices
from src.analytics.data_validation import validate_property_record
from src.analytics.location_comparison import calculate_location_averages
from src.analytics.price_per_sqm import calculate_price_per_sqm
from src.analytics.property_comparison import compare_property_prices
from src.analytics.rental_yield import (
    calculate_gross_rental_yield,
    get_rental_yield_records,
)


# ============================================================
# US-01: Average Property Prices
# ============================================================

def test_random_average_property_prices():
    rng = random.Random(101)

    properties = []

    for index in range(100):
        listing_type = rng.choice(["Sale", "Rental"])
        price = rng.uniform(500, 1_000_000)

        properties.append({
            "property_id": f"P{index}",
            "listing_type": listing_type,
            "price": str(round(price, 2)),
        })

    result = calculate_average_prices(properties)

    for listing_type in ("Sale", "Rental"):
        expected_prices = [
            float(record["price"])
            for record in properties
            if record["listing_type"] == listing_type
        ]

        expected_average = sum(expected_prices) / len(expected_prices)

        assert result[listing_type] == pytest.approx(expected_average)


def test_random_average_prices_with_invalid_records():
    rng = random.Random(102)

    properties = []

    for index in range(50):
        properties.append({
            "property_id": f"P{index}",
            "listing_type": "Sale",
            "price": rng.choice([
                "invalid",
                "",
                None,
                "-100",
                "0",
                "250000",
            ]),
        })

    result = calculate_average_prices(properties)

    assert result["Sale"] == 250000.0
    assert result["Rental"] is None


# ============================================================
# US-02: Price per Square Metre
# ============================================================

def test_random_price_per_sqm_calculations():
    rng = random.Random(201)

    properties = []
    expected = {"Sale": [], "Rental": []}

    for index in range(100):
        listing_type = rng.choice(["Sale", "Rental"])
        price = round(rng.uniform(50_000, 900_000), 2)
        area = round(rng.uniform(20, 300), 2)

        properties.append({
            "property_id": f"P{index}",
            "listing_type": listing_type,
            "price": str(price),
            "area_sqm": str(area),
        })

        expected[listing_type].append(price / area)

    result = calculate_price_per_sqm(properties)

    for listing_type in ("Sale", "Rental"):
        actual_values = [
            record["price_per_sqm"]
            for record in result[listing_type]
        ]

        assert actual_values == pytest.approx(expected[listing_type])


def test_random_price_per_sqm_ignores_invalid_measurements():
    rng = random.Random(202)

    properties = []

    for index in range(50):
        properties.append({
            "property_id": f"P{index}",
            "listing_type": "Sale",
            "price": str(rng.choice([200000, "invalid", 0])),
            "area_sqm": str(rng.choice([100, "invalid", 0])),
        })

    result = calculate_price_per_sqm(properties)

    for record in result["Sale"]:
        assert record["price_per_sqm"] > 0


# ============================================================
# US-03: Property Comparison
# ============================================================

def test_random_property_comparisons():
    rng = random.Random(301)

    properties = []

    for index in range(20):
        properties.append({
            "property_id": f"P{index}",
            "property_type": rng.choice(["Flat", "House", "Studio"]),
            "location": rng.choice(["Leicester", "London", "Birmingham"]),
            "listing_type": "Sale",
            "price": str(rng.randint(100_000, 500_000)),
        })

    selected_ids = [f"P{index}" for index in range(10)]

    result = compare_property_prices(properties, selected_ids)

    selected_prices = [
        float(record["price"])
        for record in properties
        if record["property_id"] in selected_ids
    ]

    assert result is not None
    assert len(result["properties"]) == 10
    assert result["highest"]["price"] == max(selected_prices)
    assert result["lowest"]["price"] == min(selected_prices)
    assert result["difference"] == pytest.approx(
        max(selected_prices) - min(selected_prices)
    )


def test_random_property_comparison_rejects_mixed_listing_types():
    rng = random.Random(302)

    properties = []

    for index in range(10):
        properties.append({
            "property_id": f"P{index}",
            "listing_type": rng.choice(["Sale", "Rental"]),
            "price": str(rng.randint(1000, 500000)),
        })

    properties[0]["listing_type"] = "Sale"
    properties[1]["listing_type"] = "Rental"

    result = compare_property_prices(
        properties,
        ["P0", "P1"],
    )

    assert result is None


# ============================================================
# US-04: Gross Rental Yield
# ============================================================

def test_random_gross_rental_yield_calculations():
    rng = random.Random(401)

    for _ in range(100):
        purchase_price = rng.uniform(50_000, 1_000_000)
        weekly_rent = rng.uniform(50, 2000)

        expected = (weekly_rent * 52 / purchase_price) * 100

        result = calculate_gross_rental_yield(
            purchase_price,
            weekly_rent,
        )

        assert result == pytest.approx(expected)


def test_random_rental_yield_record_matching():
    rng = random.Random(402)

    records = []

    for index in range(30):
        property_id = f"P{index}"

        records.extend([
            {
                "property_id": property_id,
                "listing_type": "Sale",
                "price": str(rng.randint(100_000, 500_000)),
            },
            {
                "property_id": property_id,
                "listing_type": "Rental",
                "price": str(rng.randint(100, 1500)),
            },
        ])

    result = get_rental_yield_records(records)

    assert len(result) == 30

    for record in result:
        expected = (
            record["weekly_rent"] * 52
            / record["purchase_price"]
        ) * 100

        assert record["gross_rental_yield"] == pytest.approx(expected)


# ============================================================
# US-05: Location Comparison
# ============================================================

def test_random_location_price_averages():
    rng = random.Random(501)

    locations = ["Leicester", "London", "Birmingham", "Manchester"]
    properties = []

    for index in range(100):
        properties.append({
            "property_id": f"P{index}",
            "location": rng.choice(locations),
            "listing_type": rng.choice(["Sale", "Rental"]),
            "price": str(rng.randint(500, 500000)),
        })

    result = calculate_location_averages(properties)

    for location in locations:
        for listing_type in ("Sale", "Rental"):
            matching_prices = [
                float(record["price"])
                for record in properties
                if record["location"] == location
                and record["listing_type"] == listing_type
            ]

            if matching_prices:
                expected = sum(matching_prices) / len(matching_prices)

                assert result[location][listing_type] == pytest.approx(
                    expected
                )
            else:
                assert result[location][listing_type] is None


def test_random_location_comparison_with_selected_locations():
    rng = random.Random(502)

    properties = []

    for index in range(40):
        properties.append({
            "property_id": f"P{index}",
            "location": rng.choice(["Leicester", "London", "Birmingham"]),
            "listing_type": "Sale",
            "price": str(rng.randint(100_000, 400_000)),
        })

    result = calculate_location_averages(
        properties,
        ["Leicester", "London"],
    )

    assert set(result).issubset({"Leicester", "London"})


# ============================================================
# US-06: Investment Opportunities
# ============================================================

def test_random_investment_metrics():
    rng = random.Random(601)

    records = []

    for index in range(30):
        location = f"Location{index}"

        records.extend([
            {
                "property_id": f"S{index}",
                "location": location,
                "property_type": "Flat",
                "category": "Residential",
                "listing_type": "Sale",
                "price": str(rng.randint(100_000, 400_000)),
            },
            {
                "property_id": f"R{index}",
                "location": location,
                "property_type": "Flat",
                "category": "Residential",
                "listing_type": "Rental",
                "price": str(rng.randint(100, 1500)),
            },
        ])

    groups = investment_opportunities.get_comparable_investment_groups(
        records
    )

    metrics = investment_opportunities.calculate_investment_metrics(
        groups
    )

    assert len(metrics) == 30

    for metric in metrics.values():
        expected_yield = (
            metric["average_weekly_rent"] * 52
            / metric["average_sale_price"]
        ) * 100

        assert metric["estimated_gross_rental_yield"] == pytest.approx(
            expected_yield
        )


def test_random_investment_opportunity_filtering():
    rng = random.Random(602)

    metrics = {}

    for index in range(50):
        sale_price = rng.randint(100_000, 500_000)
        rental_yield = rng.uniform(1, 12)

        metrics[f"P{index}"] = {
            "location": f"Location{index}",
            "property_type": "Flat",
            "category": "Residential",
            "average_sale_price": sale_price,
            "average_weekly_rent": 200,
            "estimated_gross_rental_yield": rental_yield,
            "sale_listing_count": 2,
            "rental_listing_count": 2,
        }

    maximum_price = 300_000
    minimum_yield = 5.0

    result = investment_opportunities.identify_investment_opportunities(
        metrics,
        maximum_price,
        minimum_yield,
    )

    for opportunity in result:
        assert opportunity["average_sale_price"] <= maximum_price
        assert opportunity["estimated_gross_rental_yield"] >= minimum_yield


# ============================================================
# US-07: Market Visualisation
# ============================================================

def test_random_market_visualisation(monkeypatch):
    rng = random.Random(701)

    locations = ["Leicester", "London", "Birmingham"]
    properties = []

    for index in range(30):
        properties.append({
            "property_id": f"P{index}",
            "location": rng.choice(locations),
            "listing_type": rng.choice(["Sale", "Rental"]),
            "price": str(rng.randint(500, 500000)),
        })

    expected_results = calculate_location_averages(properties)

    monkeypatch.setattr(
        market_visualisation,
        "load_processed_properties",
        lambda csv_path: properties,
    )

    monkeypatch.setattr(
        market_visualisation,
        "display_location_comparison",
        lambda results, title: None,
    )

    monkeypatch.setattr(
        market_visualisation,
        "display_location_charts",
        lambda results: None,
    )

    result = market_visualisation.run_market_visualisation()

    assert result == expected_results
    assert len(result) > 0


# ============================================================
# US-08: Analytical Report
# ============================================================

def test_random_analytical_report_generation():
    rng = random.Random(801)

    properties = []

    for index in range(30):
        properties.append({
            "property_id": f"P{index}",
            "property_type": rng.choice(["Flat", "House"]),
            "location": rng.choice(["Leicester", "London"]),
            "listing_type": rng.choice(["Sale", "Rental"]),
            "price": str(rng.randint(500, 500000)),
            "area_sqm": str(rng.randint(20, 300)),
        })

    result = analytical_report.generate_analytical_report(properties)

    assert "generated_at" in result
    assert "average_prices" in result
    assert "price_per_sqm" in result
    assert "price_per_sqm_summary" in result
    assert result["comparison"] is None


def test_random_analytical_report_with_property_comparison():
    rng = random.Random(802)

    properties = []

    for index in range(10):
        properties.append({
            "property_id": f"P{index}",
            "property_type": "Flat",
            "location": "Leicester",
            "listing_type": "Sale",
            "price": str(rng.randint(100_000, 500_000)),
            "area_sqm": str(rng.randint(30, 150)),
        })

    result = analytical_report.generate_analytical_report(
        properties,
        ["P0", "P1", "P2"],
    )

    assert result["comparison"] is not None
    assert len(result["comparison"]["properties"]) == 3


# ============================================================
# US-09: Analytics Data Validation
# ============================================================

def test_random_valid_property_records():
    rng = random.Random(901)

    for _ in range(100):
        record = {
            "property_id": f"P{rng.randint(1, 10000)}",
            "listing_type": rng.choice(["Sale", "Rental"]),
            "price": str(rng.uniform(500, 1_000_000)),
            "area_sqm": str(rng.uniform(10, 500)),
        }

        result = validate_property_record(record)

        assert result["is_valid"] is True
        assert result["price_valid"] is True
        assert result["listing_type_valid"] is True
        assert result["area_valid"] is True


@pytest.mark.parametrize(
    "invalid_price",
    [
        None,
        "",
        "invalid",
        "0",
        "-100",
        "NaN",
        "inf",
    ],
)
def test_random_validation_rejects_invalid_price_categories(invalid_price):
    record = {
        "property_id": "P1",
        "listing_type": "Sale",
        "price": invalid_price,
        "area_sqm": "80",
    }

    result = validate_property_record(record)

    assert result["is_valid"] is False
    assert result["price_valid"] is False


def test_random_validation_keeps_area_issues_separate():
    rng = random.Random(902)

    invalid_areas = ["", None, "invalid", "0", "-10", "NaN"]

    for area in invalid_areas:
        record = {
            "property_id": f"P{rng.randint(1, 10000)}",
            "listing_type": "Sale",
            "price": str(rng.randint(50_000, 500_000)),
            "area_sqm": area,
        }

        result = validate_property_record(record)

        assert result["is_valid"] is True
        assert result["price_valid"] is True
        assert result["area_valid"] is False
