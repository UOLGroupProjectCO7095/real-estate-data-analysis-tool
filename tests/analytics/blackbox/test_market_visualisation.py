
"""Black-box tests for property market visualisation (US-07)."""

from unittest.mock import patch

from src.analytics.market_visualisation import run_market_visualisation


def test_run_market_visualisation_with_valid_data(tmp_path):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n"
        "P1,London,400000,Sale\n"
        "P2,London,2000,Rental\n"
        "P3,Leicester,250000,Sale\n"
        "P4,Leicester,1200,Rental\n",
        encoding="utf-8",
    )

    with patch(
        "src.analytics.market_visualisation.display_location_comparison"
    ) as mock_table, patch(
        "src.analytics.market_visualisation.display_location_charts"
    ) as mock_charts:

        result = run_market_visualisation(csv_file)

    assert result["London"]["Sale"] == 400000
    assert result["London"]["Rental"] == 2000
    assert result["Leicester"]["Sale"] == 250000
    assert result["Leicester"]["Rental"] == 1200

    mock_table.assert_called_once_with(result, title="PROPERTY MARKET DATA SUMMARY (US-07)")
    mock_charts.assert_called_once_with(result)


def test_run_market_visualisation_separates_sale_and_rental_prices(tmp_path):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n"
        "P1,London,400000,Sale\n"
        "P2,London,2000,Rental\n"
        "P3,London,600000,Sale\n"
        "P4,London,3000,Rental\n",
        encoding="utf-8",
    )

    with patch(
        "src.analytics.market_visualisation.display_location_comparison"
    ), patch(
        "src.analytics.market_visualisation.display_location_charts"
    ):

        result = run_market_visualisation(csv_file)

    assert result["London"]["Sale"] == 500000
    assert result["London"]["Rental"] == 2500


def test_run_market_visualisation_compares_multiple_locations(tmp_path):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n"
        "P1,London,400000,Sale\n"
        "P2,Manchester,300000,Sale\n"
        "P3,Leicester,250000,Sale\n",
        encoding="utf-8",
    )

    with patch(
        "src.analytics.market_visualisation.display_location_comparison"
    ), patch(
        "src.analytics.market_visualisation.display_location_charts"
    ):

        result = run_market_visualisation(csv_file)

    assert len(result) == 3
    assert result["London"]["Sale"] == 400000
    assert result["Manchester"]["Sale"] == 300000
    assert result["Leicester"]["Sale"] == 250000


def test_run_market_visualisation_handles_missing_rental_data(tmp_path):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n"
        "P1,London,400000,Sale\n"
        "P2,Manchester,300000,Sale\n",
        encoding="utf-8",
    )

    with patch(
        "src.analytics.market_visualisation.display_location_comparison"
    ), patch(
        "src.analytics.market_visualisation.display_location_charts"
    ):

        result = run_market_visualisation(csv_file)

    assert result["London"]["Sale"] == 400000
    assert result["London"]["Rental"] is None
    assert result["Manchester"]["Rental"] is None


def test_run_market_visualisation_handles_empty_dataset(tmp_path, capsys):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n",
        encoding="utf-8",
    )

    result = run_market_visualisation(csv_file)

    output = capsys.readouterr().out

    assert result == {}
    assert "No property data available" in output


def test_run_market_visualisation_handles_invalid_prices(tmp_path, capsys):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n"
        "P1,London,invalid,Sale\n"
        "P2,London,-100,Rental\n",
        encoding="utf-8",
    )

    result = run_market_visualisation(csv_file)

    output = capsys.readouterr().out

    assert result == {}
    assert "No valid market price data available" in output


def test_run_market_visualisation_raises_for_missing_file(tmp_path):
    csv_file = tmp_path / "missing_properties.csv"

    try:
        run_market_visualisation(csv_file)
        assert False, "Expected FileNotFoundError"
    except FileNotFoundError:
        pass
