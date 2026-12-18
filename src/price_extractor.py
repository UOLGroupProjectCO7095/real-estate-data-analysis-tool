# ==============================================================================
# File: src/price_extractor.py
# Purpose: Implements Sprint 02 User Story 1 (Property Price Extraction): identifies
#          price data in collected records, extracts clean numeric prices, stores them
#          with the matching property records, and flags missing or invalid prices.
# ==============================================================================

"""Property Price Extraction Module (Sprint 02 - User Story 1 - Member 1: Data Collection)."""

# --- Imports ---
from __future__ import annotations

import copy
from dataclasses import dataclass, field
import math
from pathlib import Path
import re
from typing import Any

from src.exceptions import PriceExtractionError
from src.file_storage import (
    DEFAULT_PROPERTIES_CSV_PATH,
    load_properties_csv,
    write_properties_csv,
)

# --- Price Recognition Constants & Patterns ---
# Tokens treated as missing price information (aligned with Member 2's MISSING_TOKENS).
MISSING_PRICE_TOKENS: frozenset[str] = frozenset(
    {"", "na", "n/a", "none", "null", "nan", "-", "--", "?", "unknown", "tbd", "poa"}
)

# Candidate field names checked in priority order when identifying price data.
PRICE_FIELD_ALIASES: tuple[str, ...] = (
    "price",
    "asking_price",
    "rent",
    "weekly_rent",
    "monthly_rent",
    "amount",
    "cost",
    "price_text",
    "raw_price",
)

# Text fields searched as a fallback when no dedicated price field is populated.
TEXT_PRICE_FIELDS: tuple[str, ...] = ("title", "summary", "description", "raw_text")

# Matches standalone numeric price expressions such as "£350,000", "250k", "1.4m", "£135 pw".
_STANDALONE_PRICE_RE = re.compile(
    r"^(?:gbp|usd|eur|[£$€])?\s*"
    r"([+-]?\d+(?:,\d{3})*(?:\.\d+)?|\.\d+)\s*"
    r"([km])?\s*"
    r"(?:(?:per\s+(?:week|month|wk|mo)|p/?w|pw|pcm|p\.c\.m\.|p\.w\.|/w|/wk|/week|/m|/mo|/month))?$",
    re.IGNORECASE,
)

# Matches embedded currency expressions inside free-text property descriptions.
_EMBEDDED_CURRENCY_RE = re.compile(
    r"(?:gbp|usd|eur|[£$€])\s*([+-]?\d+(?:,\d{3})*(?:\.\d+)?)\s*([km])?"
    r"(?:\s*(?:per\s+(?:week|month)|pw|pcm|/week|/month))?",
    re.IGNORECASE,
)


# --- Price Extraction Result & Issue Models ---
# Records a property whose price was missing or failed numeric extraction.
@dataclass
class PriceIssue:
    """Represents a property record with a missing or invalid price."""

    index: int
    property_id: str
    issue_type: str  # "missing" or "invalid"
    raw_price: Any
    reason: str


# Summary report returned after extracting and storing property prices.
@dataclass
class PriceExtractionResult:
    """Summary of extracted prices, updated records, and missing/invalid price issues."""

    total_records: int
    extracted_count: int
    missing_count: int
    invalid_count: int
    persisted_count: int
    target_csv_path: str
    updated_records: list[dict[str, Any]] = field(default_factory=list)
    issues: list[PriceIssue] = field(default_factory=list)


# --- Price Identification (Acceptance Criterion 1) ---
def _is_missing_value(value: Any) -> bool:
    """Return True when a raw price value represents missing/absent information."""
    if value is None:
        return True
    if isinstance(value, str):
        return value.strip().lower() in MISSING_PRICE_TOKENS
    return False


