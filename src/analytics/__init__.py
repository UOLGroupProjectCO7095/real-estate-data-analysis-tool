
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
]
