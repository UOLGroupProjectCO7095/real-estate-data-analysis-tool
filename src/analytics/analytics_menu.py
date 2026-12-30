
"""Central menu for all property analytics user stories."""

from src.analytics.average_price import run_average_price_analysis
from src.analytics.price_per_sqm import run_price_per_sqm_analysis
from src.analytics.property_comparison import run_property_comparison
from src.analytics.rental_yield import run_rental_yield_analysis
from src.analytics.location_comparison import run_location_comparison
from src.analytics.investment_opportunities import run_investment_opportunities
from src.analytics.market_visualisation import run_market_visualisation
from src.analytics.analytical_report import run_analytical_report
from src.analytics.average_price import load_processed_properties

def run_data_validation():
    """Run analytics data validation and display the summary."""
    load_processed_properties()


ANALYTICS_FEATURES = {
    "1": ("Average Property Prices (US-01)", "run_average_price_analysis"),
    "2": ("Price per Square Metre (US-02)", "run_price_per_sqm_analysis"),
    "3": ("Property Price Comparison (US-03)", "run_property_comparison"),
    "4": ("Gross Rental Yield (US-04)", "run_rental_yield_analysis"),
    "5": ("Property Price Comparison Across Locations (US-05)", "run_location_comparison"),
    "6": ("Investment Opportunity Identification (US-06)", "run_investment_opportunities"),
    "7": ("Property Market Data Visualisation (US-07)", "run_market_visualisation"),
    "8": ("Analytical Report Generation (US-08)", "run_analytical_report"),
    "9": ("Analytics Data Validation (US-09)", "run_data_validation"),
}


def handle_analytics_menu():
    """Display and run available analytics features."""

    while True:
        print("\n" + "=" * 70)
        print("                 PROPERTY ANALYTICS")
        print("=" * 70)

        for option, (name, _) in ANALYTICS_FEATURES.items():
            print(f"  {option}. {name}")

        exit_option = str(len(ANALYTICS_FEATURES) + 1)
        print(f"  {exit_option}. Return to Main Menu")
        print("=" * 70)

        choice = input("  Enter your choice: ").strip()

        if choice == exit_option:
            return

        feature = ANALYTICS_FEATURES.get(choice)

        if feature:
            name, function_name = feature
            function = globals()[function_name]

            try:
                function()
            except (FileNotFoundError, OSError, ValueError) as error:
                print(f"[!] Unable to run {name}: {error}")

        else:
            print("[!] Invalid selection.")
