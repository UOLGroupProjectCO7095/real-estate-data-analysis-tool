import re
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urlsplit

from .common import DECIMAL_TOKEN_RE, REQUIRED_FIELDS, parse_decimal_strict, try_parse
from .us5_data_format_standardisation import PROPERTY_TYPE_SYNONYMS

ATTRIBUTE_FIELDS = ["property_type", "location", "price", "bedrooms", "bathrooms"]
NUMERIC_ATTRIBUTES = ("price", "bedrooms", "bathrooms")


def _clean_lower(raw_val: Any) -> str:
    if raw_val is None:
        return ""
    return re.sub(r"\s+", " ", str(raw_val)).strip().lower()


def _canonical_type(raw_val: Any) -> str:
    lowered_type = _clean_lower(raw_val)
    if not lowered_type:
        return ""
    return PROPERTY_TYPE_SYNONYMS.get(lowered_type, lowered_type.replace(" ", "-"))


def _parse_comparable_number(raw_val: Any) -> Optional[float]:
    if raw_val is None or isinstance(raw_val, bool):
        return None
    if isinstance(raw_val, (int, float)):
        return try_parse(parse_decimal_strict, raw_val, "attribute")
    raw_str = _clean_lower(raw_val)
    raw_str = re.sub(r"^(?:gbp|usd|eur)\s*", "", raw_str)
    raw_str = re.sub(r"[£$€,\s]", "", raw_str)
    raw_str = re.sub(
        r"(?:per(?:week|month|wk|mo)|p/?w|pw|pcm|p\.c\.m\.|p\.w\.|/w|/wk|/week|/m|/mo|/month)$",
        "",
        raw_str,
    )
    scale_factor = 1.0
    if raw_str.endswith("k"):
        scale_factor, raw_str = 1_000.0, raw_str[:-1]
    elif raw_str.endswith("m"):
        scale_factor, raw_str = 1_000_000.0, raw_str[:-1]
    if not DECIMAL_TOKEN_RE.fullmatch(raw_str):
        return None
    base_val = try_parse(parse_decimal_strict, raw_str, "attribute")
    return None if base_val is None else base_val * scale_factor


def normalise_url(url: Any) -> str:
    # Strip scheme, www., query params, and trailing slash so equivalent links match
    raw_url = _clean_lower(url)
    if not raw_url:
        return ""
    if "://" not in raw_url:
        raw_url = "http://" + raw_url
    try:
        parsed_url = urlsplit(raw_url)
    except ValueError:
        return ""
    domain_host = (
        parsed_url.netloc[4:] if parsed_url.netloc.startswith("www.") else parsed_url.netloc
    )
    return f"{domain_host}{parsed_url.path.rstrip('/')}"


def is_exact_duplicate(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> bool:
    if not isinstance(rec1, dict) or not isinstance(rec2, dict):
        return False
    combined_keys = set(REQUIRED_FIELDS) | set(rec1) | set(rec2)
    return all(_clean_lower(rec1.get(col_key)) == _clean_lower(rec2.get(col_key)) for col_key in combined_keys)


def is_id_duplicate(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> bool:
    if not isinstance(rec1, dict) or not isinstance(rec2, dict):
        return False
    first_id, second_id = _clean_lower(rec1.get("property_id")), _clean_lower(rec2.get("property_id"))
    return bool(first_id) and first_id == second_id


def is_url_duplicate(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> bool:
    if not isinstance(rec1, dict) or not isinstance(rec2, dict):
        return False
    first_url, second_url = normalise_url(rec1.get("listing_url")), normalise_url(rec2.get("listing_url"))
    return bool(first_url) and first_url == second_url


def is_attribute_duplicate(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> bool:
    if not isinstance(rec1, dict) or not isinstance(rec2, dict):
        return False
    for attr_name in ATTRIBUTE_FIELDS:
        if attr_name in NUMERIC_ATTRIBUTES:
            left_num = _parse_comparable_number(rec1.get(attr_name))
            right_num = _parse_comparable_number(rec2.get(attr_name))
            if left_num is None or right_num is None or abs(left_num - right_num) > 1e-9:
                return False
        elif attr_name == "property_type":
            left_type = _canonical_type(rec1.get(attr_name))
            right_type = _canonical_type(rec2.get(attr_name))
            if not left_type or left_type != right_type:
                return False
        else:
            left_txt = _clean_lower(rec1.get(attr_name))
            right_txt = _clean_lower(rec2.get(attr_name))
            if not left_txt or left_txt != right_txt:
                return False
    return True


def duplicate_reason(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> Optional[str]:
    if not isinstance(rec1, dict) or not isinstance(rec2, dict):
        return None
    if is_exact_duplicate(rec1, rec2):
        return "exact"
    if is_id_duplicate(rec1, rec2):
        return "property_id"
    # Don't flag a shared city search URL on its own unless the core property details also match
    same_attributes = is_attribute_duplicate(rec1, rec2)
    if same_attributes and is_url_duplicate(rec1, rec2):
        return "url+attributes"
    if same_attributes:
        return "attributes"
    return None


def find_duplicates(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    matched_pairs: List[Dict[str, Any]] = []
    for left_idx in range(len(records)):
        for right_idx in range(left_idx + 1, len(records)):
            match_kind = duplicate_reason(records[left_idx], records[right_idx])
            if match_kind:
                matched_pairs.append({
                    "index_a": left_idx,
                    "index_b": right_idx,
                    "property_id_a": records[left_idx].get("property_id") if isinstance(records[left_idx], dict) else None,
                    "property_id_b": records[right_idx].get("property_id") if isinstance(records[right_idx], dict) else None,
                    "reason": match_kind,
                })
    return matched_pairs


def remove_duplicates(
    records: List[Dict[str, Any]],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    drop_indices = {match_pair["index_b"] for match_pair in find_duplicates(records)}
    deduplicated_rows = [row for row_idx, row in enumerate(records) if row_idx not in drop_indices]
    discarded_rows = [row for row_idx, row in enumerate(records) if row_idx in drop_indices]
    return deduplicated_rows, discarded_rows


def generate_duplicate_report(records: List[Dict[str, Any]]) -> str:
    matched_pairs = find_duplicates(records)
    deduplicated_rows, discarded_rows = remove_duplicates(records)
    report_lines = [
        "=" * 60,
        "DUPLICATE PROPERTY DETECTION REPORT (User Story 2)",
        "=" * 60,
        f"Total records      : {len(records)}",
        f"Duplicate pairs    : {len(matched_pairs)}",
        f"Records to remove  : {len(discarded_rows)}",
        f"Unique records     : {len(deduplicated_rows)}",
    ]
    if matched_pairs:
        report_lines.append("-" * 60)
        for match_pair in matched_pairs:
            report_lines.append(
                f"Row {match_pair['index_a'] + 1} ({match_pair['property_id_a'] or 'NO ID'}) <-> "
                f"Row {match_pair['index_b'] + 1} ({match_pair['property_id_b'] or 'NO ID'})  "
                f"[{match_pair['reason']}]"
            )
    report_lines.append("=" * 60)
    return "\n".join(report_lines)
