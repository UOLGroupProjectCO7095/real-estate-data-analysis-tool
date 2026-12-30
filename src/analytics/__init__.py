
"""Analytics functionality for the real-estate data analysis tool."""

from .average_price import (
    calculate_average_prices,
    display_average_prices,
    load_processed_properties,
)

from .price_per_sqm import (
    calculate_price_per_sqm,
    display_price_per_sqm,
)

from .property_comparison import (
    compare_property_prices,
    display_property_comparison,
)

from .rental_yield import (
    calculate_gross_rental_yield,
    get_rental_yield_records,
    run_rental_yield_analysis,
)

from .location_comparison import (
    get_available_locations,
    calculate_location_averages,
    display_location_comparison,
    display_location_charts,
    run_location_comparison,
)

from .investment_opportunities import (
    get_comparable_investment_groups,
    calculate_investment_metrics,
    identify_investment_opportunities,
    display_investment_opportunities,
    load_investment_data,
    run_investment_opportunities,
)

from .market_visualisation import run_market_visualisation

from .analytical_report import run_analytical_report

__all__ = [
    "calculate_average_prices",
    "display_average_prices",
    "load_processed_properties",
    "calculate_price_per_sqm",
    "display_price_per_sqm",
    "compare_property_prices",
    "display_property_comparison",
    "calculate_gross_rental_yield",
    "get_rental_yield_records",
    "run_rental_yield_analysis",
    "get_available_locations",
    "calculate_location_averages",
    "display_location_comparison",
    "display_location_charts",
    "run_location_comparison",
    "get_comparable_investment_groups",
    "calculate_investment_metrics",
    "identify_investment_opportunities",
    "display_investment_opportunities",
    "load_investment_data",
    "run_investment_opportunities",
    "run_market_visualisation",
    "run_analytical_report",
]
