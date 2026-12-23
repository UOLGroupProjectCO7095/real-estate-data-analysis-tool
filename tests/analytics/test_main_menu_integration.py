
"""Integration tests for launching Analytics features from the main menu."""

import main as application
from src.analytics import analytics_menu


def test_main_menu_option_35_opens_analytics_menu():
    assert application.MENU_HANDLERS["35"] is application.handle_analytics_menu


def test_analytics_menu_runs_us01_and_returns_to_main_menu(monkeypatch, capsys):
    calls = []
    choices = iter(["1", "5"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )

    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        lambda: calls.append("US-01"),
    )

    analytics_menu.handle_analytics_menu()

    assert calls == ["US-01"]

    output = capsys.readouterr().out
    assert "PROPERTY ANALYTICS" in output
    assert "Average Property Prices (US-01)" in output
    assert "Price per Square Metre (US-02)" in output
    assert "Return to Main Menu" in output


def test_analytics_menu_runs_us02(monkeypatch, capsys):
    calls = []
    choices = iter(["2", "5"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )

    monkeypatch.setattr(
        analytics_menu,
        "run_price_per_sqm_analysis",
        lambda: calls.append("US-02"),
    )

    analytics_menu.handle_analytics_menu()

    assert calls == ["US-02"]

    output = capsys.readouterr().out
    assert "Price per Square Metre (US-02)" in output


def test_analytics_menu_reports_missing_or_invalid_dataset(monkeypatch, capsys):
    choices = iter(["1", "5"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _prompt="": next(choices),
    )

    def raise_missing_file():
        raise FileNotFoundError("processed_properties.csv not found")

    monkeypatch.setattr(
        analytics_menu,
        "run_average_price_analysis",
        raise_missing_file,
    )

    analytics_menu.handle_analytics_menu()

    output = capsys.readouterr().out

    assert "Unable to run Average Property Prices (US-01)" in output
    assert "processed_properties.csv not found" in output
