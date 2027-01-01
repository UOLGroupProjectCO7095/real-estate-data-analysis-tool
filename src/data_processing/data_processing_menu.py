import csv, os, sys, tempfile, unittest
from functools import wraps
from typing import Any, Callable, Dict, List, Optional

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
if __package__ in (None, ""):
    __package__ = "src.data_processing"

from src.data_collection import fetch_raw_collected_data, generate_mock_collected_properties
from .__main__ import run_pipeline as execute_full_story_pipeline
from .common import (
    DATA_DIR, DECIMAL_TOKEN_RE, DataProcessingError, DatasetStorageError,
    MissingDatasetError, REQUIRED_FIELDS, SCHEMA_FIELDS, parse_decimal_strict, try_parse,
)
from .data_cleaning import (
    compare_property_records, extract_details_from_url, format_comparison_table, format_executive_summary_report,
    format_student_property_details, handle_duplicates, merge_and_process_member_sources, process_pipeline_records,
    save_student_property_record, validate_price_boundaries, validate_property_record, validate_student_property_record,
)
from .property_search import generate_mock_member4_properties
from .us1_property_record_validation import (
    generate_validation_report as build_us1_report, validate_area as check_us1_area, validate_listing_url as check_us1_url,
    validate_location as check_us1_location, validate_price as check_us1_price, validate_property_id as check_us1_id,
    validate_property_type as check_us1_type, validate_records as split_us1_records,
    validate_required_fields as check_us1_required, validate_room_count as check_us1_rooms,
)
from .us2_duplicate_property_detection import (
    find_duplicates as locate_us2_duplicates, generate_duplicate_report as build_us2_report,
    normalise_url as normalise_us2_url, remove_duplicates as purge_us2_duplicates,
)
from .us3_missing_data_identification import (
    completeness_percentage as compute_us3_completeness, generate_missing_data_report as build_us3_report,
    identify_incomplete_records as find_us3_incomplete_rows, is_missing as is_us3_value_missing,
    missing_field_summary as tally_us3_missing_fields,
)
from .us4_property_data_cleaning import clean_records, generate_cleaning_report, store_cleaned_records
from .us5_data_format_standardisation import generate_standardisation_report, standardise_records, store_standardised_records
from .us6_property_category_classification import generate_classification_report, identify_missing_or_unknown_categories
from .us7_property_price_validation import filter_valid_price_records, generate_price_validation_report
from .us8_property_location_standardisation import generate_location_standardisation_report, standardise_location_records
from .us9_processed_property_data_management import ProcessedPropertyManager, generate_data_management_report

DATA_FILE_PATH = os.path.join(DATA_DIR, "properties.csv")
CSV_COLUMNS = list(SCHEMA_FIELDS)

STUDENT_HUB_PRESETS = {
    "1": "Leicester City Centre (LE1) - 5 mins to UoL & DMU, 3 mins to Tesco, 8 mins to Station",
    "2": "Clarendon Park & Queens Road (LE2) - 8 mins across Victoria Park to UoL & Queens Rd cafes",
    "3": "The West End & Narborough Road (LE3) - 3 mins walk to DMU campus, Bede Park & Lidl",
    "4": "DMU Campus & Hospital Quarter (LE2) - 1-3 mins walk to DMU, Jarrom St / Eastern Blvd",
    "5": "Highfields & London Road Corridor (LE2) - Midway between UoL & DMU, 3 mins to Station",
    "6": "London Bloomsbury & King's Cross (WC1) - Walk to UCL, KCL, LSE & King's Cross",
    "7": "Manchester Oxford Road Corridor (M13) - Walk to Univ of Manchester, MMU & Oxford Rd",
}
STORY_SUITE_LOOKUP = {
    "1": ("US1: Property Record Validation", "test_us1_validation.py"),
    "2": ("US2: Duplicate Property Detection", "test_us2_duplicates.py"),
    "3": ("US3: Missing Data Identification", "test_us3_missing_data.py"),
    "4": ("US4: Property Data Cleaning", "test_us4_cleaning.py"),
    "5": ("US5: Data Format Standardisation", "test_us5_standardisation.py"),
    "6": ("US6: Property Category Classification", "test_us6_classification.py"),
    "7": ("US7: Property Price Validation", "test_us7_price_validation.py"),
    "8": ("US8: Property Location Standardisation", "test_us8_location_standardisation.py"),
    "9": ("US9: Processed Property Data Management", "test_us9_processed_data_management.py"),
}

def _banner(title: str, width: int = 70) -> None:
    print(f"\n{'=' * width}\n{title.center(width)}\n{'=' * width}")

def _prompt(prompt_text: str, fallback: str = "") -> str:
    return input(prompt_text).strip() or fallback

def _pause() -> None:
    _prompt("\nPress [Enter] to continue...")

def _coerce_positive_float(raw_input: str, fallback_val: float) -> float:
    stripped = raw_input.replace("£", "").replace("$", "").replace(",", "").strip()
    parsed = try_parse(parse_decimal_strict, stripped, "input") if DECIMAL_TOKEN_RE.fullmatch(stripped) else None
    return parsed if parsed is not None and parsed > 0 else fallback_val

