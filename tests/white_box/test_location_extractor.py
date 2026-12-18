# ==============================================================================
# File: test/white_box/test_location_extractor.py
# Purpose: Pynguin-generated white-box tests (DYNAMOSA) covering branch & statement logic.
# ==============================================================================
#  This file was automatically generated using Pynguin.

import random as _pynguin_random
import pytest
import weakref as _pynguin_weakref

_pynguin_orig_seed = getattr(
    _pynguin_random.Random.seed, "__pynguin_orig__", _pynguin_random.Random.seed
)
_pynguin_tracked = _pynguin_weakref.WeakSet()


def _pynguin_deterministic_seed(self, x=None):
    if x is None:
        x = 1797611750684292200
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import LocationExtractionError
import sys
import src.location_extractor

location_extractor_ = sys.modules["src.location_extractor"]
from src.location_extractor import (
    ExtractedLocation,
    LocationExtractionResult,
    LocationIssue,
)


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1797611750684292200)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797611750684292200)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    location_extractor_.extract_location_details(raw_location={"Active [": 3763.12})
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }


def test_1():
    location_extractor_.identify_location_info(record=b"q\xc4")
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }


def test_2():
    location_extractor_.identify_location_info(record={})
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }


def test_3():
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_and_store_locations(
            records=10.0, source_csv_path="q)>t9"
        )


def test_4():
    var_48 = location_extractor_.extract_and_store_locations(records=[])
    assert var_48 == LocationExtractionResult(
        total_records=0,
        extracted_count=0,
        missing_count=0,
        city_count=0,
        area_count=0,
        postcode_count=0,
        persisted_count=0,
        target_csv_path=str(location_extractor_.DEFAULT_PROPERTIES_CSV_PATH),
        updated_records=[],
        issues=[],
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }


def test_5():
    var_10 = location_extractor_.identify_location_info(record={})
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }
    var_44 = 2
    assert var_44 == 2
    var_45 = 100
    assert var_45 == 100
    var_46 = 74
    assert var_46 == 74
    var_47 = "x@Z92i[vNmLt"
    assert var_47 == "x@Z92i[vNmLt"
    var_48 = location_extractor_.LocationExtractionResult(
        total_records=var_44,
        extracted_count=var_44,
        missing_count=var_45,
        city_count=var_46,
        area_count=var_10,
        postcode_count=var_46,
        persisted_count=var_10,
        target_csv_path=var_47,
    )
    assert var_48 == LocationExtractionResult(
        total_records=2,
        extracted_count=2,
        missing_count=100,
        city_count=74,
        area_count=(None, None),
        postcode_count=74,
        persisted_count=(None, None),
        target_csv_path="x@Z92i[vNmLt",
        updated_records=[],
        issues=[],
    )
    var_49 = location_extractor_.format_location_extraction_report(result=var_48)
    assert (
        var_49
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : 2\nExtracted Valid    : 2\n  - With City      : 74\n  - With Area      : (None, None)\n  - With Postcode  : 74\nMissing Locations  : 100\nRecords Stored     : (None, None) -> x@Z92i[vNmLt\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )


@pytest.mark.xfail(strict=True)
def test_6():
    var_0 = -1532
    assert var_0 == -1532
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }
    var_1 = 'O:3d$1.mf"PXQkWNRuM'
    assert var_1 == 'O:3d$1.mf"PXQkWNRuM'
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.extract_locations_from_records(records=var_3)
    assert var_4 == LocationExtractionResult(
        total_records=0,
        extracted_count=0,
        missing_count=0,
        city_count=0,
        area_count=0,
        postcode_count=0,
        persisted_count=0,
        target_csv_path="",
        updated_records=[],
        issues=[],
    )
    var_5 = location_extractor_.extract_location_details
    var_6 = 90
    assert var_6 == 90
    var_7 = 1123
    assert var_7 == 1123
    var_8 = -471
    assert var_8 == -471
    var_9 = 14
    assert var_9 == 14
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=var_5,
        extracted_count=var_6,
        missing_count=var_5,
        city_count=var_4,
        area_count=var_7,
        postcode_count=var_8,
        persisted_count=var_9,
        target_csv_path=var_6,
        updated_records=var_3,
        issues=var_1,
    )
    assert isinstance(var_10, location_extractor_.LocationExtractionResult)
    assert var_10.extracted_count == 90
    assert var_10.city_count == LocationExtractionResult(
        total_records=0,
        extracted_count=0,
        missing_count=0,
        city_count=0,
        area_count=0,
        postcode_count=0,
        persisted_count=0,
        target_csv_path="",
        updated_records=[],
        issues=[],
    )
    assert var_10.area_count == 1123
    assert var_10.postcode_count == -471
    assert var_10.persisted_count == 14
    assert var_10.target_csv_path == 90
    assert var_10.updated_records == []
    assert var_10.issues == 'O:3d$1.mf"PXQkWNRuM'
    location_extractor_.format_location_extraction_report(result=var_10)


