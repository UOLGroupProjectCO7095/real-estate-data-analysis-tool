import copy
import os
import re
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urlsplit, urlunsplit

from .common import (
    DATA_DIR,
    DECIMAL_TOKEN_RE,
    FieldParseError,
    parse_decimal_strict,
    save_properties,
    try_parse,
)

DEFAULT_STANDARDISED_FILE = os.path.join(DATA_DIR, "standardised_properties.csv")
_SQFT_TO_SQM_RATIO = 0.09290304

PROPERTY_TYPE_SYNONYMS: Dict[str, str] = {
    "flat": "apartment",
    "flats": "apartment",
    "apt": "apartment",
    "apartments": "apartment",
    "1b": "apartment",
    "1 bed": "apartment",
    "en-suite": "ensuite",
    "en suite": "ensuite",
    "en_suite": "ensuite",
    "non ensuite": "non-ensuite",
    "non-en-suite": "non-ensuite",
    "non_ensuite": "non-ensuite",
    "shared room": "shared-room",
    "shared_room": "shared-room",
    "semi detached": "semi-detached",
    "semi_detached": "semi-detached",
    "semidetached": "semi-detached",
    "semi-detached house": "semi-detached",
    "detached house": "detached",
    "town house": "townhouse",
    "town-house": "townhouse",
    "terrace": "terraced",
    "terraced house": "terraced",
    "bungalow house": "bungalow",
    "cottage house": "cottage",
    "penthouse apartment": "penthouse",
    "condominium": "condo",
    "studio flat": "studio",
    "studio apartment": "studio",
    "plot": "land",
    "land plot": "land",
    "building plot": "land",
    "commercial office": "office",
    "retail unit": "retail",
    "shop unit": "shop",
    "warehouse unit": "warehouse",
    "industrial unit": "industrial",
}

NUMBER_WORDS: Dict[str, int] = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
}

DATE_FORMATS = [
    "%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y", "%Y/%m/%d",
    "%d %B %Y", "%d %b %Y", "%B %d, %Y", "%b %d, %Y",
]

POSTCODE_DISTRICT = re.compile(r"\b([A-Za-z]{1,2}\d{1,2}[A-Za-z]?)\b")


def _is_blank_input(raw_val: Any) -> bool:
    return raw_val is None or (isinstance(raw_val, str) and raw_val.strip() == "")


def standardise_property_id(value: Any) -> Optional[str]:
    if _is_blank_input(value):
        return None
    return re.sub(r"\s+", "_", str(value).strip()).upper()


def standardise_property_type(value: Any) -> Optional[str]:
    if _is_blank_input(value):
        return None
    normalised_str = re.sub(r"\s+", " ", str(value).strip().lower())
    return PROPERTY_TYPE_SYNONYMS.get(normalised_str, normalised_str.replace(" ", "-"))


def standardise_location(value: Any) -> Optional[str]:
    if _is_blank_input(value):
        return None
    word_tokens = re.sub(r"\s+", " ", str(value).strip()).split(" ")
    title_cased = " ".join(
        "-".join(seg[:1].upper() + seg[1:].lower() for seg in token.split("-"))
        for token in word_tokens
    )
    # Keep UK outward postcodes (e.g. LE1, WC1) in uppercase after title-casing
    return POSTCODE_DISTRICT.sub(lambda hit: hit.group(1).upper(), title_cased)


def _strict_price_formatter(raw_val: Any) -> float:
    if raw_val is None or isinstance(raw_val, bool) or not isinstance(raw_val, (int, float, str)):
        raise FieldParseError("price", raw_val, "unsupported price value")
    if isinstance(raw_val, (int, float)):
        return round(parse_decimal_strict(raw_val, "price"), 2)

    price_token = raw_val.strip().lower()
    price_token = re.sub(r"^(?:gbp|usd|eur)\s*", "", price_token)
    price_token = re.sub(r"[£$€,\s]", "", price_token)
    price_token = re.sub(
        r"(?:per(?:week|month|wk|mo)|p/?w|pw|pcm|p\.c\.m\.|p\.w\.|/w|/wk|/week|/m|/mo|/month)$",
        "",
        price_token,
    )
    unit_multiplier = 1.0
    if price_token.endswith("k"):
        unit_multiplier, price_token = 1_000.0, price_token[:-1]
    elif price_token.endswith("m"):
        unit_multiplier, price_token = 1_000_000.0, price_token[:-1]

    if not DECIMAL_TOKEN_RE.fullmatch(price_token):
        raise FieldParseError("price", raw_val, "malformed price string")
    return round(parse_decimal_strict(price_token, "price") * unit_multiplier, 2)


