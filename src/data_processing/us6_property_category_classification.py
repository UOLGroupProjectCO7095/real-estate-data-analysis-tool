import copy
import re
from collections import Counter
from typing import Any, Dict, List, Optional

from .common import DECIMAL_TOKEN_RE, RENT_SALE_THRESHOLD, parse_decimal_strict, try_parse
from .us5_data_format_standardisation import PROPERTY_TYPE_SYNONYMS

UNCLASSIFIED = "Unclassified"

CATEGORY_GROUPS: Dict[str, tuple] = {
    "Residential": (
        "apartment", "flat", "house", "condo", "townhouse", "villa", "duplex", "detached",
        "semi-detached", "terraced", "bungalow", "cottage", "penthouse",
    ),
    "Student Accommodation": ("studio", "ensuite", "non-ensuite", "shared-room"),
    "Commercial": ("office", "retail", "shop", "warehouse", "industrial"),
    "Land": ("land", "plot"),
}
CATEGORY_BY_TYPE: Dict[str, str] = {
    prop_type: group_label
    for group_label, group_types in CATEGORY_GROUPS.items()
    for prop_type in group_types
}

# Exclusive upper thresholds for weekly rent and sale price bands
RENT_BANDS = [(120.0, "Budget"), (180.0 + 1e-9, "Mid-range"), (float("inf"), "Premium")]
SALE_BANDS = [
    (200_000.0, "Budget"),
    (500_000.0 + 1e-9, "Mid-range"),
    (1_000_000.0, "Premium"),
    (float("inf"), "Luxury"),
]


def _parse_numeric_field(raw_val: Any) -> Optional[float]:
    if raw_val is None or isinstance(raw_val, bool):
        return None
    if isinstance(raw_val, (int, float)):
        return try_parse(parse_decimal_strict, raw_val, "numeric")
    cleaned_token = str(raw_val).strip().lower()
    cleaned_token = re.sub(r"^(?:gbp|usd|eur)\s*", "", cleaned_token)
    cleaned_token = re.sub(r"[£$€,\s]", "", cleaned_token)
    cleaned_token = re.sub(
        r"(?:per(?:week|month|wk|mo)|p/?w|pw|pcm|p\.c\.m\.|p\.w\.|/w|/wk|/week|/m|/mo|/month)$",
        "",
        cleaned_token,
    )
    scale_mult = 1.0
    if cleaned_token.endswith("k"):
        scale_mult, cleaned_token = 1_000.0, cleaned_token[:-1]
    elif cleaned_token.endswith("m"):
        scale_mult, cleaned_token = 1_000_000.0, cleaned_token[:-1]
    if not DECIMAL_TOKEN_RE.fullmatch(cleaned_token):
        return None
    parsed_base = try_parse(parse_decimal_strict, cleaned_token, "numeric")
    return None if parsed_base is None else parsed_base * scale_mult


