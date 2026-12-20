"""
User Story 8: Property Location Standardisation.

Acceptance Criteria:
1. The system should retrieve property location information from collected property records.
2. The system should standardise city and town names.
3. The system should standardise postcode formats.
4. The system should standardise property address information.
5. The system should identify incomplete or inconsistent location information.
6. The system should display the standardised property location information.
"""

import copy
import re
from typing import Any, Dict, List, Optional

from .common import MISSING_TOKENS

CITY_ALIASES: Dict[str, str] = {
    "ldn": "London",
    "london": "London",
    "greater london": "London",
    "mcr": "Manchester",
    "manchester": "Manchester",
    "bham": "Birmingham",
    "b'ham": "Birmingham",
    "birmingham": "Birmingham",
    "leics": "Leicester",
    "leicester": "Leicester",
    "notts": "Nottingham",
    "nottingham": "Nottingham",
    "newcastle": "Newcastle upon Tyne",
    "newcastle upon tyne": "Newcastle upon Tyne",
    "newcastle-upon-tyne": "Newcastle upon Tyne",
    "edinburgh": "Edinburgh",
    "glasgow": "Glasgow",
    "cardiff": "Cardiff",
    "bristol": "Bristol",
    "leeds": "Leeds",
    "liverpool": "Liverpool",
    "sheffield": "Sheffield",
    "coventry": "Coventry",
    "derby": "Derby",
    "oxford": "Oxford",
    "york": "York",
    "surrey": "Surrey",
    "cambridge": "Cambridge",
    "brighton": "Brighton",
}

KNOWN_CITIES = set(CITY_ALIASES.values())

# Expected outward postcode prefix letters for major UK cities
CITY_POSTCODE_PREFIXES: Dict[str, tuple] = {
    "Leicester": ("LE",),
    "Manchester": ("M",),
    "Birmingham": ("B",),
    "Leeds": ("LS",),
    "Sheffield": ("S",),
    "Nottingham": ("NG",),
    "Coventry": ("CV",),
    "Derby": ("DE",),
    "Oxford": ("OX",),
    "York": ("YO",),
    "Bristol": ("BS",),
    "Liverpool": ("L",),
    "Edinburgh": ("EH",),
    "Glasgow": ("G",),
    "Cardiff": ("CF",),
    "Newcastle upon Tyne": ("NE",),
    "Cambridge": ("CB",),
    "Brighton": ("BN",),
    "London": ("E", "EC", "N", "NW", "SE", "SW", "W", "WC"),
}

ADDRESS_ABBREVIATIONS: Dict[str, str] = {
    "st": "Street",
    "st.": "Street",
    "rd": "Road",
    "rd.": "Road",
    "ave": "Avenue",
    "ave.": "Avenue",
    "av": "Avenue",
    "ln": "Lane",
    "ln.": "Lane",
    "dr": "Drive",
    "dr.": "Drive",
    "ct": "Court",
    "ct.": "Court",
    "sq": "Square",
    "sq.": "Square",
    "blvd": "Boulevard",
    "blvd.": "Boulevard",
    "pl": "Place",
    "pl.": "Place",
    "pk": "Park",
    "cl": "Close",
    "cres": "Crescent",
    "apt": "Apartment",
    "flt": "Flat",
}

LOWERCASE_CONNECTORS = {"upon", "on", "under", "in", "by", "of", "the", "and"}

# Full UK postcode (with or without space): e.g. LE1 7RH, SW1A 1AA, M1 1AE
FULL_POSTCODE_RE = re.compile(
    r"^([A-Za-z]{1,2}\d[A-Za-z\d]?)\s*(\d[A-Za-z]{2})$"
)
# Outward UK postcode district: e.g. LE1, WC1A, S10, M13
OUTWARD_POSTCODE_RE = re.compile(
    r"^([A-Za-z]{1,2}\d{1,2}[A-Za-z]?)$"
)
# Search patterns inside free-form location strings
EMBEDDED_FULL_POSTCODE_RE = re.compile(
    r"\b([A-Za-z]{1,2}\d[A-Za-z\d]?)\s*(\d[A-Za-z]{2})\b"
)
EMBEDDED_OUTWARD_POSTCODE_RE = re.compile(
    r"\b([A-Za-z]{1,2}\d{1,2}[A-Za-z]?)\b"
)