def standardise_price(value: Any) -> Optional[float]:
    return try_parse(_strict_price_formatter, value)


def _strict_area_formatter(raw_val: Any) -> float:
    if raw_val is None or isinstance(raw_val, bool) or not isinstance(raw_val, (int, float, str)):
        raise FieldParseError("area_sqm", raw_val, "unsupported area value")
    if isinstance(raw_val, (int, float)):
        area_float = parse_decimal_strict(raw_val, "area_sqm")
    else:
        area_token = raw_val.strip().lower().replace(",", "")
        if not area_token:
            raise FieldParseError("area_sqm", raw_val, "blank area")
        unit_ratio = 1.0
        if re.search(r"(?:sq\.?\s*ft\.?|sqft|ft2|ft²)$", area_token):
            unit_ratio = _SQFT_TO_SQM_RATIO
            area_token = re.sub(r"\s*(?:sq\.?\s*ft\.?|sqft|ft2|ft²)$", "", area_token).strip()
        else:
            area_token = re.sub(r"\s*(?:sq\.?\s*m\.?|sqm|m2|m²)$", "", area_token).strip()
        if not DECIMAL_TOKEN_RE.fullmatch(area_token):
            raise FieldParseError("area_sqm", raw_val, "malformed area token")
        area_float = parse_decimal_strict(area_token, "area_sqm") * unit_ratio

    if area_float <= 0:
        raise FieldParseError("area_sqm", raw_val, "area must be positive")
    return round(area_float, 2)


def standardise_area(value: Any) -> Optional[float]:
    return try_parse(_strict_area_formatter, value)


def standardise_room_count(value: Any, field: str = "bedrooms") -> Optional[float]:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        room_float = try_parse(parse_decimal_strict, value, field)
        if room_float is None:
            return None
    else:
        room_token = str(value).strip().lower()
        leading_digits = re.match(r"^(\d+(?:\.\d+)?)", room_token)
        if room_token == "studio":
            room_float = 0.0
        elif leading_digits:
            room_float = float(leading_digits.group(1))
        else:
            lead_word = room_token.split(" ")[0] if room_token else ""
            if lead_word not in NUMBER_WORDS:
                return None
            room_float = float(NUMBER_WORDS[lead_word])
    if field == "bedrooms":
        return int(room_float) if room_float.is_integer() else None
    return room_float


def standardise_url(value: Any) -> Optional[str]:
    if _is_blank_input(value):
        return None
    url_str = str(value).strip()
    if not re.match(r"^[A-Za-z][A-Za-z0-9+.\-]*://", url_str):
        url_str = "https://" + url_str
    try:
        url_components = urlsplit(url_str)
    except ValueError:
        return None
    if not url_components.netloc:
        return None
    return urlunsplit((
        url_components.scheme.lower(),
        url_components.netloc.lower(),
        url_components.path.rstrip("/"),
        url_components.query,
        "",
    ))


def _match_date_pattern(date_str: str, date_pattern: str) -> Optional[str]:
    try:
        return datetime.strptime(date_str, date_pattern).strftime("%Y-%m-%d")
    except ValueError:
        return None


def standardise_date(value: Any) -> Optional[str]:
    if _is_blank_input(value):
        return None
    date_str = re.sub(r"\s+", " ", str(value).strip())
    if not re.search(r"\d", date_str):
        return None
    for date_pattern in DATE_FORMATS:
        iso_date = _match_date_pattern(date_str, date_pattern)
        if iso_date is not None:
            return iso_date
    return None


