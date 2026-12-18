"""Integration tests for launching US-01 from the main application menu."""

import main as application


def test_main_menu_option_26_opens_analytics_menu():
    assert application.MENU_HANDLERS["26"] is application.handle_analytics_menu


def test_analytics_menu_runs_us01_and_returns_to_main_menu(monkeypatch, capsys):
    calls = []
    choices = iter(["1", "2"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(choices))
    monkeypatch.setattr(
        application,
        "run_average_price_analysis",
        lambda: calls.append("US-01"),
    )

    application.handle_analytics_menu()

    assert calls == ["US-01"]
    output = capsys.readouterr().out
    assert "PROPERTY ANALYTICS" in output
    assert "Calculate Average Property Prices (US-01)" in output


def test_analytics_menu_reports_missing_or_invalid_dataset(monkeypatch, capsys):
    choices = iter(["1", "2"])
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(choices))

    def raise_missing_file():
        raise FileNotFoundError("processed_properties.csv not found")

    monkeypatch.setattr(application, "run_average_price_analysis", raise_missing_file)
    application.handle_analytics_menu()

    assert "Unable to run average price analysis" in capsys.readouterr().out
