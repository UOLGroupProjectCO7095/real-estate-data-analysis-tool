"""Black-box tests based on US-01 acceptance criteria."""

import csv

import pytest

from src.analytics.average_price import (
    calculate_average_prices,
    display_average_prices,
    load_processed_properties,
)


def test_average_sale_and_rental_prices_are_calculated_separately():
    properties = [
        {"listing_type": "Sale", "price": "100000"},
        {"listing_type": "Sale", "price": "300000"},
        {"listing_type": "Rental", "price": "100"},
        {"listing_type": "Rental", "price": "200"},
    ]

    result = calculate_average_prices(properties)

    assert result["Sale"] == 200000.0
    assert result["Rental"] == 150.0


def test_missing_and_invalid_prices_are_excluded():
    properties = [
        {"listing_type": "Sale", "price": "100000"},
        {"listing_type": "Sale", "price": ""},
        {"listing_type": "Sale", "price": "unknown"},
        {"listing_type": "Sale", "price": "-500"},
        {"listing_type": "Sale", "price": "0"},
    ]

    assert calculate_average_prices(properties)["Sale"] == 100000.0


def test_no_valid_prices_produces_no_average():
    properties = [
        {"listing_type": "Sale", "price": "invalid"},
        {"listing_type": "Rental", "price": None},
    ]

    assert calculate_average_prices(properties) == {"Sale": None, "Rental": None}


def test_display_shows_currency_and_weekly_rent_label(capsys):
    display_average_prices({"Sale": 200000.0, "Rental": 150.0})

    output = capsys.readouterr().out
    assert "Sale: £200,000.00" in output
    assert "Rental: £150.00 per week (average rent)" in output


def test_loader_reads_existing_processed_csv_format(tmp_path):
    csv_file = tmp_path / "processed_properties.csv"
    with csv_file.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["property_id", "price", "listing_type"])
        writer.writeheader()
        writer.writerow({"property_id": "PROP1", "price": "250000", "listing_type": "Sale"})

    records = load_processed_properties(csv_file)

    assert records == [{"property_id": "PROP1", "price": "250000", "listing_type": "Sale"}]


def test_loader_rejects_csv_missing_required_fields(tmp_path):
    csv_file = tmp_path / "wrong.csv"
    csv_file.write_text("property_id,price\nPROP1,250000\n", encoding="utf-8")

    with pytest.raises(ValueError, match="listing_type"):
        load_processed_properties(csv_file)


def test_display_shows_no_valid_price_message_for_empty_categories(capsys):
    display_average_prices({"Sale": None, "Rental": None})

    output = capsys.readouterr().out
    assert "Sale: No valid prices available" in output
    assert "Rental: No valid prices available" in output


def test_run_analysis_loads_calculates_displays_and_returns_results(tmp_path, capsys):
    from src.analytics.average_price import run_average_price_analysis

    csv_file = tmp_path / "processed_properties.csv"
    csv_file.write_text(
        "property_id,price,listing_type\n"
        "P1,100000,Sale\n"
        "P2,300000,Sale\n"
        "P3,100,Rental\n",
        encoding="utf-8",
    )

    result = run_average_price_analysis(csv_file)

    assert result == {"Sale": 200000.0, "Rental": 100.0}
    output = capsys.readouterr().out
    assert "Sale: £200,000.00" in output
    assert "Rental: £100.00 per week (average rent)" in output


def test_loader_raises_file_not_found_for_missing_dataset(tmp_path):
    missing_file = tmp_path / "does_not_exist.csv"

    with pytest.raises(FileNotFoundError):
        load_processed_properties(missing_file)
