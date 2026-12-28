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

FULL_POSTCODE_RE = re.compile(r"^([A-Za-z]{1,2}\d[A-Za-z\d]?)\s*(\d[A-Za-z]{2})$")
OUTWARD_POSTCODE_RE = re.compile(r"^([A-Za-z]{1,2}\d{1,2}[A-Za-z]?)$")
EMBEDDED_FULL_POSTCODE_RE = re.compile(r"\b([A-Za-z]{1,2}\d[A-Za-z\d]?)\s*(\d[A-Za-z]{2})\b")
EMBEDDED_OUTWARD_POSTCODE_RE = re.compile(r"\b([A-Za-z]{1,2}\d{1,2}[A-Za-z]?)\b")


def retrieve_property_locations(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    extracted_rows: List[Dict[str, Any]] = []
    for row_idx, property_row in enumerate(records):
        if not isinstance(property_row, dict):
            extracted_rows.append({
                "index": row_idx,
                "property_id": None,
                "raw_location": None,
                "raw_address": None,
                "raw_city": None,
                "raw_postcode": None,
            })
            continue
        extracted_rows.append({
            "index": row_idx,
            "property_id": property_row.get("property_id") or None,
            "raw_location": property_row.get("location"),
            "raw_address": property_row.get("address"),
            "raw_city": property_row.get("city"),
            "raw_postcode": property_row.get("postcode"),
        })
    return extracted_rows


def standardise_city_or_town(value: Any) -> Optional[str]:
    if value is None or not isinstance(value, str):
        return None
    sanitised_name = re.sub(r"[^\w\s'\-]", " ", value)
    sanitised_name = re.sub(r"\s+", " ", sanitised_name).strip()
    if not sanitised_name or sanitised_name.lower() in MISSING_TOKENS or not re.search(r"[A-Za-z]", sanitised_name):
        return None

    direct_alias = CITY_ALIASES.get(sanitised_name.lower())
    if direct_alias:
        return direct_alias

    # Keep connectors like 'upon' lowercase inside multi-word UK place names
    name_tokens = sanitised_name.split(" ")
    cased_tokens: List[str] = []
    for word_pos, word_str in enumerate(name_tokens):
        lower_word = word_str.lower()
        if word_pos > 0 and lower_word in LOWERCASE_CONNECTORS:
            cased_tokens.append(lower_word)
        else:
            cased_tokens.append(
                "-".join(sub[:1].upper() + sub[1:].lower() for sub in word_str.split("-"))
            )
    joined_city = " ".join(cased_tokens)
    return CITY_ALIASES.get(joined_city.lower(), joined_city)


def standardise_postcode(value: Any) -> Optional[str]:
    if value is None or not isinstance(value, str):
        return None
    alnum_code = re.sub(r"[^A-Za-z0-9\s]", "", value).strip()
    alnum_code = re.sub(r"\s+", " ", alnum_code)
    if not alnum_code or alnum_code.lower() in MISSING_TOKENS:
        return None

    full_hit = FULL_POSTCODE_RE.match(alnum_code)
    if full_hit:
        return f"{full_hit.group(1).upper()} {full_hit.group(2).upper()}"

    district_hit = OUTWARD_POSTCODE_RE.match(alnum_code)
    if district_hit:
        return district_hit.group(1).upper()

    return None


def standardise_address(value: Any) -> Optional[str]:
    if value is None or not isinstance(value, str):
        return None
    trimmed_addr = re.sub(r"\s+", " ", value).strip(" ,")
    if not trimmed_addr or trimmed_addr.lower() in MISSING_TOKENS or not re.search(r"[A-Za-z]", trimmed_addr):
        return None

    formatted_clauses: List[str] = []
    for clause in trimmed_addr.split(","):
        clause_words = [tok for tok in clause.strip().split(" ") if tok]
        expanded_words: List[str] = []
        for word_tok in clause_words:
            lowered_tok = word_tok.lower()
            if lowered_tok in ADDRESS_ABBREVIATIONS:
                expanded_words.append(ADDRESS_ABBREVIATIONS[lowered_tok])
            elif re.match(r"^\d+[A-Za-z]$", word_tok):
                expanded_words.append(word_tok[:-1] + word_tok[-1].upper())
            else:
                expanded_words.append(
                    "-".join(sub[:1].upper() + sub[1:].lower() for sub in word_tok.split("-"))
                )
        if expanded_words:
            formatted_clauses.append(" ".join(expanded_words))
    return ", ".join(formatted_clauses) if formatted_clauses else None


def _parse_location_parts(property_row: Dict[str, Any]) -> Dict[str, Optional[str]]:
    """Split a raw location or extracted columns into address/area, city, and postcode."""
    loc_text = str(property_row.get("location") or "").strip()
    addr_input = (
        property_row.get("address")
        if property_row.get("address") not in (None, "")
        else property_row.get("area")
    )
    city_input = property_row.get("city")
    postcode_input = property_row.get("postcode")

    norm_postcode = standardise_postcode(postcode_input) if isinstance(postcode_input, str) else None
    residual_loc = loc_text

    if not norm_postcode and loc_text:
        unbracketed = re.sub(r"[()]", " ", loc_text)
        full_hit = EMBEDDED_FULL_POSTCODE_RE.search(unbracketed)
        if full_hit:
            norm_postcode = f"{full_hit.group(1).upper()} {full_hit.group(2).upper()}"
            residual_loc = (unbracketed[:full_hit.start()] + " " + unbracketed[full_hit.end():]).strip(" ,")
        else:
            out_hit = EMBEDDED_OUTWARD_POSTCODE_RE.search(unbracketed)
            if out_hit:
                norm_postcode = out_hit.group(1).upper()
                residual_loc = (unbracketed[:out_hit.start()] + " " + unbracketed[out_hit.end():]).strip(" ,")
            else:
                residual_loc = unbracketed.strip(" ,")

    norm_address = standardise_address(addr_input) if isinstance(addr_input, str) else None
    norm_city = standardise_city_or_town(city_input) if isinstance(city_input, str) else None

    if residual_loc and residual_loc.lower() not in MISSING_TOKENS:
        comma_chunks = [chunk.strip() for chunk in residual_loc.split(",") if chunk.strip()]
        if len(comma_chunks) >= 2:
            if not norm_address:
                norm_address = standardise_address(", ".join(comma_chunks[:-1]))
            if not norm_city:
                norm_city = standardise_city_or_town(comma_chunks[-1])
        elif len(comma_chunks) == 1:
            single_chunk = comma_chunks[0]
            looks_like_street = bool(re.search(r"\d", single_chunk)) or any(
                tok.lower().rstrip(".") in ADDRESS_ABBREVIATIONS for tok in single_chunk.split()
            )
            if looks_like_street and not norm_address:
                norm_address = standardise_address(single_chunk)
            elif not norm_city:
                # Handle phrases like 'London Central' where the city comes before the neighbourhood
                chunk_words = single_chunk.split()
                leading_city = CITY_ALIASES.get(chunk_words[0].lower()) if chunk_words else None
                if leading_city and len(chunk_words) > 1 and single_chunk.lower() not in CITY_ALIASES:
                    norm_city = leading_city
                    if not norm_address:
                        norm_address = standardise_address(" ".join(chunk_words[1:]))
                else:
                    norm_city = standardise_city_or_town(single_chunk)

    non_empty_parts = [seg for seg in (norm_address, norm_city, norm_postcode) if seg]
    combined_location = (
        ", ".join(non_empty_parts[:2])
        if norm_address and norm_city
        else (" ".join(seg for seg in (norm_city or norm_address, norm_postcode) if seg) or None)
    )
    if norm_address and norm_city and norm_postcode:
        combined_location = f"{norm_address}, {norm_city} {norm_postcode}"

    return {
        "standardised_address": norm_address,
        "standardised_city": norm_city,
        "standardised_postcode": norm_postcode,
        "standardised_location": combined_location,
    }


def standardise_location_record(record: Dict[str, Any]) -> Dict[str, Any]:
    updated_copy = copy.deepcopy(record)
    parsed_parts = _parse_location_parts(record)
    updated_copy.update(parsed_parts)
    if parsed_parts["standardised_location"]:
        updated_copy["location"] = parsed_parts["standardised_location"]
    return updated_copy


def standardise_location_records(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return [standardise_location_record(row) for row in records if isinstance(row, dict)]


def _outward_area_letters(postcode_str: str) -> str:
    area_hit = re.match(r"^([A-Z]{1,2})\d", postcode_str)
    return area_hit.group(1) if area_hit else ""


def identify_incomplete_or_inconsistent_locations(
    records: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    problem_locations: List[Dict[str, Any]] = []
    for row_idx, property_row in enumerate(records):
        if not isinstance(property_row, dict):
            problem_locations.append({
                "index": row_idx,
                "property_id": None,
                "raw_location": None,
                "issues": ["record must be a dictionary"],
            })
            continue

        row_problems: List[str] = []
        loc_val = property_row.get("location")
        city_val = property_row.get("city")
        pc_val = property_row.get("postcode")
        addr_val = (
            property_row.get("address")
            if property_row.get("address") not in (None, "")
            else property_row.get("area")
        )

        any_present = any(
            isinstance(candidate, str) and candidate.strip() and candidate.strip().lower() not in MISSING_TOKENS
            for candidate in (loc_val, city_val, pc_val, addr_val)
        )
        if not any_present:
            row_problems.append("missing location information")
        else:
            if isinstance(loc_val, str) and loc_val.strip() and not re.search(r"[A-Za-z]", loc_val):
                row_problems.append(f"location contains no letters ({loc_val!r})")

            if isinstance(pc_val, str) and pc_val.strip() and pc_val.strip().lower() not in MISSING_TOKENS:
                if standardise_postcode(pc_val) is None:
                    row_problems.append(f"invalid postcode format ({pc_val!r})")

            parsed_parts = _parse_location_parts(property_row)
            resolved_city = parsed_parts["standardised_city"]
            resolved_pc = parsed_parts["standardised_postcode"]

            if not resolved_city:
                row_problems.append("incomplete location: missing city or town")

            # Flag mismatches such as a Leicester 'LE' postcode attached to a London listing
            if resolved_city and resolved_pc and resolved_city in CITY_POSTCODE_PREFIXES:
                area_letters = _outward_area_letters(resolved_pc)
                if area_letters and area_letters not in CITY_POSTCODE_PREFIXES[resolved_city]:
                    row_problems.append(
                        f"inconsistent city and postcode ({resolved_city} vs {resolved_pc})"
                    )

        if row_problems:
            problem_locations.append({
                "index": row_idx,
                "property_id": property_row.get("property_id") or None,
                "raw_location": loc_val,
                "issues": row_problems,
            })
    return problem_locations


def display_standardised_locations(records: List[Dict[str, Any]]) -> str:
    normalised_rows = standardise_location_records(records)
    table_lines = [
        f"{'ID':<20} | {'City/Town':<20} | {'Postcode':<10} | {'Standardised Location'}",
        "-" * 85,
    ]
    for row in normalised_rows:
        id_col = str(row.get("property_id") or "NO ID")[:19]
        city_col = str(row.get("standardised_city") or "-")[:19]
        pc_col = str(row.get("standardised_postcode") or "-")[:9]
        loc_col = str(row.get("standardised_location") or "INCOMPLETE")
        table_lines.append(f"{id_col:<20} | {city_col:<20} | {pc_col:<10} | {loc_col}")
    return "\n".join(table_lines)


def generate_location_standardisation_report(records: List[Dict[str, Any]]) -> str:
    flagged_issues = identify_incomplete_or_inconsistent_locations(records)
    formatted_table = display_standardised_locations(records)
    report_lines = [
        "=" * 85,
        "PROPERTY LOCATION STANDARDISATION REPORT (User Story 8)",
        "=" * 85,
        f"Total records evaluated        : {len(records)}",
        f"Incomplete/inconsistent rows   : {len(flagged_issues)}",
        "-" * 85,
        formatted_table,
    ]
    if flagged_issues:
        report_lines.append("-" * 85)
        report_lines.append("Flagged location issues:")
        for issue_row in flagged_issues:
            report_lines.append(
                f"    Row {issue_row['index'] + 1} ({issue_row['property_id'] or 'NO ID'}): "
                + "; ".join(issue_row["issues"])
            )
    report_lines.append("=" * 85)
    return "\n".join(report_lines)
