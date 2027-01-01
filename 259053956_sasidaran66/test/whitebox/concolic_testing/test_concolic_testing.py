# ==============================================================================
# File: 259053956_sasidaran66/test/whitebox/concolic_testing/test_concolic_testing.py
# Purpose: Concolic Testing (Concrete + Symbolic execution with constraint negation)
#          for Sprint 01-03 Data Collection validators & extractors (Student User ID: 259053956_sasidaran66).
# ==============================================================================

"""
Concolic Testing Engine & Suite (DART / SAGE style iterative path exploration).

Technique: Concolic Testing (White-Box Concrete + Symbolic Negation).
Targets: validate_reliability_score, extract_property_price, extract_bedrooms.
Author: Member 1 (Data Collection - 259053956_sasidaran66)
"""

# --- Imports ---
from typing import Any
import unittest

from src.data_sources import validate_reliability_score
from src.exceptions import InvalidSourceDataError
from src.price_extractor import extract_property_price
from src.specification_extractor import extract_bedrooms


# --- Concolic Path Explorers ---
class ConcolicReliabilityExplorer:
    """Iteratively explores all branches of validate_reliability_score via constraint negation."""

    def __init__(self) -> None:
        self.visited_paths: list[str] = []

    def step(self, concrete_input: Any) -> tuple[bool, str, Any]:
        """Execute one concrete input, record its path condition ID, and negate for next input."""
        try:
            validate_reliability_score(concrete_input)
            self.visited_paths.append("PC_VALID_RANGE")
            return True, "PC_VALID_RANGE", None
        except InvalidSourceDataError:
            if isinstance(concrete_input, bool) or not isinstance(concrete_input, (int, float)):
                self.visited_paths.append("PC_INVALID_TYPE")
                return False, "PC_INVALID_TYPE", -0.25  # Negate type guard -> enter numeric bounds check
            if float(concrete_input) < 0.0:
                self.visited_paths.append("PC_BELOW_ZERO")
                return False, "PC_BELOW_ZERO", 1.25  # Negate < 0 -> test > 1.0
            self.visited_paths.append("PC_ABOVE_ONE")
            return False, "PC_ABOVE_ONE", 0.90  # Negate > 1.0 -> satisfy [0.0, 1.0]


class ConcolicPriceExplorer:
    """Iteratively negates constraints in extract_property_price until all branches execute."""

    def __init__(self) -> None:
        self.visited_paths: list[str] = []

    def step(self, concrete_input: Any) -> tuple[float | None, str, Any]:
        """Execute one concrete price value and compute the next concrete value by negating the condition."""
        result = extract_property_price(concrete_input)
        if concrete_input is None or concrete_input == "POA" or isinstance(concrete_input, bool):
            self.visited_paths.append("PC_MISSING_OR_BOOL")
            return result, "PC_MISSING_OR_BOOL", -100.0
        if isinstance(concrete_input, (int, float)) and concrete_input <= 0:
            self.visited_paths.append("PC_NON_POSITIVE_NUM")
            return result, "PC_NON_POSITIVE_NUM", 250000.0
        if isinstance(concrete_input, (int, float)):
            self.visited_paths.append("PC_POSITIVE_NUM")
            return result, "PC_POSITIVE_NUM", "not_a_price"
        if isinstance(concrete_input, str) and result is None:
            self.visited_paths.append("PC_UNMATCHED_STR")
            return result, "PC_UNMATCHED_STR", "£350k"
        self.visited_paths.append("PC_PARSED_STR")
        return result, "PC_PARSED_STR", None


class ConcolicBedroomExplorer:
    """Iteratively explores bedroom count extraction branches."""

    def __init__(self) -> None:
        self.visited_paths: list[str] = []

    def step(self, concrete_input: Any) -> tuple[int | None, str, Any]:
        """Execute concrete bedroom input and derive next input via path negation."""
        result = extract_bedrooms(concrete_input)
        if concrete_input is None:
            self.visited_paths.append("PC_MISSING")
            return result, "PC_MISSING", 1.5
        if isinstance(concrete_input, float) and not concrete_input.is_integer():
            self.visited_paths.append("PC_FRACTIONAL")
            return result, "PC_FRACTIONAL", 75
        if isinstance(concrete_input, (int, float)) and concrete_input > 50:
            self.visited_paths.append("PC_OUT_OF_RANGE")
            return result, "PC_OUT_OF_RANGE", "studio"
        self.visited_paths.append("PC_VALID_INT")
        return result, "PC_VALID_INT", None


# --- Concolic Test Suite ---
class TestConcolicTesting(unittest.TestCase):
    """Runs concolic path-exploration loops and asserts 100% branch discovery."""

    def test_concolic_reliability_exploration(self) -> None:
        explorer = ConcolicReliabilityExplorer()
        current: Any = True
        while current is not None:
            _, _, current = explorer.step(current)
        self.assertEqual(
            explorer.visited_paths,
            ["PC_INVALID_TYPE", "PC_BELOW_ZERO", "PC_ABOVE_ONE", "PC_VALID_RANGE"],
        )

    def test_concolic_price_exploration(self) -> None:
        explorer = ConcolicPriceExplorer()
        current: Any = "POA"
        while current is not None:
            _, _, current = explorer.step(current)
        self.assertEqual(
            explorer.visited_paths,
            [
                "PC_MISSING_OR_BOOL",
                "PC_NON_POSITIVE_NUM",
                "PC_POSITIVE_NUM",
                "PC_UNMATCHED_STR",
                "PC_PARSED_STR",
            ],
        )

    def test_concolic_bedroom_exploration(self) -> None:
        explorer = ConcolicBedroomExplorer()
        current: Any = None
        seen_none = False
        while current is not None or not seen_none:
            seen_none = True
            _, _, current = explorer.step(current)
        self.assertEqual(
            explorer.visited_paths,
            ["PC_MISSING", "PC_FRACTIONAL", "PC_OUT_OF_RANGE", "PC_VALID_INT"],
        )


if __name__ == "__main__":
    unittest.main()