def _is_missing_text(value: Any) -> bool:
    if value is None or not isinstance(value, str):
        return value is None or not isinstance(value, (str, int, float))
    return value.strip().lower() in MISSING_TOKENS


# --------------------------------------------------------------------------- AC1
def retrieve_property_locations(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Retrieve location fields (location, address, city, postcode) from collected records."""
    locations: List[Dict[str, Any]] = []
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            locations.append({
                "index": index,
                "property_id": None,
                "raw_location": None,
                "raw_address": None,
                "raw_city": None,
                "raw_postcode": None,
            })
            continue
        locations.append({
            "index": index,
            "property_id": record.get("property_id") or None,
            "raw_location": record.get("location"),
            "raw_address": record.get("address"),
            "raw_city": record.get("city"),
            "raw_postcode": record.get("postcode"),
        })
    return locations


# --------------------------------------------------------------------------- AC2
def standardise_city_or_town(value: Any) -> Optional[str]:
    """Standardise city and town names using canonical aliases and title casing."""
    if value is None or not isinstance(value, str):
        return None
    cleaned = re.sub(r"[^\w\s'\-]", " ", value)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if not cleaned or cleaned.lower() in MISSING_TOKENS or not re.search(r"[A-Za-z]", cleaned):
        return None

    alias = CITY_ALIASES.get(cleaned.lower())
    if alias:
        return alias

    words = cleaned.split(" ")
    formatted_words: List[str] = []
    for idx, word in enumerate(words):
        lw = word.lower()
        if idx > 0 and lw in LOWERCASE_CONNECTORS:
            formatted_words.append(lw)
        else:
            formatted_words.append(
                "-".join(part[:1].upper() + part[1:].lower() for part in word.split("-"))
            )
    result = " ".join(formatted_words)
    return CITY_ALIASES.get(result.lower(), result)


# --------------------------------------------------------------------------- AC3
def standardise_postcode(value: Any) -> Optional[str]:
    """Standardise full UK postcodes ('le17rh' -> 'LE1 7RH') or districts ('le1' -> 'LE1')."""
    if value is None or not isinstance(value, str):
        return None
    cleaned = re.sub(r"[^A-Za-z0-9\s]", "", value).strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    if not cleaned or cleaned.lower() in MISSING_TOKENS:
        return None

    full_match = FULL_POSTCODE_RE.match(cleaned)
    if full_match:
        return f"{full_match.group(1).upper()} {full_match.group(2).upper()}"

    outward_match = OUTWARD_POSTCODE_RE.match(cleaned)
    if outward_match:
        return outward_match.group(1).upper()

    return None


# --------------------------------------------------------------------------- AC4
def standardise_address(value: Any) -> Optional[str]:
    """Standardise street address text (spacing, casing, and street abbreviations)."""
    if value is None or not isinstance(value, str):
        return None
    cleaned = re.sub(r"\s+", " ", value).strip(" ,")
    if not cleaned or cleaned.lower() in MISSING_TOKENS or not re.search(r"[A-Za-z]", cleaned):
        return None

    segments: List[str] = []
    for part in cleaned.split(","):
        tokens = [t for t in part.strip().split(" ") if t]
        std_tokens: List[str] = []
        for token in tokens:
            low = token.lower()
            if low in ADDRESS_ABBREVIATIONS:
                std_tokens.append(ADDRESS_ABBREVIATIONS[low])
            elif re.match(r"^\d+[A-Za-z]$", token):
                std_tokens.append(token[:-1] + token[-1].upper())
            else:
                std_tokens.append(
                    "-".join(p[:1].upper() + p[1:].lower() for p in token.split("-"))
                )
        if std_tokens:
            segments.append(" ".join(std_tokens))
    return ", ".join(segments) if segments else None


def _extract_components(record: Dict[str, Any]) -> Dict[str, Optional[str]]:
    """Extract and standardise address, city, and postcode from a property record."""
    raw_loc = str(record.get("location") or "").strip()
    raw_addr = record.get("address") if record.get("address") not in (None, "") else record.get("area")
    raw_city = record.get("city")
    raw_pc = record.get("postcode")

    std_pc = standardise_postcode(raw_pc) if isinstance(raw_pc, str) else None
    remaining_loc = raw_loc

    if not std_pc and raw_loc:
        # Remove parentheses around postcodes like 'Leicester City Centre (LE1)'
        unwrapped = re.sub(r"[()]", " ", raw_loc)
        full_m = EMBEDDED_FULL_POSTCODE_RE.search(unwrapped)
        if full_m:
            std_pc = f"{full_m.group(1).upper()} {full_m.group(2).upper()}"
            remaining_loc = (unwrapped[:full_m.start()] + " " + unwrapped[full_m.end():]).strip(" ,")
        else:
            out_m = EMBEDDED_OUTWARD_POSTCODE_RE.search(unwrapped)
            if out_m:
                std_pc = out_m.group(1).upper()
                remaining_loc = (unwrapped[:out_m.start()] + " " + unwrapped[out_m.end():]).strip(" ,")
            else:
                remaining_loc = unwrapped.strip(" ,")

    std_addr = standardise_address(raw_addr) if isinstance(raw_addr, str) else None
    std_city = standardise_city_or_town(raw_city) if isinstance(raw_city, str) else None

    if remaining_loc and remaining_loc.lower() not in MISSING_TOKENS:
        parts = [p.strip() for p in remaining_loc.split(",") if p.strip()]
        if len(parts) >= 2:
            if not std_addr:
                std_addr = standardise_address(", ".join(parts[:-1]))
            if not std_city:
                std_city = standardise_city_or_town(parts[-1])
        elif len(parts) == 1:
            part = parts[0]
            # Check if single part contains a street number or street suffix -> address, else city/area
            has_street_indicator = bool(re.search(r"\d", part)) or any(
                tok.lower().rstrip(".") in ADDRESS_ABBREVIATIONS for tok in part.split()
            )
            if has_street_indicator and not std_addr:
                std_addr = standardise_address(part)
            elif not std_city:
                # Match leading known city when followed by sub-area (e.g. 'London Central', 'Leicester City Centre')
                words = part.split()
                first_word_city = CITY_ALIASES.get(words[0].lower()) if words else None
                if first_word_city and len(words) > 1 and part.lower() not in CITY_ALIASES:
                    std_city = first_word_city
                    if not std_addr:
                        std_addr = standardise_address(" ".join(words[1:]))
                else:
                    std_city = standardise_city_or_town(part)

    composed_parts = [p for p in (std_addr, std_city, std_pc) if p]
    std_location = ", ".join(composed_parts[:2]) if std_addr and std_city else (
        " ".join(p for p in (std_city or std_addr, std_pc) if p) or None
    )
    if std_addr and std_city and std_pc:
        std_location = f"{std_addr}, {std_city} {std_pc}"

    return {
        "standardised_address": std_addr,
        "standardised_city": std_city,
        "standardised_postcode": std_pc,
        "standardised_location": std_location,
    }


def standardise_location_record(record: Dict[str, Any]) -> Dict[str, Any]:
    """Return a non-mutated copy of record with standardised address, city, postcode, and location."""
    result = copy.deepcopy(record)
    components = _extract_components(record)
    result.update(components)
    if components["standardised_location"]:
        result["location"] = components["standardised_location"]
    return result


def standardise_location_records(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Standardise location information across a list of property records."""
    return [standardise_location_record(r) for r in records if isinstance(r, dict)]


# --------------------------------------------------------------------------- AC5
def _postcode_letters(postcode: str) -> str:
    match = re.match(r"^([A-Z]{1,2})\d", postcode)
    return match.group(1) if match else ""


def identify_incomplete_or_inconsistent_locations(
    records: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """Identify records with missing, incomplete, or inconsistent location data."""
    flagged: List[Dict[str, Any]] = []
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            flagged.append({
                "index": index,
                "property_id": None,
                "raw_location": None,
                "issues": ["record must be a dictionary"],
            })
            continue

        issues: List[str] = []
        raw_loc = record.get("location")
        raw_city = record.get("city")
        raw_pc = record.get("postcode")
        raw_addr = record.get("address") if record.get("address") not in (None, "") else record.get("area")

        has_any_input = any(
            isinstance(v, str) and v.strip() and v.strip().lower() not in MISSING_TOKENS
            for v in (raw_loc, raw_city, raw_pc, raw_addr)
        )
        if not has_any_input:
            issues.append("missing location information")
        else:
            if isinstance(raw_loc, str) and raw_loc.strip() and not re.search(r"[A-Za-z]", raw_loc):
                issues.append(f"location contains no letters ({raw_loc!r})")

            if isinstance(raw_pc, str) and raw_pc.strip() and raw_pc.strip().lower() not in MISSING_TOKENS:
                if standardise_postcode(raw_pc) is None:
                    issues.append(f"invalid postcode format ({raw_pc!r})")

            components = _extract_components(record)
            city = components["standardised_city"]
            postcode = components["standardised_postcode"]

            if not city:
                issues.append("incomplete location: missing city or town")

            if city and postcode and city in CITY_POSTCODE_PREFIXES:
                prefix = _postcode_letters(postcode)
                if prefix and prefix not in CITY_POSTCODE_PREFIXES[city]:
                    issues.append(
                        f"inconsistent city and postcode ({city} vs {postcode})"
                    )

        if issues:
            flagged.append({
                "index": index,
                "property_id": record.get("property_id") or None,
                "raw_location": raw_loc,
                "issues": issues,
            })
    return flagged


# --------------------------------------------------------------------------- AC6
def display_standardised_locations(records: List[Dict[str, Any]]) -> str:
    """Format standardised property location details into a readable display table."""
    standardised = standardise_location_records(records)
    lines = [
        f"{'ID':<20} | {'City/Town':<20} | {'Postcode':<10} | {'Standardised Location'}",
        "-" * 85,
    ]
    for rec in standardised:
        pid = str(rec.get("property_id") or "NO ID")[:19]
        city = str(rec.get("standardised_city") or "-")[:19]
        pc = str(rec.get("standardised_postcode") or "-")[:9]
        loc = str(rec.get("standardised_location") or "INCOMPLETE")
        lines.append(f"{pid:<20} | {city:<20} | {pc:<10} | {loc}")
    return "\n".join(lines)


def generate_location_standardisation_report(records: List[Dict[str, Any]]) -> str:
    """Generate a full report displaying standardised locations and flagged location issues."""
    issues = identify_incomplete_or_inconsistent_locations(records)
    table = display_standardised_locations(records)
    lines = [
        "=" * 85,
        "PROPERTY LOCATION STANDARDISATION REPORT (User Story 8)",
        "=" * 85,
        f"Total records evaluated        : {len(records)}",
        f"Incomplete/inconsistent rows   : {len(issues)}",
        "-" * 85,
        table,
    ]
    if issues:
        lines.append("-" * 85)
        lines.append("Flagged location issues:")
        for item in issues:
            lines.append(
                f"    Row {item['index'] + 1} ({item['property_id'] or 'NO ID'}): "
                + "; ".join(item["issues"])
            )
    lines.append("=" * 85)
    return "\n".join(lines)