def _guarded_handler(label: str) -> Callable[[Callable[[], None]], Callable[[], None]]:
    def decorator(fn: Callable[[], None]) -> Callable[[], None]:
        @wraps(fn)
        def wrapped() -> None:
            try:
                fn()
            except MissingDatasetError as err:
                print(f"\n[DATASET MISSING] {label}: {err}")
            except DatasetStorageError as err:
                print(f"\n[STORAGE ERROR] {label}: {err}")
            except DataProcessingError as err:
                print(f"\n[PROCESSING ERROR] {label}: {err}")
            except (OSError, csv.Error) as err:
                print(f"\n[I/O ERROR] {label}: {err}")
        return wrapped
    return decorator

def _persist_rows_to_csv(rows_to_write: List[Dict[str, Any]], write_mode: str = "a") -> None:
    headers = list(CSV_COLUMNS)
    if write_mode == "a" and os.path.exists(DATA_FILE_PATH) and os.path.getsize(DATA_FILE_PATH) > 0:
        try:
            with open(DATA_FILE_PATH, mode="r", encoding="utf-8-sig", newline="") as fh:
                first = next(csv.reader(fh), None)
                if first:
                    headers = [c.strip() for c in first if c.strip()]
        except (OSError, csv.Error) as err:
            raise DatasetStorageError(f"Could not inspect header of '{DATA_FILE_PATH}': {err}") from err

    matrix = [["" if r.get(c) is None else r.get(c, "") for c in headers] for r in rows_to_write]
    if write_mode == "w":
        parent = os.path.dirname(os.path.abspath(DATA_FILE_PATH))
        os.makedirs(parent, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=parent, prefix=".props_", suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="") as out:
                w = csv.writer(out)
                w.writerow(headers)
                w.writerows(matrix)
            os.replace(tmp, DATA_FILE_PATH)
        except (OSError, csv.Error) as err:
            if os.path.exists(tmp):
                os.unlink(tmp)
            raise DatasetStorageError(f"Could not overwrite '{DATA_FILE_PATH}': {err}") from err
        return
    try:
        with open(DATA_FILE_PATH, mode=write_mode, encoding="utf-8", newline="") as out:
            csv.writer(out).writerows(matrix)
    except (OSError, csv.Error) as err:
        raise DatasetStorageError(f"Could not append to '{DATA_FILE_PATH}': {err}") from err

def display_records(records: List[Dict[str, Any]], title: str) -> None:
    print(f"\n--- {title} ({len(records)} records) ---")
    if not records:
        print("No records to display.")
        return
    hdr = f"{'ID':<20} | {'Type':<11} | {'Location':<24} | {'Price':<10} | {'Beds':<4} | {'Baths':<5} | {'Area(sqm)':<9}"
    print(f"{hdr}\n{'-' * len(hdr)}")
    for r in records:
        sqm = r.get("area_sqm", r.get("floor_area", "-")) or "-"
        print(f"{str(r.get('property_id', ''))[:20]:<20} | {str(r.get('property_type', ''))[:11]:<11} | {str(r.get('location', ''))[:24]:<24} | {str(r.get('price', ''))[:10]:<10} | {str(r.get('bedrooms', '')):<4} | {str(r.get('bathrooms', '')):<5} | {str(sqm):<9}")

def handle_import_and_process_stored_properties() -> None:
    _banner("1. IMPORT & PROCESS STORED PROPERTY RECORDS")
    batch = fetch_raw_collected_data()
    print(f"[*] Ingested {len(batch)} raw records from {DATA_FILE_PATH}.")
    passed, failed = process_pipeline_records(batch)
    display_records(passed, "Processed & Validated Reliable Property Records")
    if failed:
        print(f"\n--- Identified Invalid Records ({len(failed)} records) ---")
        for e in failed:
            print(f"Index {e['index']} (ID: {e['record'].get('property_id', 'UNKNOWN')}): {'; '.join(e['errors'])}")
    else:
        print("\n[✓] All ingested records are valid and reliable.")

def handle_merge_external_sources() -> None:
    _banner("2. MERGE PROPERTY DATA FROM EXTERNAL SOURCES")
    m1, m4 = generate_mock_collected_properties(count=4), generate_mock_member4_properties(count=4)
    print(f"[*] Member 1 produced {len(m1)} records; Member 4 produced {len(m4)} entities.")
    valid, rejected = merge_and_process_member_sources(m1, m4)
    display_records(valid, f"Merged & Validated Properties ({len(valid)} records)")
    for e in rejected:
        print(f"  x Rejected ID: {e['record'].get('property_id')} - {e['errors']}")
    if _prompt("\nPersist merged valid records to Data/properties.csv? (y/n) [default: y]: ", "y").lower() != "n":
        _persist_rows_to_csv(valid, write_mode="a")
        print(f"[SUCCESS] Appended {len(valid)} merged records to {DATA_FILE_PATH}!")