def test_7():
    location_extractor_.identify_location_info(record={"Baths": -88.89})
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }


def test_8():
    var_46 = location_extractor_.extract_location_details(
        raw_location="  [OK]      .file.data-location"
    )
    assert var_46 == ExtractedLocation(
        raw_location="[OK]      .file.data-location",
        city="",
        area="OK .file.data-location",
        postcode="",
        formatted_location="OK .file.data-location",
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_9():
    location_extractor_.identify_location_info(
        record={
            "data-property-type": True,
            "Removal cancelled.": False,
            "Automatically collect property records from configured data sources.": -57.09,
        }
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }
    location_extractor_.extract_location_details(raw_location="b!B|^6\x0c&")


def test_10():
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_and_store_locations(include_component_columns=False)


def test_11():
    var_54 = True
    assert var_54 is True
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }
    var_55 = location_extractor_.extract_locations_from_records(records=[var_54])
    assert var_55 == LocationExtractionResult(
        total_records=1,
        extracted_count=0,
        missing_count=1,
        city_count=0,
        area_count=0,
        postcode_count=0,
        persisted_count=0,
        target_csv_path="",
        updated_records=[],
        issues=[
            LocationIssue(
                index=0,
                property_id="UNKNOWN",
                issue_type="missing",
                raw_location=True,
                reason="Property record is not a dictionary.",
            )
        ],
    )


def test_12():
    location_extractor_.identify_location_info(
        record={
            "data-property-type": True,
            "Removal cancelled.": False,
            "Automatically collect property records from configured data sources.": -57.09,
        }
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }
    var_46 = location_extractor_.extract_location_details(raw_location="b!B|^6\x0c&")
    location_extractor_.extract_location_details(raw_location=var_46)


def test_13():
    location_extractor_.extract_location_details(raw_location=1000.0)
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }


def test_14():
    location_extractor_.extract_location_details(raw_location={-1368.56, False, 2})
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }


@pytest.mark.xfail(strict=True)
def test_15():
    location_extractor_.extract_and_store_locations(
        records=1380.16, target_csv_path=(), persist=False
    )


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }
    var_1 = 'O:3d$1.mf"PXQkWNRuM'
    assert var_1 == 'O:3d$1.mf"PXQkWNRuM'
    var_2 = location_extractor_.LocationIssue(
        index=var_0,
        property_id=var_1,
        issue_type=var_1,
        raw_location=b"\xccZ",
        reason=var_1,
    )
    assert var_2 == LocationIssue(
        index=1,
        property_id='O:3d$1.mf"PXQkWNRuM',
        issue_type='O:3d$1.mf"PXQkWNRuM',
        raw_location=b"\xccZ",
        reason='O:3d$1.mf"PXQkWNRuM',
    )
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.extract_locations_from_records(records=var_3)
    assert var_4 == LocationExtractionResult(
        total_records=0,
        extracted_count=0,
        missing_count=0,
        city_count=0,
        area_count=0,
        postcode_count=0,
        persisted_count=0,
        target_csv_path="",
        updated_records=[],
        issues=[],
    )
    var_5 = location_extractor_.extract_location_details
    var_6 = 90
    assert var_6 == 90
    var_7 = 1123
    assert var_7 == 1123
    var_8 = -471
    assert var_8 == -471
    var_9 = 0
    assert var_9 == 0
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=var_5,
        extracted_count=var_6,
        missing_count=var_5,
        city_count=var_4,
        area_count=var_7,
        postcode_count=var_8,
        persisted_count=var_9,
        target_csv_path=var_6,
        updated_records=var_3,
        issues=var_1,
    )
    assert isinstance(var_10, location_extractor_.LocationExtractionResult)
    assert var_10.extracted_count == 90
    assert var_10.city_count == LocationExtractionResult(
        total_records=0,
        extracted_count=0,
        missing_count=0,
        city_count=0,
        area_count=0,
        postcode_count=0,
        persisted_count=0,
        target_csv_path="",
        updated_records=[],
        issues=[],
    )
    assert var_10.area_count == 1123
    assert var_10.postcode_count == -471
    assert var_10.persisted_count == 0
    assert var_10.target_csv_path == 90
    assert var_10.updated_records == []
    assert var_10.issues == 'O:3d$1.mf"PXQkWNRuM'
    var_11 = location_extractor_.format_location_extraction_report(result=var_4)
    assert (
        var_11
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : 0\nExtracted Valid    : 0\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 0\nMissing Locations  : 0\nRecords Stored     : 0\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    location_extractor_.format_location_extraction_report(result=var_8)


def test_17():
    location_extractor_.extract_location_details(raw_location=False)
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }


