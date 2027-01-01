# ==============================================================================
# File: 259053956_sasidaran66/test/whitebox/symbolic_execution/test_symbolic_execution.py
# Purpose: Symbolic Execution Trees, Path Conditions, and white-box test suite
#          across Sprint 01-03 Data Collection decision logic (Student User ID: 259053956_sasidaran66).
# ==============================================================================

"""
Symbolic Execution Analysis & Test Suite (Member 1 - Data Collection).

Technique: Symbolic Execution (White-Box Formal Analysis).
Target Functions:
  1. validate_reliability_score(alpha)
  2. extract_property_price(beta)
  3. extract_bedrooms(gamma)
  4. classify_collection_error(delta)

--------------------------------------------------------------------------------
SYMBOLIC EXECUTION TREES & PATH CONDITIONS (PC):
--------------------------------------------------------------------------------

1. validate_reliability_score(alpha):
 |-- [PC1] type(alpha) == bool or type(alpha) not in {int, float}
 |         -> Raise InvalidSourceDataError
 |-- [PC2] type(alpha) in {int, float} and not (0.0 <= float(alpha) <= 1.0)
 |         -> Raise InvalidSourceDataError
 |-- [PC3] type(alpha) in {int, float} and (0.0 <= float(alpha) <= 1.0)
           -> Return round(float(alpha), 4)

2. extract_property_price(beta):
 |-- [PC1] beta is None or (isinstance(beta, str) and lower(strip(beta)) in MISSING_PRICE_TOKENS) or type(beta) == bool
 |         -> Return None
 |-- [PC2] isinstance(beta, (int, float)) and (not isfinite(beta) or beta <= 0)
 |         -> Return None
 |-- [PC3] isinstance(beta, (int, float)) and isfinite(beta) and beta > 0
 |         -> Return round(float(beta), 2)
 |-- [PC4] isinstance(beta, str) and no valid standalone or single embedded currency match
 |         -> Return None
 |-- [PC5] isinstance(beta, str) and suffix in {'k', 'm', None} and base * mult > 0
           -> Return round(base * mult, 2)

3. extract_bedrooms(gamma):
 |-- [PC1] _is_missing_value(gamma) == True -> Return None
 |-- [PC2] int(number) == number and 0 <= int(number) <= 50 -> Return int(number)
 |-- [PC3] number != int(number) or number < 0 or number > 50 -> Return None
"""

# --- Imports ---
import unittest

from src.collection_error_handler import classify_collection_error
from src.data_sources import validate_reliability_score
from src.exceptions import InvalidCsvFileError, InvalidSourceDataError
from src.price_extractor import extract_property_price
from src.specification_extractor import extract_bedrooms


# --- Symbolic Execution Path Test Suite ---
class TestSymbolicExecutionPaths(unittest.TestCase):
    """Concrete inputs satisfying every solved symbolic path condition above."""

    def test_symbolic_paths_validate_reliability_score(self) -> None:
        # PC1: boolean or non-numeric type
        with self.assertRaises(InvalidSourceDataError):
            validate_reliability_score(True)  # type: ignore[arg-type]
        with self.assertRaises(InvalidSourceDataError):
            validate_reliability_score("0.8")  # type: ignore[arg-type]

        # PC2: numeric outside [0.0, 1.0]
        with self.assertRaises(InvalidSourceDataError):
            validate_reliability_score(-0.05)
        with self.assertRaises(InvalidSourceDataError):
            validate_reliability_score(1.05)

        # PC3: valid numeric in [0.0, 1.0]
        self.assertEqual(validate_reliability_score(0.87567), 0.8757)

    def test_symbolic_paths_extract_property_price(self) -> None:
        # PC1: missing token / bool
        self.assertIsNone(extract_property_price("POA"))
        self.assertIsNone(extract_property_price(True))

        # PC2: non-finite / non-positive numeric
        self.assertIsNone(extract_property_price(0))
        self.assertIsNone(extract_property_price(float("nan")))

        # PC3: valid numeric
        self.assertEqual(extract_property_price(249999.994), 249999.99)

        # PC4: unmatched / multi-price string
        self.assertIsNone(extract_property_price("£100k to £200k"))

        # PC5: standalone/embedded currency with multiplier
        self.assertEqual(extract_property_price("1.5m"), 1500000.0)
        self.assertEqual(extract_property_price("Guide price £320k"), 320000.0)

    def test_symbolic_paths_extract_bedrooms(self) -> None:
        # PC1: missing
        self.assertIsNone(extract_bedrooms("N/A"))
        # PC2: integer in [0, 50]
        self.assertEqual(extract_bedrooms("studio"), 0)
        self.assertEqual(extract_bedrooms("four bedrooms"), 4)
        # PC3: out of range or fractional
        self.assertIsNone(extract_bedrooms(51))
        self.assertIsNone(extract_bedrooms(1.5))

    def test_symbolic_paths_classify_collection_error(self) -> None:
        cases = [
            (InvalidCsvFileError("bad"), "invalid_csv"),
            (TimeoutError("timed out"), "timeout_error"),
            (FileNotFoundError("no such file"), "file_not_found"),
            ("JSON parse failure", "parse_error"),
            ("HTTP 504 network error", "network_error"),
            ("invalid reliability", "validation_error"),
            ("unknown glitch", "unexpected_error"),
        ]
        for err, expected in cases:
            with self.subTest(err=err):
                self.assertEqual(classify_collection_error(err), expected)


if __name__ == "__main__":
    unittest.main()