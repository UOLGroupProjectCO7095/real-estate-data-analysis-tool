"""
User Story 6: Property Category Classification.

Assigns each property a category, listing type, price band and size band.
"""

import copy
import math
import re
from collections import Counter
from typing import Any, Dict, List, Optional

from .common import RENT_SALE_THRESHOLD
from .us5_data_format_standardisation import PROPERTY_TYPE_SYNONYMS

UNCLASSIFIED = "Unclassified"

CATEGORY_GROUPS: Dict[str, tuple] = {
    "Residential": ("apartment", "flat", "house", "condo", "townhouse", "villa", "duplex", "detached",
                    "semi-detached", "terraced", "bungalow", "cottage", "penthouse"),
    "Student Accommodation": ("studio", "ensuite", "non-ensuite", "shared-room"),
    "Commercial": ("office", "retail", "shop", "warehouse", "industrial"),
    "Land": ("land", "plot"),
}
CATEGORY_BY_TYPE: Dict[str, str] = {t: cat for cat, types in CATEGORY_GROUPS.items() for t in types}

# (upper limit, exclusive) -> label
RENT_BANDS = [(120.0, "Budget"), (180.0 + 1e-9, "Mid-range"), (float("inf"), "Premium")]
SALE_BANDS = [(200_000.0, "Budget"), (500_000.0 + 1e-9, "Mid-range"),
              (1_000_000.0, "Premium"), (float("inf"), "Luxury")]


def _to_float(value: Any) -> Optional[float]:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        num = float(value)
        return num if math.isfinite(num) else None
    text = str(value).strip().lower()
    text = re.sub(r"^(?:gbp|usd|eur)\s*", "", text)
    text = re.sub(r"[£$€,\s]", "", text)
    text = re.sub(r"(?:per(?:week|month|wk|mo)|p/?w|pw|pcm|p\.c\.m\.|p\.w\.|/w|/wk|/week|/m|/mo|/month)$", "", text)
    multiplier = 1.0
    if text.endswith("k"):
        multiplier, text = 1_000.0, text[:-1]
    elif text.endswith("m"):
        multiplier, text = 1_000_000.0, text[:-1]
    try:
        num = float(text) * multiplier
        return num if math.isfinite(num) else None
    except ValueError:
        return None


# --------------------------------------------------------------------------- AC1
def identify_property_types(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Identify the property_type value from each property record."""
    identified: List[Dict[str, Any]] = []
    for index, record in enumerate(records):
        raw_type = record.get("property_type") if isinstance(record, dict) else None
        cleaned = str(raw_type).strip().lower() if raw_type is not None and str(raw_type).strip() else None
        identified.append({
            "index": index,
            "property_id": record.get("property_id") if isinstance(record, dict) else None,
            "property_type": cleaned,
        })
    return identified


def classify_category(property_type: Any) -> str:
    if property_type is None or str(property_type).strip() == "":
        return UNCLASSIFIED
    raw = re.sub(r"\s+", " ", str(property_type).strip().lower())
    key = PROPERTY_TYPE_SYNONYMS.get(raw, raw.replace(" ", "-"))
    return CATEGORY_BY_TYPE.get(key, UNCLASSIFIED)


def identify_missing_or_unknown_categories(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Identify properties whose category is missing or unknown (Unclassified)."""
    flagged: List[Dict[str, Any]] = []
    for index, record in enumerate(records):
        raw_type = record.get("property_type") if isinstance(record, dict) else None
        is_empty = raw_type is None or str(raw_type).strip() == ""
        category = classify_category(raw_type)
        if is_empty or category == UNCLASSIFIED:
            flagged.append({
                "index": index,
                "property_id": record.get("property_id") if isinstance(record, dict) else None,
                "property_type": raw_type,
                "category": UNCLASSIFIED,
                "reason": "missing property type" if is_empty else f"unknown property type: {raw_type!r}",
            })
    return flagged


# --------------------------------------------------------------------------- AC2
def classify_listing_type(price: Any) -> str:
    value = _to_float(price)
    if value is None or value <= 0:
        return UNCLASSIFIED
    return "Rental" if value < RENT_SALE_THRESHOLD else "Sale"


# --------------------------------------------------------------------------- AC3
def classify_price_band(price: Any) -> str:
    listing_type = classify_listing_type(price)
    if listing_type == UNCLASSIFIED:
        return UNCLASSIFIED
    value = _to_float(price)
    bands = RENT_BANDS if listing_type == "Rental" else SALE_BANDS
    return next(label for limit, label in bands if value < limit)


# --------------------------------------------------------------------------- AC4
def classify_size_band(bedrooms: Any) -> str:
    value = _to_float(bedrooms)
    if value is None or value < 0 or not value.is_integer():
        return UNCLASSIFIED
    if value <= 1:
        return "Studio/Single"
    if value == 2:
        return "Small"
    if value == 3:
        return "Medium"
    return "Large"


# --------------------------------------------------------------------------- AC5
def classify_property(record: Dict[str, Any]) -> Dict[str, Any]:
    """Return a copy of the record with category, listing_type, price_band and size_band."""
    result = copy.deepcopy(record)
    result["category"] = classify_category(record.get("property_type"))
    result["listing_type"] = classify_listing_type(record.get("price"))
    result["price_band"] = classify_price_band(record.get("price"))
    result["size_band"] = classify_size_band(record.get("bedrooms"))
    return result


def classify_records(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return [classify_property(r) for r in records]


# --------------------------------------------------------------------------- AC6
def category_summary(classified: List[Dict[str, Any]]) -> Dict[str, Dict[str, int]]:
    return {
        key: dict(Counter(r.get(key, UNCLASSIFIED) for r in classified))
        for key in ("category", "listing_type", "price_band", "size_band")
    }


def generate_classification_report(records: List[Dict[str, Any]]) -> str:
    classified = classify_records(records)
    summary = category_summary(classified)
    lines = [
        "=" * 60,
        "PROPERTY CATEGORY CLASSIFICATION REPORT (User Story 6)",
        "=" * 60,
        f"Total records : {len(records)}",
    ]
    for group, counts in summary.items():
        lines.append("-" * 60)
        lines.append(f"By {group.replace('_', ' ')}:")
        for label, count in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
            lines.append(f"    {label:<24}: {count}")
    lines.append("-" * 60)
    lines.append(f"{'ID':<22}{'Category':<24}{'Listing':<9}{'Price band':<12}Size")
    for r in classified:
        lines.append(f"{str(r.get('property_id') or 'NO ID')[:21]:<22}{r['category']:<24}"
                     f"{r['listing_type']:<9}{r['price_band']:<12}{r['size_band']}")
    lines.append("=" * 60)
    return "\n".join(lines)