# Acceptance Criterion 1: Identify property price information from collected property data.
def identify_price_info(record: dict[str, Any]) -> tuple[str | None, Any]:
    """
    Identify where price information resides in a collected property record.
    Returns (source_field, raw_value), or (None, None) if no price information is present.
    """
    if not isinstance(record, dict):
        return None, None

    lowered_keys = {
        str(k).strip().lstrip("\ufeff").lower(): k for k in record if k is not None
    }

    # 1. Check dedicated price fields first (even if explicitly empty/invalid, remember the first present key).
    first_empty_field: str | None = None
    first_empty_value: Any = None
    for alias in PRICE_FIELD_ALIASES:
        actual_key = lowered_keys.get(alias)
        if actual_key is None:
            continue
        raw_val = record[actual_key]
        if not _is_missing_value(raw_val):
            return actual_key, raw_val
        if first_empty_field is None:
            first_empty_field = actual_key
            first_empty_value = raw_val

    # 2. Fall back to scanning descriptive text fields for currency-prefixed prices.
    for text_field in TEXT_PRICE_FIELDS:
        actual_key = lowered_keys.get(text_field)
        if actual_key is None:
            continue
        raw_text = record[actual_key]
        if isinstance(raw_text, str):
            match = _EMBEDDED_CURRENCY_RE.search(raw_text)
            if match:
                return actual_key, match.group(0).strip()

    if first_empty_field is not None:
        return first_empty_field, first_empty_value

    return None, None


# --- Price Extraction & Formatting (Acceptance Criterion 2) ---
# Acceptance Criterion 2: Extract a valid positive numerical price from raw collected data.
def extract_property_price(raw_value: Any) -> float | None:
    """
    Extract a positive finite numeric price from a number or formatted string
    (e.g. '£450,000', '$1,200 pcm', '250k', '1.25m'). Returns None if missing or invalid.
    """
    if _is_missing_value(raw_value) or isinstance(raw_value, bool):
        return None

    if isinstance(raw_value, (int, float)):
        num = float(raw_value)
        if not math.isfinite(num) or num <= 0:
            return None
        return round(num, 2)

    if not isinstance(raw_value, str):
        return None

    cleaned = raw_value.strip()
    # Reject explicit price ranges like "100k - 200k" or multi-value strings.
    match = _STANDALONE_PRICE_RE.match(cleaned)
    if match is None:
        # Try extracting an embedded currency expression (e.g. "Offers over £325,000").
        embedded_matches = list(_EMBEDDED_CURRENCY_RE.finditer(cleaned))
        if len(embedded_matches) != 1:
            return None
        num_str, suffix = embedded_matches[0].group(1), embedded_matches[0].group(2)
    else:
        num_str, suffix = match.group(1), match.group(2)

    try:
        base = float(num_str.replace(",", ""))
    except ValueError:
        return None

    multiplier = 1.0
    if suffix:
        suffix_lower = suffix.lower()
        if suffix_lower == "k":
            multiplier = 1_000.0
        elif suffix_lower == "m":
            multiplier = 1_000_000.0

    result = base * multiplier
    if not math.isfinite(result) or result <= 0:
        return None
    return round(result, 2)


# Format an extracted float price cleanly for CSV storage (e.g. 450000 -> "450000", 115.5 -> "115.5").
def format_extracted_price(price: float) -> str:
    """Format a positive extracted float price as a clean numeric string for CSV storage."""
    rounded = round(price, 2)
    if rounded.is_integer():
        return str(int(rounded))
    return f"{rounded:.2f}".rstrip("0").rstrip(".")


