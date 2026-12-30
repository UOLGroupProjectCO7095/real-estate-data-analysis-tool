
"""White-box tests for property market visualisation (US-07)."""

from unittest.mock import patch

import pytest

from src.analytics.market_visualisation import run_market_visualisation


def test_market_visualisation_calls_dataset_loader(tmp_path):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n"
        "P1,London,400000,Sale\n",
        encoding="utf-8",
    )

    with patch(
        "src.analytics.market_visualisation.load_processed_properties"
    ) as mock_loader, patch(
        "src.analytics.market_visualisation.calculate_location_averages",
        return_value={"London": {"Sale": 400000, "Rental": None}},
    ), patch(
        "src.analytics.market_visualisation.display_location_comparison"
    ), patch(
        "src.analytics.market_visualisation.display_location_charts"
    ):

        mock_loader.return_value = [
            {
                "property_id": "P1",
                "location": "London",
                "price": "400000",
                "listing_type": "Sale",
            }
        ]

        run_market_visualisation(csv_file)

    mock_loader.assert_called_once_with(csv_file)


def test_market_visualisation_passes_loaded_data_to_calculation():
    properties = [
        {
            "location": "London",
            "price": "400000",
            "listing_type": "Sale",
        }
    ]

    with patch(
        "src.analytics.market_visualisation.load_processed_properties",
        return_value=properties,
    ), patch(
        "src.analytics.market_visualisation.calculate_location_averages",
        return_value={"London": {"Sale": 400000, "Rental": None}},
    ) as mock_calculation, patch(
        "src.analytics.market_visualisation.display_location_comparison"
    ), patch(
        "src.analytics.market_visualisation.display_location_charts"
    ):

        run_market_visualisation()

    mock_calculation.assert_called_once_with(properties)


def test_market_visualisation_passes_results_to_display_functions():
    results = {
        "London": {"Sale": 400000, "Rental": 2000},
    }

    with patch(
        "src.analytics.market_visualisation.load_processed_properties",
        return_value=[{"location": "London"}],
    ), patch(
        "src.analytics.market_visualisation.calculate_location_averages",
        return_value=results,
    ), patch(
        "src.analytics.market_visualisation.display_location_comparison"
    ) as mock_table, patch(
        "src.analytics.market_visualisation.display_location_charts"
    ) as mock_charts:

        run_market_visualisation()

    mock_table.assert_called_once_with(results, title="PROPERTY MARKET DATA SUMMARY (US-07)")
    mock_charts.assert_called_once_with(results)


def test_market_visualisation_returns_calculated_results():
    expected_results = {
        "London": {"Sale": 400000, "Rental": 2000},
    }

    with patch(
        "src.analytics.market_visualisation.load_processed_properties",
        return_value=[{"location": "London"}],
    ), patch(
        "src.analytics.market_visualisation.calculate_location_averages",
        return_value=expected_results,
    ), patch(
        "src.analytics.market_visualisation.display_location_comparison"
    ), patch(
        "src.analytics.market_visualisation.display_location_charts"
    ):

        result = run_market_visualisation()

    assert result is expected_results


def test_market_visualisation_skips_display_when_no_properties(
    tmp_path, capsys
):
    csv_file = tmp_path / "properties.csv"

    csv_file.write_text(
        "property_id,location,price,listing_type\n",
        encoding="utf-8",
    )

    with patch(
        "src.analytics.market_visualisation.load_processed_properties",
        return_value=[],
    ), patch(
        "src.analytics.market_visualisation.display_location_comparison"
    ) as mock_table, patch(
        "src.analytics.market_visualisation.display_location_charts"
    ) as mock_charts:

        result = run_market_visualisation(csv_file)

    output = capsys.readouterr().out

    assert result == {}
    assert "No property data available" in output
    mock_table.assert_not_called()
    mock_charts.assert_not_called()


def test_market_visualisation_skips_display_when_no_valid_prices(capsys):
    with patch(
        "src.analytics.market_visualisation.load_processed_properties",
        return_value=[{"location": "", "price": "invalid"}],
    ), patch(
        "src.analytics.market_visualisation.calculate_location_averages",
        return_value={},
    ), patch(
        "src.analytics.market_visualisation.display_location_comparison"
    ) as mock_table, patch(
        "src.analytics.market_visualisation.display_location_charts"
    ) as mock_charts:

        result = run_market_visualisation()

    output = capsys.readouterr().out

    assert result == {}
    assert "No valid market price data available" in output
    mock_table.assert_not_called()
    mock_charts.assert_not_called()


def test_market_visualisation_propagates_dataset_errors():
    with patch(
        "src.analytics.market_visualisation.load_processed_properties",
        side_effect=ValueError("Invalid dataset"),
    ):

        with pytest.raises(ValueError, match="Invalid dataset"):
            run_market_visualisation()