def test_18():
    var_48 = "&Y`^J+$RP%k@"
    assert var_48 == "&Y`^J+$RP%k@"
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }
    var_50 = location_extractor_.extract_location_details(
        raw_location={"add": 1281, "y": "B7V /:V", ",": 1}
    )
    assert var_50 == ExtractedLocation(
        raw_location="{'add': 1281, 'y': 'B7V /:V', ',': 1}",
        city="Birmingham",
        area="{'add': 1281, 'y': ' /:V', ', ': 1}",
        postcode="B7V",
        formatted_location="{'add': 1281, 'y': ' /:V', ', ': 1}, Birmingham B7V",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_19():
    var_58 = "is_active must be a boolean.-|-[A-Za-z]{2,}"
    assert var_58 == "is_active must be a boolean.-|-[A-Za-z]{2,}"
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }
    var_62 = location_extractor_.extract_location_details(
        raw_location="\nAdded source 'a\\b([A-Za-z]{1,2}\\d[A-Za-z\\d]?)\\s*(\\d[A-Za-z]{2})\\ba  - With Area      : "
    )
    assert var_62 == ExtractedLocation(
        raw_location="Added source 'a\\b([A-Za-z]{1,2}\\d[A-Za-z\\d]?)\\s*(\\d[A-Za-z]{2})\\ba  - With Area      :",
        city="2}\\D A-Za-Z\\D ? \\S* \\D A-Za-Z {2} \\Ba - With Area :",
        area="Added source 'a\\b A-Za-z {1",
        postcode="",
        formatted_location="Added source 'a\\b A-Za-z {1, 2}\\D A-Za-Z\\D ? \\S* \\D A-Za-Z {2} \\Ba - With Area :",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_20():
    location_extractor_.identify_location_info(record={"region": "1xh_FdmU{!}}8)lsS"})
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }


def test_21():
    location_extractor_.load_properties_csv()
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "unknown",
            "--",
            "n/a",
            "-",
            "nan",
            "na",
            "?",
            "none",
            "???",
            "tbd",
            "null",
        }
    )
    assert location_extractor_.LOCATION_FIELD_ALIASES == (
        "location",
        "full_address",
        "address",
        "street_address",
        "city",
        "area",
        "region",
        "postcode",
        "postal_code",
    )
    assert location_extractor_.TEXT_LOCATION_FIELDS == (
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert location_extractor_.CITY_ALIASES == {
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
    assert location_extractor_.POSTCODE_PREFIX_TO_CITY == {
        "LE": "Leicester",
        "LS": "Leeds",
        "NG": "Nottingham",
        "CV": "Coventry",
        "DE": "Derby",
        "OX": "Oxford",
        "YO": "York",
        "BS": "Bristol",
        "EH": "Edinburgh",
        "CF": "Cardiff",
        "NE": "Newcastle upon Tyne",
        "CB": "Cambridge",
        "BN": "Brighton",
        "EC": "London",
        "WC": "London",
        "NW": "London",
        "SE": "London",
        "SW": "London",
        "E": "London",
        "N": "London",
        "W": "London",
        "M": "Manchester",
        "B": "Birmingham",
        "L": "Liverpool",
        "S": "Sheffield",
        "G": "Glasgow",
    }
    var_6 = 90
    assert var_6 == 90
    var_8 = -471
    assert var_8 == -471
    var_9 = 14
    assert var_9 == 14
    var_48 = location_extractor_.extract_location_details(raw_location="mcr")
    assert var_48 == ExtractedLocation(
        raw_location="mcr",
        city="Manchester",
        area="",
        postcode="",
        formatted_location="Manchester",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
