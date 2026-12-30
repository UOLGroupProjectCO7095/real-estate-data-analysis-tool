
"""Integration tests for launching Analytics features from the main menu."""

import pytest
import main as application
from src.analytics import analytics_menu


ANALYTICS_TEST_CASES = [
    ("1", "US-01", "run_average_price_analysis"),
    ("2", "US-02", "run_price_per_sqm_analysis"),
    ("3", "US-03", "run_property_comparison"),
    ("4", "US-04", "run_rental_yield_analysis"),
    ("5", "US-05", "run_location_comparison"),
    ("6", "US-06", "run_investment_opportunities"),
    ("7", "US-07", "run_market_visualisation"),
    ("8", "US-08", "run_analytical_report"),
    ("9", "US-09", "run_data_validation"),
]


def test_main_menu_option_35_opens_analytics_menu():
    assert application.MENU_HANDLERS["35"] is application.handle_analytics_menu


@pytest.mark.parametrize(
    "option, user_story, function_name",
    ANALYTICS_TEST_CASES,
)
def test_analytics_menu_runs_each_user_story(
    monkeypatch, capsys, option, user_story, function_name
):
    calls = []
    choices = iter([option, "10"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )

    monkeypatch.setattr(
        analytics_menu,
        function_name,
        lambda: calls.append(user_story),
    )

    analytics_menu.handle_analytics_menu()

    assert calls == [user_story]

    output = capsys.readouterr().out
    assert "PROPERTY ANALYTICS" in output
    assert "Return to Main Menu" in output


@pytest.mark.parametrize(
    "option, user_story, function_name",
    ANALYTICS_TEST_CASES,
)
def test_analytics_menu_handles_missing_dataset_for_each_user_story(
    monkeypatch, capsys, option, user_story, function_name
):
    choices = iter([option, "10"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )

    def raise_missing_file():
        raise FileNotFoundError("Dataset not found")

    monkeypatch.setattr(
        analytics_menu,
        function_name,
        raise_missing_file,
    )

    analytics_menu.handle_analytics_menu()

    output = capsys.readouterr().out

    assert "[!] Unable to run" in output
    assert "Dataset not found" in output


def test_analytics_menu_displays_all_user_stories(capsys, monkeypatch):
    choices = iter(["10"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )

    analytics_menu.handle_analytics_menu()

    output = capsys.readouterr().out

    for option, user_story, _ in ANALYTICS_TEST_CASES:
        assert option + "." in output
        assert user_story in output

    assert "Return to Main Menu" in output