def handle_manual_student_property_entry() -> None:
    _banner("3. ADD & VALIDATE MANUAL STUDENT PROPERTY RECORDS", 75)
    print("Press [Enter] at any prompt to accept the default value.\n")
    pid = _prompt("  • Property ID [default: PROP_STU_LEICESTER_01]: ", "PROP_STU_LEICESTER_01")
    ptype = _prompt("  • Property Type (ensuite, studio, apartment) [default: ensuite]: ", "ensuite")
    loc = _prompt("  • Location / City [default: Leicester City Centre (LE1)]: ", "Leicester City Centre (LE1)")
    rent = _coerce_positive_float(_prompt("  • Rent Price (£/week) [default: 115]: ", "115"), 115.0)
    beds = _prompt("  • Number of Bedrooms [default: 1]: ", "1")
    baths = _prompt("  • Number of Bathrooms [default: 1]: ", "1")
    def_url = "https://amberstudent.com/places/dover-street-apartments-leicester-2106166153995"
    url = _prompt(f"  • Listing URL [default: {def_url}]: ", def_url)

    print("\n--- [12 Student Accommodation Factors] ---")
    for k, desc in STUDENT_HUB_PRESETS.items():
        print(f"    [{k}] {desc.split(' - ')[0]}")
    print("    [8] Enter custom location")
    pick = _prompt("  1. Select Student-Preferred Location (1-8) [default: 1]: ", "1")
    hub = STUDENT_HUB_PRESETS.get(pick) or (_prompt("     Enter custom location: ", STUDENT_HUB_PRESETS["1"]) if pick == "8" else pick)

    rent_note = f"£{rent:.0f}/week (£{rent * 52 / 12:.0f}/month) - Within student budget"
    prompts = (
        ("affordable_rent", "2. Affordable Rent", rent_note),
        ("bills_included", "3. Bills Included", "All-Inclusive: Electricity, Water, Heating, and High-Speed Wi-Fi"),
        ("room_type", "4. Room Type", f"{ptype} (Private bathroom, shared kitchen & lounge)"),
        ("safety_security", "5. Safety & Security", "24/7 CCTV, electronic key-fob secure entry, reception desk"),
        ("facilities", "6. Facilities", "On-site laundry, fitted kitchen, 24/7 gym, study rooms, lounge"),
        ("transport_accessibility", "7. Transport", "5 min walk to campus, 2 min to bus stop, 10 min to station"),
        ("contract_duration", "8. Contract Duration", "Flexible: 44-week academic term, 51-week full year, or semester"),
        ("flatmates", "9. Flatmates", "Mixed-gender flats (single-gender wings available on request)"),
        ("reviews_ratings", "10. Reviews & Ratings", "4.8 / 5.0 (92 student reviews)"),
        ("deposit_payment", "11. Deposit & Payment", "£150 refundable deposit, 3 termly instalments"),
        ("availability", "12. Availability", "Available for September 2026 Academic Year"),
    )
    entry: Dict[str, Any] = {
        "property_id": pid, "property_type": ptype, "location": loc, "price": rent,
        "bedrooms": int(beds) if beds.isdigit() else 1, "bathrooms": float(baths) if baths.replace(".", "", 1).isdigit() else 1.0,
        "listing_url": url, "student_preferred_location": hub,
        **{fk: _prompt(f"  {lbl} [default: {dval[:46]}]: ", dval) for fk, lbl, dval in prompts},
    }
    ok, errs, ev = validate_student_property_record(entry)
    if not ok:
        print("\n[REJECTED] Validation failed:\n" + "\n".join(f"    x {m}" for m in errs))
        return
    print("\n[+] Record successfully validated!\n\n" + format_student_property_details(entry, ev))
    if _prompt("\nPersist record to storage? (y/n) [default: y]: ", "y").lower() != "n":
        saved, msg = save_student_property_record(entry)
        print(f"[{'SUCCESS' if saved else 'WARNING'}] {msg}")

def handle_extract_property_data_from_urls() -> None:
    _banner("4. EXTRACT & PROCESS PROPERTY DATA FROM URLS")
    def_url = "https://amberstudent.com/places/dover-street-apartments-leicester-2106166153995"
    print(f"Examples:\n  • {def_url}\n  • https://www.rightmove.co.uk/properties/145678901")
    ext = extract_details_from_url(_prompt("\nEnter Listing URL [Enter for Dover Street default]: ", def_url))
    print(f"\n{'-' * 70}\n  • ID / Name  : {ext.get('property_id')} ({ext.get('property_name', 'Listing')})\n  • Type / Loc : {ext.get('property_type')} | {ext.get('location')}\n  • Price / Rm : £{ext.get('price')} | {ext.get('bedrooms')} bed / {ext.get('bathrooms')} bath\n{'-' * 70}")
    ok, errs = validate_property_record(ext)
    if not ok:
        print("[REJECTED] Invalid fields:\n" + "\n".join(f"    x {m}" for m in errs))
        return
    print("[PASSED] Record is valid and reliable for processing!")
    if ext.get("student_preferred_location"):
        print("\n" + format_student_property_details(ext))
    if _prompt(f"\nPersist record to {DATA_FILE_PATH}? (y/n) [default: y]: ", "y").lower() != "n":
        _persist_rows_to_csv([ext], write_mode="a")
        print(f"[SAVED] Appended record to {DATA_FILE_PATH}")

