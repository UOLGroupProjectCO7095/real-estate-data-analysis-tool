"""
User Story 5: Data Format Standardisation.

Converts property values coming from different sources into one consistent
format (IDs, types, locations, prices, room counts, URLs and dates).
"""

import copy
import math
import os
import re
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urlsplit, urlunsplit

from .common import DATA_DIR, save_properties

DEFAULT_STANDARDISED_FILE = os.path.join(DATA_DIR, "standardised_properties.csv")
SQFT_TO_SQM = 0.09290304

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

DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y", "%Y/%m/%d",
                "%d %B %Y", "%d %b %Y", "%B %d, %Y", "%b %d, %Y"]

POSTCODE_DISTRICT = re.compile(r"\b([A-Za-z]{1,2}\d{1,2}[A-Za-z]?)\b")


def _blank(value: Any) -> bool:
    return value is None or (isinstance(value, str) and value.strip() == "")


# --------------------------------------------------------------------------- AC1
def standardise_property_id(value: Any) -> Optional[str]:
    if _blank(value):
        return None
    return re.sub(r"\s+", "_", str(value).strip()).upper()


# --------------------------------------------------------------------------- AC2
def standardise_property_type(value: Any) -> Optional[str]:
    if _blank(value):
        return None
    text = re.sub(r"\s+", " ", str(value).strip().lower())
    return PROPERTY_TYPE_SYNONYMS.get(text, text.replace(" ", "-"))


# --------------------------------------------------------------------------- AC3
def standardise_location(value: Any) -> Optional[str]:
    if _blank(value):
        return None
    words = re.sub(r"\s+", " ", str(value).strip()).split(" ")
    titled = " ".join("-".join(p[:1].upper() + p[1:].lower() for p in w.split("-")) for w in words)
    return POSTCODE_DISTRICT.sub(lambda m: m.group(1).upper(), titled)


# --------------------------------------------------------------------------- AC4
def standardise_price(value: Any) -> Optional[float]:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        num = float(value)
        return round(num, 2) if math.isfinite(num) else None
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
        return round(num, 2) if math.isfinite(num) else None
    except ValueError:
        return None


def standardise_area(value: Any) -> Optional[float]:
    """Standardise floor-area measurements (area_sqm / floor_area) into positive square metres."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        num = float(value)
        return round(num, 2) if math.isfinite(num) and num > 0 else None
    text = str(value).strip().lower().replace(",", "")
    if not text:
        return None
    multiplier = 1.0
    if re.search(r"(?:sq\.?\s*ft\.?|sqft|ft2|ft²)$", text):
        multiplier = SQFT_TO_SQM
        text = re.sub(r"\s*(?:sq\.?\s*ft\.?|sqft|ft2|ft²)$", "", text)
    else:
        text = re.sub(r"\s*(?:sq\.?\s*m\.?|sqm|m2|m²)$", "", text)
    try:
        num = float(text.strip()) * multiplier
        return round(num, 2) if math.isfinite(num) and num > 0 else None
    except ValueError:
        return None


# --------------------------------------------------------------------------- AC5
def standardise_room_count(value: Any, field: str = "bedrooms") -> Optional[float]:
    """Return int for bedrooms, float for bathrooms, or None if not understood."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        number = float(value)
    else:
        text = str(value).strip().lower()
        match = re.match(r"^(\d+(?:\.\d+)?)", text)
        if text == "studio":
            number = 0.0
        elif match:
            number = float(match.group(1))
        else:
            first = text.split(" ")[0] if text else ""
            if first not in NUMBER_WORDS:
                return None
            number = float(NUMBER_WORDS[first])
    if field == "bedrooms":
        return int(number) if number.is_integer() else None
    return number


# --------------------------------------------------------------------------- AC6
def standardise_url(value: Any) -> Optional[str]:
    if _blank(value):
        return None
    text = str(value).strip()
    if not re.match(r"^[A-Za-z][A-Za-z0-9+.\-]*://", text):
        text = "https://" + text
    parts = urlsplit(text)
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/"), parts.query, ""))


# --------------------------------------------------------------------------- AC7
def standardise_date(value: Any) -> Optional[str]:
    if _blank(value):
        return None
    text = re.sub(r"\s+", " ", str(value).strip())
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None


# --------------------------------------------------------------------------- AC8
FIELD_STANDARDISERS = {
    "property_id": standardise_property_id,
    "property_type": standardise_property_type,
    "location": standardise_location,
    "price": standardise_price,
    "bedrooms": lambda v: standardise_room_count(v, "bedrooms"),
    "bathrooms": lambda v: standardise_room_count(v, "bathrooms"),
    "listing_url": standardise_url,
    "area_sqm": standardise_area,
    "floor_area": standardise_area,
    "listing_date": standardise_date,
    "updated_date": standardise_date,
}


def standardise_record(record: Dict[str, Any]) -> Tuple[Dict[str, Any], List[str]]:
    """Return (standardised_copy, issues). Unparseable values are kept unchanged."""
    result = copy.deepcopy(record)
    issues: List[str] = []
    for field, func in FIELD_STANDARDISERS.items():
        if field not in result or _blank(result[field]):
            continue
        new = func(result[field])
        if new is None:
            issues.append(f"{field}: could not standardise {result[field]!r}")
        else:
            result[field] = new
    return result, issues


def standardise_records(records: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Returns (standardised_records, issues); issue = {index, property_id, issues}."""
    output: List[Dict[str, Any]] = []
    problems: List[Dict[str, Any]] = []
    for index, record in enumerate(records):
        standardised, issues = standardise_record(record)
        output.append(standardised)
        if issues:
            problems.append({"index": index, "property_id": standardised.get("property_id"), "issues": issues})
    return output, problems


def identify_format_differences(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """AC1: Identify fields in property records that use non-standard formats.

    Returns a list of {index, property_id, differences: {field: (raw, standard)}}.
    """
    findings: List[Dict[str, Any]] = []
    for index, record in enumerate(records):
        standardised, _ = standardise_record(record)
        diffs: Dict[str, Tuple[Any, Any]] = {}
        for field in FIELD_STANDARDISERS:
            if field in record and not _blank(record[field]):
                raw = record[field]
                std = standardised.get(field)
                if raw != std:
                    diffs[field] = (raw, std)
        if diffs:
            findings.append({
                "index": index,
                "property_id": standardised.get("property_id") or record.get("property_id"),
                "differences": diffs,
            })
    return findings


def store_standardised_records(
    records: List[Dict[str, Any]],
    output_path: Optional[str] = None,
) -> str:
    """AC4: Store standardised property records to a CSV file and return the path."""
    target = output_path or DEFAULT_STANDARDISED_FILE
    return save_properties(records, target)


def generate_standardisation_report(records: List[Dict[str, Any]]) -> str:
    standardised, problems = standardise_records(records)
    changed = sum(1 for before, after in zip(records, standardised) if before != after)
    lines = [
        "=" * 60,
        "DATA FORMAT STANDARDISATION REPORT (User Story 5)",
        "=" * 60,
        f"Total records          : {len(records)}",
        f"Records reformatted    : {changed}",
        f"Records with issues    : {len(problems)}",
    ]
    if problems:
        lines.append("-" * 60)
        for p in problems:
            lines.append(f"Row {p['index'] + 1} ({p['property_id'] or 'NO ID'}):")
            lines.extend(f"    - {issue}" for issue in p["issues"])
    lines.append("=" * 60)
    return "\n".join(lines)
