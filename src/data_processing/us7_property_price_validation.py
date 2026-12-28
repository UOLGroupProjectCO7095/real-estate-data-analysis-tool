import copy
import re
from typing import Any, Dict, List, Optional, Tuple

from .common import DECIMAL_TOKEN_RE, FieldParseError, MISSING_TOKENS, parse_decimal_strict, try_parse

MIN_VALID_PRICE: float = 50.0
MAX_VALID_PRICE: float = 50_000_000.0


def retrieve_property_prices(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    price_snapshots: List[Dict[str, Any]] = []
    for row_idx, property_row in enumerate(records):
        if isinstance(property_row, dict):
            price_snapshots.append({
                "index": row_idx,
                "property_id": property_row.get("property_id") or None,
                "raw_price": property_row.get("price"),
            })
        else:
            price_snapshots.append({
                "index": row_idx,
                "property_id": None,
                "raw_price": None,
            })
    return price_snapshots


def _parse_price_strict(raw_val: Any) -> float:
    if raw_val is None or isinstance(raw_val, bool):
        raise FieldParseError("price", raw_val, "non-numeric type")
    if isinstance(raw_val, (int, float)):
        return round(parse_decimal_strict(raw_val, "price"), 2)
    if not isinstance(raw_val, str):
        raise FieldParseError("price", raw_val, "unsupported price object")

    trimmed_input = raw_val.strip()
    if trimmed_input.lower() in MISSING_TOKENS:
        raise FieldParseError("price", raw_val, "missing price placeholder")

    # Strip currency markers and rent suffixes like 'pw' or 'pcm' before parsing
    normalised_token = trimmed_input.lower()
    normalised_token = re.sub(r"^(?:gbp|usd|eur)\s*", "", normalised_token)
    normalised_token = re.sub(r"[£$€,\s]", "", normalised_token)
    normalised_token = re.sub(
        r"(?:per(?:week|month|wk|mo)|p/?w|pw|pcm|p\.c\.m\.|p\.w\.|/w|/wk|/week|/m|/mo|/month)$",
        "",
        normalised_token,
    )
    scale_factor = 1.0
    if normalised_token.endswith("k"):
        scale_factor, normalised_token = 1_000.0, normalised_token[:-1]
    elif normalised_token.endswith("m"):
        scale_factor, normalised_token = 1_000_000.0, normalised_token[:-1]

    if not DECIMAL_TOKEN_RE.fullmatch(normalised_token):
        raise FieldParseError("price", raw_val, "unrecognised price token")
    return round(parse_decimal_strict(normalised_token, "price") * scale_factor, 2)


def parse_numerical_price(value: Any) -> Optional[float]:
    return try_parse(_parse_price_strict, value)


def is_valid_numerical_price(value: Any) -> bool:
    return parse_numerical_price(value) is not None


def identify_invalid_prices(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    bad_price_rows: List[Dict[str, Any]] = []
    for snapshot in retrieve_property_prices(records):
        price_cell = snapshot["raw_price"]
        missing_flag = price_cell is None or (
            isinstance(price_cell, str) and price_cell.strip().lower() in MISSING_TOKENS
        )
        if missing_flag:
            bad_price_rows.append({
                **snapshot,
                "parsed_price": None,
                "reason": "missing price",
            })
            continue

        numeric_price = parse_numerical_price(price_cell)
        if numeric_price is None:
            bad_price_rows.append({
                **snapshot,
                "parsed_price": None,
                "reason": f"non-numerical price ({price_cell!r})",
            })
        elif numeric_price == 0:
            bad_price_rows.append({
                **snapshot,
                "parsed_price": numeric_price,
                "reason": "zero price",
            })
        elif numeric_price < 0:
            bad_price_rows.append({
                **snapshot,
                "parsed_price": numeric_price,
                "reason": f"negative price ({numeric_price})",
            })
    return bad_price_rows


def identify_unusual_prices(
    records: List[Dict[str, Any]],
    min_price: float = MIN_VALID_PRICE,
    max_price: float = MAX_VALID_PRICE,
) -> List[Dict[str, Any]]:
    outlier_rows: List[Dict[str, Any]] = []
    for snapshot in retrieve_property_prices(records):
        numeric_price = parse_numerical_price(snapshot["raw_price"])
        if numeric_price is None or numeric_price <= 0:
            continue
        if numeric_price < min_price:
            outlier_rows.append({
                **snapshot,
                "parsed_price": numeric_price,
                "reason": f"unusually low price ({numeric_price} < {min_price})",
            })
        elif numeric_price > max_price:
            outlier_rows.append({
                **snapshot,
                "parsed_price": numeric_price,
                "reason": f"unusually high price ({numeric_price} > {max_price})",
            })
    return outlier_rows


def _assess_price_cell(
    price_cell: Any,
    min_price: float = MIN_VALID_PRICE,
    max_price: float = MAX_VALID_PRICE,
) -> Tuple[bool, Optional[float], Optional[str]]:
    if price_cell is None or (isinstance(price_cell, str) and price_cell.strip().lower() in MISSING_TOKENS):
        return False, None, "missing price"
    numeric_price = parse_numerical_price(price_cell)
    if numeric_price is None:
        return False, None, f"non-numerical price ({price_cell!r})"
    if numeric_price == 0:
        return False, numeric_price, "zero price"
    if numeric_price < 0:
        return False, numeric_price, f"negative price ({numeric_price})"
    if numeric_price < min_price:
        return False, numeric_price, f"unusually low price ({numeric_price} < {min_price})"
    if numeric_price > max_price:
        return False, numeric_price, f"unusually high price ({numeric_price} > {max_price})"
    return True, numeric_price, None


def flag_invalid_prices(
    records: List[Dict[str, Any]],
    min_price: float = MIN_VALID_PRICE,
    max_price: float = MAX_VALID_PRICE,
) -> List[Dict[str, Any]]:
    """Annotate a copy of each record with price review flags without mutating input."""
    annotated_batch: List[Dict[str, Any]] = []
    for property_row in records:
        if not isinstance(property_row, dict):
            annotated_batch.append({
                "property_id": None,
                "price_valid": False,
                "validated_price": None,
                "flagged_for_review": True,
                "price_flag_reason": "record must be a dictionary",
            })
            continue

        row_copy = copy.deepcopy(property_row)
        price_ok, parsed_amount, flag_note = _assess_price_cell(
            property_row.get("price"), min_price=min_price, max_price=max_price
        )
        row_copy["price_valid"] = price_ok
        row_copy["validated_price"] = parsed_amount if price_ok else None
        row_copy["flagged_for_review"] = not price_ok
        row_copy["price_flag_reason"] = flag_note
        annotated_batch.append(row_copy)
    return annotated_batch


def filter_valid_price_records(
    records: List[Dict[str, Any]],
    min_price: float = MIN_VALID_PRICE,
    max_price: float = MAX_VALID_PRICE,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    approved_rows: List[Dict[str, Any]] = []
    review_queue: List[Dict[str, Any]] = []

    for row_idx, property_row in enumerate(records):
        if not isinstance(property_row, dict):
            review_queue.append({
                "index": row_idx,
                "property_id": None,
                "record": property_row,
                "reason": "record must be a dictionary",
            })
            continue

        price_ok, parsed_amount, flag_note = _assess_price_cell(
            property_row.get("price"), min_price=min_price, max_price=max_price
        )
        if price_ok and parsed_amount is not None:
            approved_copy = copy.deepcopy(property_row)
            approved_copy["price"] = parsed_amount
            approved_rows.append(approved_copy)
        else:
            review_queue.append({
                "index": row_idx,
                "property_id": property_row.get("property_id") or None,
                "record": copy.deepcopy(property_row),
                "reason": flag_note,
            })

    return approved_rows, review_queue


def generate_price_validation_report(
    records: List[Dict[str, Any]],
    min_price: float = MIN_VALID_PRICE,
    max_price: float = MAX_VALID_PRICE,
) -> str:
    approved_rows, review_queue = filter_valid_price_records(
        records, min_price=min_price, max_price=max_price
    )
    outlier_rows = identify_unusual_prices(records, min_price=min_price, max_price=max_price)
    bad_price_rows = identify_invalid_prices(records)

    report_lines = [
        "=" * 60,
        "PROPERTY PRICE VALIDATION REPORT (User Story 7)",
        "=" * 60,
        f"Total records evaluated : {len(records)}",
        f"Valid price records     : {len(approved_rows)}",
        f"Invalid prices          : {len(bad_price_rows)}",
        f"Unusual prices          : {len(outlier_rows)}",
        f"Flagged for review      : {len(review_queue)}",
    ]
    if review_queue:
        report_lines.append("-" * 60)
        for flagged_entry in review_queue:
            report_lines.append(
                f"Row {flagged_entry['index'] + 1} "
                f"({flagged_entry['property_id'] or 'NO ID'}): {flagged_entry['reason']}"
            )
    report_lines.append("=" * 60)
    return "\n".join(report_lines)