def handle_validate_property_records() -> None:
    rows = fetch_raw_collected_data()
    total = len(rows)
    rules = (
        ("property_id", "ID pattern [A-Za-z][A-Za-z0-9_-]{2,49}", lambda r: check_us1_id(r.get("property_id"))),
        ("property_type", "Allowed real-estate property type", lambda r: check_us1_type(r.get("property_type"))),
        ("location", "Non-empty location text with letters", lambda r: check_us1_location(r.get("location"))),
        ("bedrooms", "Whole number (0 - 50)", lambda r: check_us1_rooms(r.get("bedrooms"), "bedrooms")),
        ("bathrooms", "Step of 0.5 (0 - 50)", lambda r: check_us1_rooms(r.get("bathrooms"), "bathrooms")),
        ("listing_url", "Valid http:// or https:// URL", lambda r: check_us1_url(r.get("listing_url"))),
        ("area_sqm", "Positive numeric area (> 0 sqm)", lambda r: check_us1_area(r.get("area_sqm"), "area_sqm")),
        ("floor_area", "Positive numeric area (> 0 sqm)", lambda r: check_us1_area(r.get("floor_area"), "floor_area")),
    )
    while True:
        _banner("5. VALIDATE PROPERTY RECORDS (USER STORY 1)")
        print(f"Dataset: {total} records from {DATA_FILE_PATH}\n\n  1. Check Required Property Fields\n  2. Validate Property Prices (£50 - £50,000,000)\n  3. Validate Data Types & Information Formats\n  4. Identify Invalid Property Records\n  5. Run Complete Validation Audit (Default)\n  6. Return to Main Menu\n{'=' * 70}")
        choice = _prompt("Select a validation check (1-6) [default: 5]: ", "5")
        if choice == "1":
            print(f"\n{'-' * 70}\n  AC1: REQUIRED & SCHEMA FIELD PRESENCE CHECK\n{'-' * 70}\n  {'Field':<18} | {'Category':<10} | {'Present':<8} | {'Missing':<8} | {'Status'}\n  {'-' * 64}")
            for col in SCHEMA_FIELDS:
                grp = "Required" if col in REQUIRED_FIELDS else "Optional"
                abs_cnt = sum(1 for r in rows if is_us3_value_missing(r.get(col)))
                print(f"  {col:<18} | {grp:<10} | {total - abs_cnt:<8} | {abs_cnt:<8} | {'PASS' if abs_cnt == 0 else ('WARN' if grp == 'Optional' else 'FAIL')}")
            bad = [(i, r, check_us1_required(r)) for i, r in enumerate(rows) if check_us1_required(r)]
            print("\n".join(f"  x Row #{i + 1} [{r.get('property_id', 'UNKNOWN')}]: {', '.join(m)}" for i, r, m in bad) or f"  [✓] All {total}/{total} records contain all required & area fields.")
        elif choice == "2":
            print(f"\n{'-' * 70}\n  AC2: PROPERTY PRICE VALIDATION (£50 - £50,000,000)\n{'-' * 70}")
            bad_p, sales, rents = [], [], []
            for i, r in enumerate(rows):
                rp = r.get("price")
                ok_b, b_err = validate_price_boundaries(rp, min_price=50.0, max_price=50_000_000.0)
                err = check_us1_price(rp) or (None if ok_b else b_err)
                if err:
                    bad_p.append((i, r, rp, err))
                else:
                    v = float(str(rp).strip())
                    (rents if v < 5000.0 else sales).append(v)
            print(f"  • Valid Prices : {total - len(bad_p)} / {total} | Errors: {len(bad_p)} / {total}")
            if sales:
                print(f"  • Sales ({len(sales):>2})   : £{min(sales):,.2f} - £{max(sales):,.2f} (avg £{sum(sales)/len(sales):,.2f})")
            if rents:
                print(f"  • Rentals ({len(rents):>2}) : £{min(rents):,.2f}/wk - £{max(rents):,.2f}/wk (avg £{sum(rents)/len(rents):,.2f}/wk)")
            if bad_p:
                for i, r, rp, err in bad_p:
                    print(f"  x Row #{i + 1} [{r.get('property_id')}]: '{rp}' -> {err}")
            else:
                display_records(rows[:10], f"Sample Validated Price Records (First 10 of {total})")
                print(f"\n  [✓] All {total} property prices are numeric, positive, and within bounds.")
        elif choice == "3":
            print(f"\n{'-' * 70}\n  AC3: DATA TYPES & INFORMATION FORMAT VALIDATION\n{'-' * 70}\n  {'Field':<15} | {'Passed':<7} | {'Failed':<7} | {'Format Rule Checked'}\n  {'-' * 68}")
            for col, rule_txt, fn in rules:
                fails = sum(1 for r in rows if fn(r) is not None)
                print(f"  {col:<15} | {total - fails:<7} | {fails:<7} | {rule_txt}")
            malf = [(i, r, [m for m in (fn(r) for _, _, fn in rules) if m]) for i, r in enumerate(rows)]
            malf = [(i, r, e) for i, r, e in malf if e]
            if malf:
                for i, r, e in malf:
                    print(f"  x Row #{i + 1} [{r.get('property_id')}]: {'; '.join(e)}")
            else:
                display_records(rows[:10], f"Sample Format-Verified Records (First 10 of {total})")
                print(f"\n  [✓] Format/type error rows: 0 / {total} (all 8 format rules passed).")
        elif choice == "4":
            passed, failed = split_us1_records(rows)
            pct = (len(passed) / total * 100) if total else 0.0
            print(f"\n{'-' * 70}\n  AC4: IDENTIFY INVALID PROPERTY RECORDS\n{'-' * 70}\n  • Total: {total} | Valid: {len(passed)} ({pct:.1f}%) | Invalid: {len(failed)} ({100 - pct:.1f}%)")
            print("\n".join(f"    x Row #{f['index'] + 1} ({f['record'].get('property_id', 'UNKNOWN')}): {f['errors']}" for f in failed) or f"\n  [✓] Zero invalid records detected in {DATA_FILE_PATH}.")
        elif choice == "5":
            print("\n" + build_us1_report(rows))
            display_records(split_us1_records(rows)[0][:15], "Validated Property Records Preview (First 15)")
        elif choice == "6":
            break
        else:
            print("[!] Invalid selection. Please enter 1-6.")
            continue
        _pause()

