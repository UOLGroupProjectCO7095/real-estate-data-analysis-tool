"""
User Story 7: Property Price Validation.

Acceptance Criteria:
1. The system should retrieve property prices from collected property records.
2. The system should validate that property prices contain valid numerical values.
3. The system should identify zero, negative, or invalid property prices.
4. The system should identify unusually high or low property prices based on predefined validation rules.
5. The system should flag invalid property prices for further review.
6. The system should allow only valid property prices to be used in further analysis.
"""

import copy
import math
import re
from typing import Any, Dict, List, Optional, Tuple

from .common import MISSING_TOKENS

MIN_VALID_PRICE: float = 50.0
MAX_VALID_PRICE: float = 50_000_000.0


# --------------------------------------------------------------------------- AC1
def retrieve_property_prices(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Retrieve raw property price entries from collected property records."""
    retrieved: List[Dict[str, Any]] = []
    for index, record in enumerate(records):
        if isinstance(record, dict):
            retrieved.append({
                "index": index,
                "property_id": record.get("property_id") or None,
                "raw_price": record.get("price"),
            })
        else:
            retrieved.append({
                "index": index,
                "property_id": None,
                "raw_price": None,
            })
    return retrieved


# --------------------------------------------------------------------------- AC2
def parse_numerical_price(value: Any) -> Optional[float]:
    """Parse a price into a finite float, or return None if not a valid numerical value."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        num = float(value)
        return num if math.isfinite(num) else None
    if not isinstance(value, str):
        return None

    stripped = value.strip()
    if stripped.lower() in MISSING_TOKENS:
        return None

    cleaned = stripped.lower()
    cleaned = re.sub(r"^(?:gbp|usd|eur)\s*", "", cleaned)
    cleaned = re.sub(r"[£$€,\s]", "", cleaned)
    cleaned = re.sub(
        r"(?:per(?:week|month|wk|mo)|p/?w|pw|pcm|p\.c\.m\.|p\.w\.|/w|/wk|/week|/m|/mo|/month)$",
        "",
        cleaned,
    )
    multiplier = 1.0
    if cleaned.endswith("k"):
        multiplier, cleaned = 1_000.0, cleaned[:-1]
    elif cleaned.endswith("m"):
        multiplier, cleaned = 1_000_000.0, cleaned[:-1]

    try:
        num = float(cleaned) * multiplier
    except ValueError:
        return None
    return round(num, 2) if math.isfinite(num) else None


def is_valid_numerical_price(value: Any) -> bool:
    """Return True if the price represents a valid numerical value."""
    return parse_numerical_price(value) is not None


# --------------------------------------------------------------------------- AC3
def identify_invalid_prices(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Identify records with missing, non-numerical, zero, or negative property prices."""
    invalid_entries: List[Dict[str, Any]] = []
    for item in retrieve_property_prices(records):
        raw = item["raw_price"]
        is_missing = raw is None or (isinstance(raw, str) and raw.strip().lower() in MISSING_TOKENS)
        if is_missing:
            invalid_entries.append({
                **item,
                "parsed_price": None,
                "reason": "missing price",
            })
            continue

        num = parse_numerical_price(raw)
        if num is None:
            invalid_entries.append({
                **item,
                "parsed_price": None,
                "reason": f"non-numerical price ({raw!r})",
            })
        elif num == 0:
            invalid_entries.append({
                **item,
                "parsed_price": num,
                "reason": "zero price",
            })
        elif num < 0:
            invalid_entries.append({
                **item,
                "parsed_price": num,
                "reason": f"negative price ({num})",
            })
    return invalid_entries


# --------------------------------------------------------------------------- AC4
def identify_unusual_prices(
    records: List[Dict[str, Any]],
    min_price: float = MIN_VALID_PRICE,
    max_price: float = MAX_VALID_PRICE,
) -> List[Dict[str, Any]]:
    """Identify positive numerical prices that are unusually low or unusually high."""
    unusual_entries: List[Dict[str, Any]] = []
    for item in retrieve_property_prices(records):
        num = parse_numerical_price(item["raw_price"])
        if num is None or num <= 0:
            continue
        if num < min_price:
            unusual_entries.append({
                **item,
                "parsed_price": num,
                "reason": f"unusually low price ({num} < {min_price})",
            })
        elif num > max_price:
            unusual_entries.append({
                **item,
                "parsed_price": num,
                "reason": f"unusually high price ({num} > {max_price})",
            })
    return unusual_entries


# --------------------------------------------------------------------------- AC5
def _diagnose_price(
    raw_price: Any,
    min_price: float = MIN_VALID_PRICE,
    max_price: float = MAX_VALID_PRICE,
) -> Tuple[bool, Optional[float], Optional[str]]:
    """Return (is_valid, parsed_price, error_reason) for a single raw price."""
    if raw_price is None or (isinstance(raw_price, str) and raw_price.strip().lower() in MISSING_TOKENS):
        return False, None, "missing price"
    num = parse_numerical_price(raw_price)
    if num is None:
        return False, None, f"non-numerical price ({raw_price!r})"
    if num == 0:
        return False, num, "zero price"
    if num < 0:
        return False, num, f"negative price ({num})"
    if num < min_price:
        return False, num, f"unusually low price ({num} < {min_price})"
    if num > max_price:
        return False, num, f"unusually high price ({num} > {max_price})"
    return True, num, None


def flag_invalid_prices(
    records: List[Dict[str, Any]],
    min_price: float = MIN_VALID_PRICE,
    max_price: float = MAX_VALID_PRICE,
) -> List[Dict[str, Any]]:
    """Return copies of records annotated with price validation flags for review."""
    flagged_output: List[Dict[str, Any]] = []
    for record in records:
        if not isinstance(record, dict):
            flagged_output.append({
                "property_id": None,
                "price_valid": False,
                "validated_price": None,
                "flagged_for_review": True,
                "price_flag_reason": "record must be a dictionary",
            })
            continue

        entry = copy.deepcopy(record)
        is_valid, parsed, reason = _diagnose_price(
            record.get("price"), min_price=min_price, max_price=max_price
        )
        entry["price_valid"] = is_valid
        entry["validated_price"] = parsed if is_valid else None
        entry["flagged_for_review"] = not is_valid
        entry["price_flag_reason"] = reason
        flagged_output.append(entry)
    return flagged_output


# --------------------------------------------------------------------------- AC6
def filter_valid_price_records(
    records: List[Dict[str, Any]],
    min_price: float = MIN_VALID_PRICE,
    max_price: float = MAX_VALID_PRICE,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Allow only records with valid prices for analysis; return (valid_records, flagged_records)."""
    valid_records: List[Dict[str, Any]] = []
    flagged_records: List[Dict[str, Any]] = []

    for index, record in enumerate(records):
        if not isinstance(record, dict):
            flagged_records.append({
                "index": index,
                "property_id": None,
                "record": record,
                "reason": "record must be a dictionary",
            })
            continue

        is_valid, parsed, reason = _diagnose_price(
            record.get("price"), min_price=min_price, max_price=max_price
        )
        if is_valid and parsed is not None:
            clean_copy = copy.deepcopy(record)
            clean_copy["price"] = parsed
            valid_records.append(clean_copy)
        else:
            flagged_records.append({
                "index": index,
                "property_id": record.get("property_id") or None,
                "record": copy.deepcopy(record),
                "reason": reason,
            })

    return valid_records, flagged_records


def generate_price_validation_report(
    records: List[Dict[str, Any]],
    min_price: float = MIN_VALID_PRICE,
    max_price: float = MAX_VALID_PRICE,
) -> str:
    """Generate a summary report of property price validation results."""
    valid, flagged = filter_valid_price_records(records, min_price=min_price, max_price=max_price)
    unusual = identify_unusual_prices(records, min_price=min_price, max_price=max_price)
    invalid = identify_invalid_prices(records)

    lines = [
        "=" * 60,
        "PROPERTY PRICE VALIDATION REPORT (User Story 7)",
        "=" * 60,
        f"Total records evaluated : {len(records)}",
        f"Valid price records     : {len(valid)}",
        f"Invalid prices          : {len(invalid)}",
        f"Unusual prices          : {len(unusual)}",
        f"Flagged for review      : {len(flagged)}",
    ]
    if flagged:
        lines.append("-" * 60)
        for item in flagged:
            lines.append(
                f"Row {item['index'] + 1} ({item['property_id'] or 'NO ID'}): {item['reason']}"
            )
    lines.append("=" * 60)
    return "\n".join(lines)