def identify_property_types(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    detected_types: List[Dict[str, Any]] = []
    for row_idx, property_row in enumerate(records):
        type_cell = property_row.get("property_type") if isinstance(property_row, dict) else None
        normalised_type = (
            str(type_cell).strip().lower()
            if type_cell is not None and str(type_cell).strip()
            else None
        )
        detected_types.append({
            "index": row_idx,
            "property_id": property_row.get("property_id") if isinstance(property_row, dict) else None,
            "property_type": normalised_type,
        })
    return detected_types


def classify_category(property_type: Any) -> str:
    if property_type is None or str(property_type).strip() == "":
        return UNCLASSIFIED
    lowered_name = re.sub(r"\s+", " ", str(property_type).strip().lower())
    # Map common aliases like 'En-Suite' or 'Flat' before looking up the category group
    canonical_key = PROPERTY_TYPE_SYNONYMS.get(lowered_name, lowered_name.replace(" ", "-"))
    return CATEGORY_BY_TYPE.get(canonical_key, UNCLASSIFIED)


def identify_missing_or_unknown_categories(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    unclassified_entries: List[Dict[str, Any]] = []
    for row_idx, property_row in enumerate(records):
        type_cell = property_row.get("property_type") if isinstance(property_row, dict) else None
        blank_type = type_cell is None or str(type_cell).strip() == ""
        assigned_cat = classify_category(type_cell)
        if blank_type or assigned_cat == UNCLASSIFIED:
            unclassified_entries.append({
                "index": row_idx,
                "property_id": property_row.get("property_id") if isinstance(property_row, dict) else None,
                "property_type": type_cell,
                "category": UNCLASSIFIED,
                "reason": "missing property type" if blank_type else f"unknown property type: {type_cell!r}",
            })
    return unclassified_entries


def classify_listing_type(price: Any) -> str:
    price_amount = _parse_numeric_field(price)
    if price_amount is None or price_amount <= 0:
        return UNCLASSIFIED
    return "Rental" if price_amount < RENT_SALE_THRESHOLD else "Sale"


def classify_price_band(price: Any) -> str:
    market_mode = classify_listing_type(price)
    if market_mode == UNCLASSIFIED:
        return UNCLASSIFIED
    price_amount = _parse_numeric_field(price)
    tier_thresholds = RENT_BANDS if market_mode == "Rental" else SALE_BANDS
    return next(band_name for ceiling, band_name in tier_thresholds if price_amount < ceiling)


def classify_size_band(bedrooms: Any) -> str:
    bed_total = _parse_numeric_field(bedrooms)
    if bed_total is None or bed_total < 0 or not bed_total.is_integer():
        return UNCLASSIFIED
    if bed_total <= 1:
        return "Studio/Single"
    if bed_total == 2:
        return "Small"
    if bed_total == 3:
        return "Medium"
    return "Large"


def classify_property(record: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(record, dict):
        return {
            "category": UNCLASSIFIED,
            "listing_type": UNCLASSIFIED,
            "price_band": UNCLASSIFIED,
            "size_band": UNCLASSIFIED,
        }
    enriched_row = copy.deepcopy(record)
    enriched_row["category"] = classify_category(record.get("property_type"))
    enriched_row["listing_type"] = classify_listing_type(record.get("price"))
    enriched_row["price_band"] = classify_price_band(record.get("price"))
    enriched_row["size_band"] = classify_size_band(record.get("bedrooms"))
    return enriched_row


def classify_records(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return [classify_property(property_row) for property_row in records]


def category_summary(classified: List[Dict[str, Any]]) -> Dict[str, Dict[str, int]]:
    return {
        dimension: dict(Counter(row.get(dimension, UNCLASSIFIED) for row in classified if isinstance(row, dict)))
        for dimension in ("category", "listing_type", "price_band", "size_band")
    }


def generate_classification_report(records: List[Dict[str, Any]]) -> str:
    classified_batch = classify_records(records)
    grouped_counts = category_summary(classified_batch)
    report_lines = [
        "=" * 60,
        "PROPERTY CATEGORY CLASSIFICATION REPORT (User Story 6)",
        "=" * 60,
        f"Total records : {len(records)}",
    ]
    for group_name, tally_map in grouped_counts.items():
        report_lines.append("-" * 60)
        report_lines.append(f"By {group_name.replace('_', ' ')}:")
        for band_label, item_count in sorted(tally_map.items(), key=lambda pair: (-pair[1], pair[0])):
            report_lines.append(f"    {band_label:<24}: {item_count}")
    report_lines.append("-" * 60)
    report_lines.append(f"{'ID':<22}{'Category':<24}{'Listing':<9}{'Price band':<12}Size")
    for row in classified_batch:
        report_lines.append(
            f"{str(row.get('property_id') or 'NO ID')[:21]:<22}{row['category']:<24}"
            f"{row['listing_type']:<9}{row['price_band']:<12}{row['size_band']}"
        )
    report_lines.append("=" * 60)
    return "\n".join(report_lines)