def handle_detect_and_manage_duplicates() -> None:
    rows = fetch_raw_collected_data()
    strategies = {
        "1": ("keep_first", "Keep earliest listing in each duplicate group"),
        "2": ("keep_last", "Keep most recent listing in each duplicate group"),
        "3": ("merge_records", "Merge missing fields across duplicate listings"),
        "4": ("flag_only", "Keep all rows and attach is_duplicate flags"),
        "5": ("remove_all", "Quarantine any listing involved in a duplicate group"),
    }
    while True:
        _banner("6. DETECT & MANAGE DUPLICATE RECORDS (USER STORY 2)")
        print(f"Dataset: {len(rows)} records from {DATA_FILE_PATH}\n\n  1. Scan Dataset for Duplicate/Matching Property Pairs\n  2. Flag Duplicate Records in Memory\n  3. Generate Duplicate Detection Audit Report\n  4. Apply Deduplication Strategy & Save (Default)\n  5. Return to Main Menu\n{'=' * 70}")
        choice = _prompt("Select an action (1-5) [default: 4]: ", "4")
        pairs = locate_us2_duplicates(rows) if choice in ("1", "2", "3") else []
        if choice == "1":
            print(f"\n{'-' * 70}\n  DUPLICATE SCAN RESULTS | Duplicate Pairs Found: {len(pairs)}\n{'-' * 70}")
            print("\n".join(f"  Match #{i}: Row {p['index_a'] + 1} ({p['property_id_a']}) <-> Row {p['index_b'] + 1} ({p['property_id_b']}) [{p['reason']}]" for i, p in enumerate(pairs[:15], 1)) or f"  [✓] Scanned all {len(rows)} records — 0 duplicate property listings found.")
        elif choice == "2":
            flagged = {p["index_b"]: p for p in pairs}
            print(f"\n{'-' * 70}\n  IN-MEMORY DUPLICATE FLAGGING | Flagged: {len(flagged)} / {len(rows)} records\n{'-' * 70}")
            print("\n".join(f"    ! Row #{idx + 1} ({p['property_id_b']}) -> duplicate of Row #{p['index_a'] + 1} ({p['property_id_a']}) [{p['reason']}]" for idx, p in sorted(flagged.items())) or f"  [✓] All {len(rows)} property IDs and attribute combinations are unique (0 flagged).")
        elif choice == "3":
            by_r = {r: sum(1 for p in pairs if p["reason"] == r) for r in ("exact", "property_id", "url+attributes", "attributes")}
            d_ids = len({str(r.get("property_id", "")).strip().lower() for r in rows if r.get("property_id")})
            d_urls = len({normalise_us2_url(r.get("listing_url")) for r in rows if normalise_us2_url(r.get("listing_url"))})
            print(f"\n{build_us2_report(rows)}\n\n  RULE-BY-RULE DUPLICATE DETECTION BREAKDOWN\n  {'-' * 64}\n  {'Detection Rule':<34} | {'Matches':<9} | {'Status'}\n  {'-' * 64}")
            for lbl, key in (("1. Exact Full-Record Match", "exact"), ("2. Duplicate Property ID", "property_id"), ("3. Canonical URL + Same Attributes", "url+attributes"), ("4. Cross-Portal Attribute Match", "attributes")):
                print(f"  {lbl:<34} | {by_r[key]:<9} | {'CLEAN (0)' if by_r[key] == 0 else 'DETECTED'}")
            print(f"  {'-' * 64}\n  • Distinct Property IDs : {d_ids} / {len(rows)} | Distinct Canonical URLs: {d_urls}")
        elif choice == "4":
            print(f"\n{'-' * 70}\n  DEDUPLICATION STRATEGY EXECUTION & STORAGE REPORT\n{'-' * 70}")
            for k, (sn, desc) in strategies.items():
                print(f"    [{k}] {sn:<14} - {desc}")
            s_name, s_desc = strategies.get(_prompt("\n  Choose strategy (1-5) [default: 1 (keep_first)]: ", "1"), strategies["1"])
            if s_name == "keep_first":
                kept, dropped = purge_us2_duplicates(rows)
            else:
                kept, dup_meta = handle_duplicates(rows, strategy=s_name)
                dropped = [d["record"] for d in dup_meta]
            ret = (len(kept) / len(rows) * 100.0) if rows else 100.0
            print(f"\n  {'=' * 66}\n  DEDUPLICATION EXECUTION SUMMARY ({s_name.upper()})\n  {'=' * 66}\n  • Strategy : {s_name} ({s_desc})\n  • Input    : {len(rows)} | Retained: {len(kept)} ({ret:.1f}%) | Handled: {len(dropped)}\n  • Storage  : {DATA_FILE_PATH}\n  {'=' * 66}")
            display_records(kept[:10], f"Retained Records Preview ({s_name} - First 10 of {len(kept)})")
            if not dropped and s_name != "flag_only":
                print(f"\n  [✓] Dataset is already 100% deduplicated ({len(kept)}/{len(rows)} unique records kept).")
            elif _prompt(f"\n  Overwrite Data/properties.csv with {len(kept)} '{s_name}' records? (y/n) [default: n]: ", "n").lower() == "y":
                _persist_rows_to_csv([{k: r.get(k, "") for k in CSV_COLUMNS} for r in kept], write_mode="w")
                rows = fetch_raw_collected_data()
                print(f"  [SUCCESS] Saved {len(kept)} records to {DATA_FILE_PATH}!")
        elif choice == "5":
            break
        else:
            print("[!] Invalid selection. Please enter 1-5.")
            continue
        _pause()

