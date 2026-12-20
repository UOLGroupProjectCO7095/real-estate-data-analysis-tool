"""
User Story 2: Duplicate Property Detection.

Finds duplicate property listings using four matching rules
(exact, property ID, listing URL and key attributes) and removes them.
"""

import re
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urlsplit

from .common import REQUIRED_FIELDS
from .us5_data_format_standardisation import PROPERTY_TYPE_SYNONYMS

ATTRIBUTE_FIELDS = ["property_type", "location", "price", "bedrooms", "bathrooms"]
NUMERIC_ATTRIBUTES = ("price", "bedrooms", "bathrooms")


def _norm_text(value: Any) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip().lower()


def _norm_property_type(value: Any) -> str:
    text = _norm_text(value)
    if not text:
        return ""
    return PROPERTY_TYPE_SYNONYMS.get(text, text.replace(" ", "-"))


def _norm_number(value: Any) -> Optional[float]:
    """Parse numbers such as 320000, '320,000', '£320,000', '£115 pw', '450k', '1.2m'."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = _norm_text(value)
    text = re.sub(r"^(?:gbp|usd|eur)\s*", "", text)
    text = re.sub(r"[£$€,\s]", "", text)
    text = re.sub(r"(?:per(?:week|month|wk|mo)|p/?w|pw|pcm|p\.c\.m\.|p\.w\.|/w|/wk|/week|/m|/mo|/month)$", "", text)
    multiplier = 1.0
    if text.endswith("k"):
        multiplier, text = 1_000.0, text[:-1]
    elif text.endswith("m"):
        multiplier, text = 1_000_000.0, text[:-1]
    try:
        return float(text) * multiplier
    except ValueError:
        return None


def normalise_url(url: Any) -> str:
    """Canonical form of a URL for comparison (no scheme, www., query, fragment or trailing slash)."""
    text = _norm_text(url)
    if not text:
        return ""
    if "://" not in text:
        text = "http://" + text
    parts = urlsplit(text)
    host = parts.netloc[4:] if parts.netloc.startswith("www.") else parts.netloc
    return f"{host}{parts.path.rstrip('/')}"


# --------------------------------------------------------------------------- AC1
def is_exact_duplicate(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> bool:
    keys = set(REQUIRED_FIELDS) | set(rec1) | set(rec2)
    return all(_norm_text(rec1.get(k)) == _norm_text(rec2.get(k)) for k in keys)


# --------------------------------------------------------------------------- AC2
def is_id_duplicate(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> bool:
    id1, id2 = _norm_text(rec1.get("property_id")), _norm_text(rec2.get("property_id"))
    return bool(id1) and id1 == id2


# --------------------------------------------------------------------------- AC3
def is_url_duplicate(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> bool:
    url1, url2 = normalise_url(rec1.get("listing_url")), normalise_url(rec2.get("listing_url"))
    return bool(url1) and url1 == url2


# --------------------------------------------------------------------------- AC4
def is_attribute_duplicate(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> bool:
    for field in ATTRIBUTE_FIELDS:
        if field in NUMERIC_ATTRIBUTES:
            a, b = _norm_number(rec1.get(field)), _norm_number(rec2.get(field))
            if a is None or b is None or abs(a - b) > 1e-9:
                return False
        elif field == "property_type":
            a, b = _norm_property_type(rec1.get(field)), _norm_property_type(rec2.get(field))
            if not a or a != b:
                return False
        else:
            a, b = _norm_text(rec1.get(field)), _norm_text(rec2.get(field))
            if not a or a != b:
                return False
    return True


def duplicate_reason(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> Optional[str]:
    """Return the strongest reason two records are duplicates, or None."""
    if is_exact_duplicate(rec1, rec2):
        return "exact"
    if is_id_duplicate(rec1, rec2):
        return "property_id"
    attributes_match = is_attribute_duplicate(rec1, rec2)
    if attributes_match and is_url_duplicate(rec1, rec2):
        return "url+attributes"
    if attributes_match:
        return "attributes"
    return None


# --------------------------------------------------------------------------- AC5
def find_duplicates(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Return every duplicate pair as {index_a, index_b, property_id_a, property_id_b, reason}.

    A shared URL alone is not reported: one search-results page (e.g. a
    Rightmove city page) is shared by many different properties.
    """
    pairs: List[Dict[str, Any]] = []
    for i in range(len(records)):
        for j in range(i + 1, len(records)):
            reason = duplicate_reason(records[i], records[j])
            if reason:
                pairs.append({
                    "index_a": i,
                    "index_b": j,
                    "property_id_a": records[i].get("property_id"),
                    "property_id_b": records[j].get("property_id"),
                    "reason": reason,
                })
    return pairs


# --------------------------------------------------------------------------- AC6
def remove_duplicates(records: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Keep the first occurrence of each property. Returns (unique, removed)."""
    duplicate_indexes = {pair["index_b"] for pair in find_duplicates(records)}
    unique = [r for i, r in enumerate(records) if i not in duplicate_indexes]
    removed = [r for i, r in enumerate(records) if i in duplicate_indexes]
    return unique, removed


# --------------------------------------------------------------------------- AC7
def generate_duplicate_report(records: List[Dict[str, Any]]) -> str:
    pairs = find_duplicates(records)
    unique, removed = remove_duplicates(records)
    lines = [
        "=" * 60,
        "DUPLICATE PROPERTY DETECTION REPORT (User Story 2)",
        "=" * 60,
        f"Total records      : {len(records)}",
        f"Duplicate pairs    : {len(pairs)}",
        f"Records to remove  : {len(removed)}",
        f"Unique records     : {len(unique)}",
    ]
    if pairs:
        lines.append("-" * 60)
        for p in pairs:
            lines.append(
                f"Row {p['index_a'] + 1} ({p['property_id_a'] or 'NO ID'}) <-> "
                f"Row {p['index_b'] + 1} ({p['property_id_b'] or 'NO ID'})  [{p['reason']}]"
            )
    lines.append("=" * 60)
    return "\n".join(lines)
