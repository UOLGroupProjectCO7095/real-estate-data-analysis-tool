"""Analytics functionality for the real-estate data analysis tool."""

from .average_price import (
    calculate_average_prices,
    display_average_prices,
    load_processed_properties,
)

__all__ = [
    "calculate_average_prices",
    "display_average_prices",
    "load_processed_properties",
]