FIELD_STANDARDISERS = {
    "property_id": standardise_property_id,
    "property_type": standardise_property_type,
    "location": standardise_location,
    "price": standardise_price,
    "bedrooms": lambda raw_v: standardise_room_count(raw_v, "bedrooms"),
    "bathrooms": lambda raw_v: standardise_room_count(raw_v, "bathrooms"),
    "listing_url": standardise_url,
    "area_sqm": standardise_area,
    "floor_area": standardise_area,
    "listing_date": standardise_date,
    "updated_date": standardise_date,
}


def standardise_record(record: Dict[str, Any]) -> Tuple[Dict[str, Any], List[str]]:
    if not isinstance(record, dict):
        return {}, ["record must be a dictionary"]
    # Leave unparseable fields untouched so downstream validation/cleaning can flag them
    formatted_copy = copy.deepcopy(record)
    conversion_notes: List[str] = []
    for col_name, formatter in FIELD_STANDARDISERS.items():
        if col_name not in formatted_copy or _is_blank_input(formatted_copy[col_name]):
            continue
        converted_val = formatter(formatted_copy[col_name])
        if converted_val is None:
            conversion_notes.append(f"{col_name}: could not standardise {formatted_copy[col_name]!r}")
        else:
            formatted_copy[col_name] = converted_val
    return formatted_copy, conversion_notes


def standardise_records(
    records: List[Dict[str, Any]],
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    formatted_batch: List[Dict[str, Any]] = []
    problem_rows: List[Dict[str, Any]] = []
    for row_idx, raw_row in enumerate(records):
        formatted_copy, conversion_notes = standardise_record(raw_row)
        formatted_batch.append(formatted_copy)
        if conversion_notes:
            problem_rows.append({
                "index": row_idx,
                "property_id": formatted_copy.get("property_id"),
                "issues": conversion_notes,
            })
    return formatted_batch, problem_rows


def identify_format_differences(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    diff_entries: List[Dict[str, Any]] = []
    for row_idx, raw_row in enumerate(records):
        if not isinstance(raw_row, dict):
            continue
        formatted_copy, _ = standardise_record(raw_row)
        changed_fields: Dict[str, Tuple[Any, Any]] = {}
        for col_name in FIELD_STANDARDISERS:
            if col_name in raw_row and not _is_blank_input(raw_row[col_name]):
                original_val = raw_row[col_name]
                converted_val = formatted_copy.get(col_name)
                if original_val != converted_val:
                    changed_fields[col_name] = (original_val, converted_val)
        if changed_fields:
            diff_entries.append({
                "index": row_idx,
                "property_id": formatted_copy.get("property_id") or raw_row.get("property_id"),
                "differences": changed_fields,
            })
    return diff_entries


def store_standardised_records(
    records: List[Dict[str, Any]],
    output_path: Optional[str] = None,
) -> str:
    destination_csv = output_path or DEFAULT_STANDARDISED_FILE
    return save_properties(records, destination_csv)


def generate_standardisation_report(records: List[Dict[str, Any]]) -> str:
    formatted_batch, problem_rows = standardise_records(records)
    reformatted_total = sum(
        1 for prior_row, post_row in zip(records, formatted_batch) if prior_row != post_row
    )
    report_lines = [
        "=" * 60,
        "DATA FORMAT STANDARDISATION REPORT (User Story 5)",
        "=" * 60,
        f"Total records          : {len(records)}",
        f"Records reformatted    : {reformatted_total}",
        f"Records with issues    : {len(problem_rows)}",
    ]
    if problem_rows:
        report_lines.append("-" * 60)
        for prob in problem_rows:
            report_lines.append(f"Row {prob['index'] + 1} ({prob['property_id'] or 'NO ID'}):")
            report_lines.extend(f"    - {note}" for note in prob["issues"])
    report_lines.append("=" * 60)
    return "\n".join(report_lines)