def handle_identify_missing_property_information() -> None:
    rows = fetch_raw_collected_data()
    cols = (("ID", "property_id"), ("Type", "property_type"), ("Loc", "location"), ("Price", "price"), ("Bed", "bedrooms"), ("Bath", "bathrooms"), ("URL", "listing_url"), ("Sqm", "area_sqm"), ("Flr", "floor_area"))
    while True:
        _banner("7. IDENTIFY MISSING INFORMATION (USER STORY 3)")
        print(f"  1. Field-Level Missing Counts & Percentages\n  2. List Incomplete Property Records\n  3. Display Missing Information Matrix\n  4. Generate Missing-Data Audit Report (Default)\n  5. Return to Main Menu\n{'=' * 70}")
        choice = _prompt("Select an operation (1-5) [default: 4]: ", "4")
        if choice == "1":
            total, counts, pct = len(rows), tally_us3_missing_fields(rows, SCHEMA_FIELDS), compute_us3_completeness(rows, SCHEMA_FIELDS)
            print(f"\n{'-' * 70}\n  • Total Records: {total} | Overall 9-Column Completeness: {pct:.2f}%\n{'-' * 70}\n  {'Field':<18} | {'Filled':<8} | {'Missing':<8} | {'Missing %'}\n  {'-' * 52}")
            for c in SCHEMA_FIELDS:
                m = counts.get(c, 0)
                print(f"  {c:<18} | {total - m:<8} | {m:<8} | {(m / total * 100.0) if total else 0.0:>6.1f}%")
        elif choice == "2":
            inc = find_us3_incomplete_rows(rows, SCHEMA_FIELDS)
            print(f"\n{'-' * 70}\n  • Found {len(inc)} incomplete record(s) across {len(rows)} rows.\n{'-' * 70}")
            print("\n".join(f"    Row #{it['row']} [ID: {it['property_id'] or 'NO ID'}]: {', '.join(it['missing_fields'])}" for it in inc[:15]) or "  [✓] Every record has all 9 columns populated (0 incomplete rows).")
        elif choice == "3":
            hdr = f"  {'Row':<4} | {'Property ID':<20} | " + " ".join(f"{lbl:<5}" for lbl, _ in cols)
            print(f"\n{'-' * 80}\n  MISSING INFORMATION MATRIX (✓ = Present, ✗ = Missing)\n{'-' * 80}\n{hdr}\n  {'-' * (len(hdr) - 2)}")
            for n, r in enumerate(rows[:20], 1):
                print(f"  {n:<4} | {str(r.get('property_id', 'NO ID'))[:20]:<20} | " + " ".join(f"{'✗':<5}" if is_us3_value_missing(r.get(k)) else f"{'✓':<5}" for _, k in cols))
            if len(rows) > 20:
                print(f"  ... ({len(rows) - 20} additional complete rows omitted)")
        elif choice == "4":
            print("\n" + build_us3_report(rows))
        elif choice == "5":
            break
        else:
            print("[!] Invalid selection. Please enter 1-5.")
            continue
        _pause()