# --- Record Extraction, Storage & Validation (Acceptance Criteria 3 & 4) ---
# Acceptance Criteria 1-4: Extract prices from records, attach to matching records, and report issues.
def extract_prices_from_records(records: list[dict[str, Any]]) -> PriceExtractionResult:
    """
    Identify and extract property prices across a list of collected property dictionaries,
    storing extracted prices on each matching record and recording missing/invalid prices.
    """
    if not isinstance(records, list):
        raise PriceExtractionError("Property records must be provided as a list of mappings.")

    updated_records: list[dict[str, Any]] = []
    issues: list[PriceIssue] = []
    extracted_count = 0
    missing_count = 0
    invalid_count = 0

    for index, record in enumerate(records):
        if not isinstance(record, dict):
            invalid_count += 1
            issues.append(
                PriceIssue(
                    index=index,
                    property_id="UNKNOWN",
                    issue_type="invalid",
                    raw_price=record,
                    reason="Property record is not a dictionary.",
                )
            )
            continue

        cloned = copy.deepcopy(record)
        prop_id = str(cloned.get("property_id") or f"ROW_{index + 1}").strip()
        source_field, raw_price = identify_price_info(cloned)

        if source_field is None or _is_missing_value(raw_price):
            missing_count += 1
            cloned["price"] = ""
            issues.append(
                PriceIssue(
                    index=index,
                    property_id=prop_id,
                    issue_type="missing",
                    raw_price=raw_price,
                    reason="Missing property price information.",
                )
            )
            updated_records.append(cloned)
            continue

        extracted = extract_property_price(raw_price)
        if extracted is None:
            invalid_count += 1
            issues.append(
                PriceIssue(
                    index=index,
                    property_id=prop_id,
                    issue_type="invalid",
                    raw_price=raw_price,
                    reason=f"Invalid property price value: {raw_price!r} (from '{source_field}').",
                )
            )
            updated_records.append(cloned)
            continue

        # Store the extracted clean price directly with the matching property record.
        cloned["price"] = format_extracted_price(extracted)
        extracted_count += 1
        updated_records.append(cloned)

    return PriceExtractionResult(
        total_records=len(records),
        extracted_count=extracted_count,
        missing_count=missing_count,
        invalid_count=invalid_count,
        persisted_count=0,
        target_csv_path="",
        updated_records=updated_records,
        issues=issues,
    )


# Acceptance Criterion 3: Load collected records, extract prices, and persist updated records to storage.
def extract_and_store_prices(
    records: list[dict[str, Any]] | None = None,
    *,
    source_csv_path: str | Path | None = None,
    target_csv_path: str | Path | None = None,
    persist: bool = True,
) -> PriceExtractionResult:
    """
    Extract property prices from provided records or a CSV file and store updated
    records back into Data/properties.csv (or target_csv_path).
    """
    src_path = Path(source_csv_path) if source_csv_path is not None else Path(DEFAULT_PROPERTIES_CSV_PATH)
    dst_path = Path(target_csv_path) if target_csv_path is not None else src_path

    if records is None:
        if not src_path.exists():
            raise PriceExtractionError(f"Property data file not found: '{src_path}'.")
        input_records = load_properties_csv(src_path)
    else:
        input_records = records

    result = extract_prices_from_records(input_records)
    result.target_csv_path = str(dst_path)

    if persist and result.updated_records:
        result.persisted_count = write_properties_csv(result.updated_records, csv_path=dst_path)

    return result


# --- Display Report Formatting ---
# Format a clear console report summarizing extracted prices and missing/invalid records.
def format_price_extraction_report(result: PriceExtractionResult) -> str:
    """Format a PriceExtractionResult summary and issue breakdown for display."""
    lines = [
        "=" * 70,
        "                  PROPERTY PRICE EXTRACTION REPORT                  ",
        "=" * 70,
        f"Total Records      : {result.total_records}",
        f"Extracted Valid    : {result.extracted_count}",
        f"Missing Prices     : {result.missing_count}",
        f"Invalid Prices     : {result.invalid_count}",
        f"Records Stored     : {result.persisted_count}"
        + (f" -> {result.target_csv_path}" if result.target_csv_path else ""),
    ]

    if result.issues:
        lines.append("-" * 70)
        lines.append("Identified Missing / Invalid Prices:")
        for issue in result.issues:
            tag = "MISSING" if issue.issue_type == "missing" else "INVALID"
            lines.append(
                f"  [{tag}] Row #{issue.index + 1} (ID: {issue.property_id}): {issue.reason}"
            )
    else:
        lines.append("-" * 70)
        lines.append("All property records contain valid extracted prices.")

    lines.append("=" * 70)
    return "\n".join(lines)