def handle_clean_property_data() -> None:
    _banner("8. CLEAN PROPERTY DATA (USER STORY 4)")
    rows = fetch_raw_collected_data()
    print(generate_cleaning_report(rows))
    cleaned, _, _ = clean_records(rows)
    if _prompt("\nSave cleaned records to Data/cleaned_properties.csv? (y/n) [default: y]: ", "y").lower() != "n":
        print(f"[SUCCESS] Stored {len(cleaned)} cleaned records to {store_cleaned_records(cleaned)}")

def handle_standardise_data_formats() -> None:
    _banner("9. STANDARDISE DATA FORMATS (USER STORY 5)")
    rows = fetch_raw_collected_data()
    print(generate_standardisation_report(rows))
    formatted, _ = standardise_records(rows)
    if _prompt("\nSave standardised records to Data/standardised_properties.csv? (y/n) [default: y]: ", "y").lower() != "n":
        print(f"[SUCCESS] Stored {len(formatted)} standardised records to {store_standardised_records(formatted)}")

def handle_classify_property_categories() -> None:
    _banner("10. CLASSIFY PROPERTY CATEGORIES (USER STORY 6)")
    rows = fetch_raw_collected_data()
    print(generate_classification_report(rows))
    for item in identify_missing_or_unknown_categories(rows):
        print(f"    ! Row {item['index'] + 1} ({item['property_id'] or 'NO ID'}): {item['reason']}")

def handle_validate_property_prices_story() -> None:
    _banner("11. VALIDATE PROPERTY PRICES (USER STORY 7)")
    rows = fetch_raw_collected_data()
    print(generate_price_validation_report(rows))
    display_records(filter_valid_price_records(rows)[0][:10], "Sample Records Approved for Price Analysis (First 10)")

def handle_standardise_property_locations() -> None:
    _banner("12. STANDARDISE PROPERTY LOCATIONS (USER STORY 8)")
    rows = fetch_raw_collected_data()
    print(generate_location_standardisation_report(rows))
    standardise_location_records(rows)

def handle_manage_processed_property_data() -> None:
    _banner("13. MANAGE PROCESSED PROPERTY DATA (USER STORY 9)")
    rows = fetch_raw_collected_data()
    print(generate_data_management_report(rows))
    if _prompt("\nPersist original & processed datasets (Data/original_properties.csv & Data/processed_properties.csv)? (y/n) [default: y]: ", "y").lower() != "n":
        mgr = ProcessedPropertyManager()
        counts = mgr.ingest_and_process(rows, persist=True)
        print(f"[SUCCESS] Stored {counts['total']} originals and {counts['processed']} processed records.")
        city = _prompt("\nOptional: Enter a city/location to filter processed records [Enter to skip]: ")
        if city:
            display_records(mgr.get_processed(location=city), f"Processed Records Matching '{city}'")

def handle_compare_property_records() -> None:
    _banner("14. COMPARE PROPERTY RECORDS")
    rows = fetch_raw_collected_data()
    if len(rows) < 2:
        print("[!] Need at least 2 stored records to compare.")
        return
    for i, r in enumerate(rows[:10]):
        print(f"  [{i}] ID: {r.get('property_id'):<16} | {r.get('property_type'):<10} | {r.get('location'):<20} | £{r.get('price')}")
    sa, sb = _prompt("\nSelect index for Record A [default: 0]: ", "0"), _prompt("Select index for Record B [default: 1]: ", "1")
    ia = int(sa) if sa.isdigit() and 0 <= int(sa) < len(rows) else None
    ib = int(sb) if sb.isdigit() and 0 <= int(sb) < len(rows) else None
    ra, rb = (rows[0], rows[1]) if (ia is None or ib is None) else (rows[ia], rows[ib])
    comp = compare_property_records(ra, rb)
    print(f"\n{format_comparison_table(ra, rb, comp)}\n  • Identical Fields : {', '.join(comp.get('identical_fields', [])) or 'None'}\n  • Differing Fields : {', '.join(comp.get('differing_fields', [])) or 'None'}\n{'=' * 70}")

def handle_run_data_processing_test_suites() -> None:
    member2_test = os.path.join(PROJECT_ROOT, "269045311_Vexora", "test")
    test_root = member2_test if os.path.isdir(member2_test) else os.path.join(PROJECT_ROOT, "tests", "269045311")
    us_dir = next((p for p in (os.path.join(PROJECT_ROOT, "269045311_Vexora", "user_stories"), os.path.join(test_root, "user_stories")) if os.path.isdir(p)), os.path.join(test_root, "user_stories"))
    while True:
        _banner("15. RUN AUTOMATED QUALITY TEST SUITES")
        print(f"  1. Run All 36 User Story Test Cases (US1-US9: 4 per story) [Default]\n  2. Run Tests for a Specific User Story (US1-US9)\n  3. Run Specification & White-Box Tests (BVA, Category Partition, White-Box)\n  4. Run Random Fuzzing, Symbolic & Concolic Tests\n  5. Run Complete Test Suite & Generate Coverage Report\n  6. Return to Main Menu\n{'=' * 70}")
        choice = _prompt("Select a test suite (1-6) [default: 1]: ", "1")
        loader, runner = unittest.TestLoader(), unittest.TextTestRunner(verbosity=2)
        if choice == "1":
            runner.run(loader.discover(us_dir, pattern="test_us*.py"))
        elif choice == "2":
            for sid, (lbl, _) in STORY_SUITE_LOOKUP.items():
                print(f"    [{sid}] {lbl}")
            picked = _prompt("Select User Story (1-9) [default: 1]: ", "1")
            runner.run(loader.discover(us_dir, pattern=STORY_SUITE_LOOKUP[picked][1])) if picked in STORY_SUITE_LOOKUP else print("[!] Invalid story number. Please enter 1-9.")
        elif choice == "3":
            runner.run(unittest.TestSuite([loader.discover(os.path.join(test_root, d), pattern="test_*.py") for d in ("black_box_Specification", "white_box")]))
        elif choice == "4":
            runner.run(unittest.TestSuite([loader.discover(os.path.join(test_root, d), pattern="test_*.py") for d in ("black_box_random", "symbolic_execution", "concolic_testing")]))
        elif choice == "5":
            import run_tests_with_coverage
            run_tests_with_coverage.main()
        elif choice == "6":
            break
        else:
            print("[!] Invalid selection. Please enter 1-6.")

def handle_view_data_processing_summary_and_reports() -> None:
    _banner("16. VIEW DATA PROCESSING SUMMARY & REPORTS")
    rows = fetch_raw_collected_data()
    print("\n" + format_executive_summary_report(rows))
    if _prompt("\nAlso run the full 9-User-Story processing pipeline? (y/n) [default: n]: ", "n").lower() == "y":
        execute_full_story_pipeline(rows)

DATA_PROCESSING_MENU = """
  [1] COLLECT & ADD PROPERTY DATA
  ----------------------------------------------------------
   1. Load & Process Saved Properties    (local CSV file)
   2. Combine External Data Sources      (merge datasets)
   3. Add a Student Property Manually    (guided form)
   4. Import Properties from Web Links   (extract URLs)

  [2] CHECK & IMPROVE DATA QUALITY (USER STORIES 1-9)
  ----------------------------------------------------------
   5. Validate Property Records          (US1: fields & formats)
   6. Find & Handle Duplicates           (US2: repeated listings)
   7. Find Missing Information           (US3: incomplete rows)
   8. Clean Property Data                (US4: clean & save CSV)
   9. Standardise Data Formats           (US5: prices, dates, URLs)
  10. Classify Property Categories       (US6: category & bands)
  11. Validate Property Prices           (US7: invalid/unusual prices)
  12. Standardise Property Locations     (US8: city, postcode, address)
  13. Manage Processed Property Data     (US9: original vs processed)

  [3] COMPARE, TEST & VIEW REPORTS
  ----------------------------------------------------------
  14. Compare Two Properties             (side-by-side)
  15. Run Automated Quality Tests        (36 US tests & coverage)
  16. View Overall Summary & Reports     (dashboard & pipeline)"""

DATA_PROCESSING_HANDLERS = {
    str(i): _guarded_handler(lbl)(fn)
    for i, (lbl, fn) in enumerate((
        ("Load Stored Properties", handle_import_and_process_stored_properties),
        ("Merge External Sources", handle_merge_external_sources),
        ("Manual Student Entry", handle_manual_student_property_entry),
        ("Extract From URLs", handle_extract_property_data_from_urls),
        ("US1 Record Validation", handle_validate_property_records),
        ("US2 Duplicate Detection", handle_detect_and_manage_duplicates),
        ("US3 Missing Data", handle_identify_missing_property_information),
        ("US4 Data Cleaning", handle_clean_property_data),
        ("US5 Format Standardisation", handle_standardise_data_formats),
        ("US6 Category Classification", handle_classify_property_categories),
        ("US7 Price Validation", handle_validate_property_prices_story),
        ("US8 Location Standardisation", handle_standardise_property_locations),
        ("US9 Processed Data Management", handle_manage_processed_property_data),
        ("Compare Properties", handle_compare_property_records),
        ("Quality Test Suites", handle_run_data_processing_test_suites),
        ("Processing Summary", handle_view_data_processing_summary_and_reports),
    ), 1)
}

def run_data_processing_menu() -> None:
    while True:
        print(f"\n{'=' * 60}\n       REAL ESTATE DATA PROCESSING MODULE (OPTIONS 1-16)\n{'=' * 60}{DATA_PROCESSING_MENU}\n   0. Exit\n{'=' * 60}", flush=True)
        choice = _prompt("  Enter your choice (1-16, or 0 to exit): ")
        if choice in ("0", "17", "exit", "q"):
            print("\nExiting Data Processing Menu.")
            break
        handler = DATA_PROCESSING_HANDLERS.get(choice)
        handler() if handler else print("[!] Invalid option. Please select 1-16 (or 0 to exit).")

if __name__ == "__main__":
    run_data_processing_menu()
