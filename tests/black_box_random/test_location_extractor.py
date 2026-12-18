# ==============================================================================
# File: test/black_box/test_location_extractor.py
# Purpose: Pynguin-generated black-box tests (RANDOM) covering API inputs & edge cases.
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
        x = 1797611779267692100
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
    _pynguin_random.seed(1797611779267692100)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797611779267692100)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )


def test_2():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_1
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_2 = location_extractor_.load_properties_csv()
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_0,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=[True, -657.18],
        target_csv_path=var_1,
        updated_records=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )


def test_3():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_1
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_2 = location_extractor_.load_properties_csv()
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_0,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=[True, -657.18],
        target_csv_path=var_1,
        updated_records=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_4 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_4 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_5 = 70
    assert var_5 == 70
    var_6 = "BS"
    assert var_6 == "BS"
    var_7 = "Filter by source type ("
    assert var_7 == "Filter by source type ("
    var_8 = location_extractor_.LocationIssue(
        index=var_5,
        property_id=var_6,
        issue_type=None,
        raw_location=var_6,
        reason=var_7,
    )
    assert var_8 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_9 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_9 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_10 = location_extractor_.format_location_extraction_report(result=var_3)
    assert (
        var_10
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : set()\nExtracted Valid    : 1\n  - With City      : [False, ' 4\\n    Identify and extract property prices across a list of collected property dictionaries,\\n    storing extracted prices on each matching record and recording missing/invalid prices.\\n    ']\n  - With Area      : 1\n  - With Postcode  : 1\nMissing Locations  : 1\nRecords Stored     : [True, -657.18] -> apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )


def test_4():
    var_0 = 1890
    assert var_0 == 1890
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = '|,SN["='
    assert var_1 == '|,SN["='
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_0,
        city_count=False,
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=var_0,
        target_csv_path=var_1,
        issues=-1,
    )
    assert var_2 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )


def test_5():
    var_0 = 1890
    assert var_0 == 1890
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = '|,SN["='
    assert var_1 == '|,SN["='
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_0,
        city_count=False,
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=var_0,
        target_csv_path=var_1,
        issues=-1,
    )
    assert var_2 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_3 = 1
    assert var_3 == 1
    var_4 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_4
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_5 = location_extractor_.load_properties_csv()
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_3,
        missing_count=var_3,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_3,
        postcode_count=var_3,
        persisted_count=[True, -657.18],
        target_csv_path=var_4,
        updated_records=var_5,
    )
    assert var_6 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_7 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_7 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_8 = 70
    assert var_8 == 70
    var_9 = "BS"
    assert var_9 == "BS"
    var_10 = "Filter by source type ("
    assert var_10 == "Filter by source type ("
    var_11 = location_extractor_.LocationIssue(
        index=var_8,
        property_id=var_9,
        issue_type=None,
        raw_location=var_9,
        reason=var_10,
    )
    assert var_11 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_12 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_12 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_13 = "\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    "
    assert (
        var_13
        == "\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    "
    )
    var_14 = ")Js-?"
    assert var_14 == ")Js-?"
    var_15 = location_extractor_.ExtractedLocation(
        raw_location=var_13, postcode=var_14, formatted_location=False
    )
    assert var_15 == ExtractedLocation(
        raw_location="\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        city="",
        area="",
        postcode=")Js-?",
        formatted_location=False,
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_6():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )


def test_7():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_5 = 1
    assert var_5 == 1
    var_6 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_6
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_7 = location_extractor_.load_properties_csv()
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_5,
        missing_count=var_5,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_5,
        postcode_count=var_5,
        persisted_count=[True, -657.18],
        target_csv_path=var_6,
        updated_records=var_7,
    )
    assert var_8 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_9 = 1890
    assert var_9 == 1890
    var_10 = '|,SN["='
    assert var_10 == '|,SN["='
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_9,
        city_count=False,
        area_count=var_9,
        postcode_count=var_9,
        persisted_count=var_9,
        target_csv_path=var_10,
        issues=-1,
    )
    assert var_11 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_12 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_12 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_13 = 70
    assert var_13 == 70
    var_14 = "BS"
    assert var_14 == "BS"
    var_15 = "Filter by source type ("
    assert var_15 == "Filter by source type ("
    var_16 = location_extractor_.LocationIssue(
        index=var_13,
        property_id=var_14,
        issue_type=None,
        raw_location=var_14,
        reason=var_15,
    )
    assert var_16 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_17 = "Lp;g2^\rKO!dw~ie[!"
    assert var_17 == "Lp;g2^\rKO!dw~ie[!"
    var_18 = location_extractor_.ExtractedLocation(
        raw_location=b"0|\xba\x12\xed%\x1c\x1e\xd2\x89\xd8@",
        city=var_17,
        postcode=var_15,
    )
    assert var_18 == ExtractedLocation(
        raw_location=b"0|\xba\x12\xed%\x1c\x1e\xd2\x89\xd8@",
        city="Lp;g2^\rKO!dw~ie[!",
        area="",
        postcode="Filter by source type (",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_8():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_9():
    var_0 = 1890
    assert var_0 == 1890
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = '|,SN["='
    assert var_1 == '|,SN["='
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_0,
        city_count=False,
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=var_0,
        target_csv_path=var_1,
        issues=-1,
    )
    assert var_2 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_3 = 1
    assert var_3 == 1
    var_4 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_4
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_5 = location_extractor_.load_properties_csv()
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_3,
        missing_count=var_3,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_3,
        postcode_count=var_3,
        persisted_count=[True, -657.18],
        target_csv_path=var_4,
        updated_records=var_5,
    )
    assert var_6 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_7 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_7 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_8 = -2581
    assert var_8 == -2581
    var_9 = 676
    assert var_9 == 676
    var_10 = location_extractor_.load_properties_csv()
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_7,
        missing_count=var_8,
        city_count=var_8,
        area_count=None,
        postcode_count=var_9,
        persisted_count=var_8,
        target_csv_path=b"\x8ez=",
        updated_records=var_10,
    )
    assert var_11 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_12 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_12 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_13 = tuple
    var_14 = "&6usn-1R4\x0b7\x0c??8XH\nq"
    assert var_14 == "&6usn-1R4\x0b7\x0c??8XH\nq"
    var_15 = location_extractor_.LocationIssue(
        index="Type:        :Updated At:  ",
        property_id=var_4,
        issue_type=var_4,
        raw_location=var_13,
        reason=var_14,
    )
    assert isinstance(var_15, location_extractor_.LocationIssue)
    assert var_15.index == "Type:        :Updated At:  "
    assert (
        var_15.property_id
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    assert (
        var_15.issue_type
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    assert var_15.reason == "&6usn-1R4\x0b7\x0c??8XH\nq"


def test_10():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = 1
    assert var_6 == 1
    var_7 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_7
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_8 = location_extractor_.load_properties_csv()
    var_9 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_6,
        missing_count=var_6,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_6,
        postcode_count=var_6,
        persisted_count=[True, -657.18],
        target_csv_path=var_7,
        updated_records=var_8,
    )
    assert var_9 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_10 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_10 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_11 = -2581
    assert var_11 == -2581
    var_12 = 676
    assert var_12 == 676
    var_13 = location_extractor_.load_properties_csv()
    var_14 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_10,
        missing_count=var_11,
        city_count=var_11,
        area_count=None,
        postcode_count=var_12,
        persisted_count=var_11,
        target_csv_path=b"\x8ez=",
        updated_records=var_13,
    )
    assert var_14 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = 'zh";uL9\x0b-ACLB'
    assert var_16 == 'zh";uL9\x0b-ACLB'
    var_17 = "Manchester8apartment"
    assert var_17 == "Manchester8apartment"
    var_18 = location_extractor_.ExtractedLocation(raw_location=var_16, city=var_17)
    assert var_18 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    location_extractor_.extract_location_details(raw_location=var_8)


def test_11():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = 70
    assert var_6 == 70
    var_7 = "BS"
    assert var_7 == "BS"
    var_8 = "Filter by source type ("
    assert var_8 == "Filter by source type ("
    var_9 = location_extractor_.LocationIssue(
        index=var_6,
        property_id=var_7,
        issue_type=None,
        raw_location=var_7,
        reason=var_8,
    )
    assert var_9 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_10 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_10 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_11 = 'zh";uL9\x0b-ACLB'
    assert var_11 == 'zh";uL9\x0b-ACLB'
    var_12 = "Manchester8apartment"
    assert var_12 == "Manchester8apartment"
    var_13 = location_extractor_.ExtractedLocation(raw_location=var_11, city=var_12)
    assert var_13 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_14 = location_extractor_.LocationIssue(
        index=var_1,
        property_id={True, True, "GXD"},
        issue_type=var_11,
        raw_location=b"\x82\x8fH\x00ji\xae\xde]\xe5\xd2\x9a\x83\x91H%\xa9\xbf",
        reason=None,
    )
    assert var_14 == LocationIssue(
        index=-2581,
        property_id={True, "GXD"},
        issue_type='zh";uL9\x0b-ACLB',
        raw_location=b"\x82\x8fH\x00ji\xae\xde]\xe5\xd2\x9a\x83\x91H%\xa9\xbf",
        reason=None,
    )


def test_12():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = 'zh";uL9\x0b-ACLB'
    assert var_2 == 'zh";uL9\x0b-ACLB'
    var_3 = "Manchester8apartment"
    assert var_3 == "Manchester8apartment"
    var_4 = location_extractor_.ExtractedLocation(raw_location=var_2, city=var_3)
    assert var_4 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_5 = location_extractor_.ExtractedLocation(raw_location=var_2)
    assert var_5 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )


def test_13():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_5 = 1890
    assert var_5 == 1890
    var_6 = '|,SN["='
    assert var_6 == '|,SN["='
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_5,
        city_count=False,
        area_count=var_5,
        postcode_count=var_5,
        persisted_count=var_5,
        target_csv_path=var_6,
        issues=-1,
    )
    assert var_7 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_8 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_8 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_9 = 1
    assert var_9 == 1
    var_10 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_10
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_11 = location_extractor_.load_properties_csv()
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_9,
        missing_count=var_9,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_9,
        postcode_count=var_9,
        persisted_count=[True, -657.18],
        target_csv_path=var_10,
        updated_records=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_13 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_13 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_14 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_14 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_15 = 'zh";uL9\x0b-ACLB'
    assert var_15 == 'zh";uL9\x0b-ACLB'
    var_16 = "Manchester8apartment"
    assert var_16 == "Manchester8apartment"
    var_17 = location_extractor_.ExtractedLocation(raw_location=var_15, city=var_16)
    assert var_17 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_18 = location_extractor_.ExtractedLocation(raw_location=var_15)
    assert var_18 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_19 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_19 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_20 = 70
    assert var_20 == 70
    var_21 = "BS"
    assert var_21 == "BS"
    var_22 = "Filter by source type ("
    assert var_22 == "Filter by source type ("
    var_23 = location_extractor_.LocationIssue(
        index=var_20,
        property_id=var_21,
        issue_type=None,
        raw_location=var_21,
        reason=var_22,
    )
    assert var_23 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_24 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_24 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_25 = 'zh";uL9\x0b-ACLB'
    assert var_25 == 'zh";uL9\x0b-ACLB'
    var_26 = "Manchester8apartment"
    assert var_26 == "Manchester8apartment"
    var_27 = location_extractor_.ExtractedLocation(raw_location=var_25, city=var_26)
    assert var_27 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_28 = location_extractor_.extract_location_details(raw_location=var_10)
    assert var_28 == ExtractedLocation(
        raw_location="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        city="Or Html Containing Json-Ld / Data-* Tags . Mweb_Scraper",
        area="apiM Automatically extract and normalize property records from raw source output list/dict JSON payloads, CSV text",
        postcode="",
        formatted_location="apiM Automatically extract and normalize property records from raw source output list/dict JSON payloads, CSV text, Or Html Containing Json-Ld / Data-* Tags . Mweb_Scraper",
    )


def test_14():
    var_0 = 0
    assert var_0 == 0
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 1713
    assert var_1 == 1713
    var_2 = "L!vdjZ/6CKKdb"
    assert var_2 == "L!vdjZ/6CKKdb"
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_0,
        area_count=var_0,
        postcode_count=var_1,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_4 = location_extractor_.format_location_extraction_report(result=var_3)
    assert (
        var_4
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )


def test_15():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_1
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_2 = location_extractor_.load_properties_csv()
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_0,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=[True, -657.18],
        target_csv_path=var_1,
        updated_records=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_4 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_4 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_5 = -2581
    assert var_5 == -2581
    var_6 = 676
    assert var_6 == 676
    var_7 = location_extractor_.load_properties_csv()
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_4,
        missing_count=var_5,
        city_count=var_5,
        area_count=None,
        postcode_count=var_6,
        persisted_count=var_5,
        target_csv_path=b"\x8ez=",
        updated_records=var_7,
    )
    assert var_8 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_9 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_9 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_10 = 'zh";uL9\x0b-ACLB'
    assert var_10 == 'zh";uL9\x0b-ACLB'
    var_11 = "Manchester8apartment"
    assert var_11 == "Manchester8apartment"
    var_12 = location_extractor_.ExtractedLocation(raw_location=var_10, city=var_11)
    assert var_12 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_13 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_13 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_14 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_14 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_15 = 'zh";uL9\x0b-ACLB'
    assert var_15 == 'zh";uL9\x0b-ACLB'
    var_16 = "Manchester8apartment"
    assert var_16 == "Manchester8apartment"
    var_17 = location_extractor_.ExtractedLocation(raw_location=var_15, city=var_16)
    assert var_17 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_18 = location_extractor_.ExtractedLocation(raw_location=var_15)
    assert var_18 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_19 = 0
    assert var_19 == 0
    var_20 = 1713
    assert var_20 == 1713
    var_21 = "L!vdjZ/6CKKdb"
    assert var_21 == "L!vdjZ/6CKKdb"
    var_22 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_19,
        area_count=var_19,
        postcode_count=var_20,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_21,
    )
    assert var_22 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_23 = location_extractor_.format_location_extraction_report(result=var_22)
    assert (
        var_23
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_24 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_24 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_25 = 70
    assert var_25 == 70
    var_26 = "BS"
    assert var_26 == "BS"
    var_27 = "Filter by source type ("
    assert var_27 == "Filter by source type ("
    var_28 = location_extractor_.LocationIssue(
        index=var_25,
        property_id=var_26,
        issue_type=None,
        raw_location=var_26,
        reason=var_27,
    )
    assert var_28 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_29 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_29 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_30 = 1890
    assert var_30 == 1890
    var_31 = '|,SN["='
    assert var_31 == '|,SN["='
    var_32 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_30,
        city_count=False,
        area_count=var_30,
        postcode_count=var_30,
        persisted_count=var_30,
        target_csv_path=var_31,
        issues=-1,
    )
    assert var_32 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_33 = True
    assert var_33 is True
    var_34 = location_extractor_.extract_locations_from_records(
        records=var_7, include_component_columns=var_33
    )
    assert var_34 == LocationExtractionResult(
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


def test_16():
    var_0 = -1995
    assert var_0 == -1995
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 3
    assert var_1 == 3
    var_2 = 2871
    assert var_2 == 2871
    var_3 = 3
    assert var_3 == 3
    var_4 = 0
    assert var_4 == 0
    var_5 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_5
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=var_0,
        extracted_count=False,
        missing_count=var_1,
        city_count=var_2,
        area_count=var_3,
        postcode_count=var_1,
        persisted_count=var_4,
        target_csv_path=var_5,
        issues=True,
    )
    assert var_6 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )


def test_17():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = 'zh";uL9\x0b-ACLB'
    assert var_2 == 'zh";uL9\x0b-ACLB'
    var_3 = "Manchester8apartment"
    assert var_3 == "Manchester8apartment"
    var_4 = location_extractor_.ExtractedLocation(raw_location=var_2, city=var_3)
    assert var_4 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_5 = location_extractor_.ExtractedLocation(raw_location=var_2)
    assert var_5 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_6 = 1890
    assert var_6 == 1890
    var_7 = '|,SN["='
    assert var_7 == '|,SN["='
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_6,
        city_count=False,
        area_count=var_6,
        postcode_count=var_6,
        persisted_count=var_6,
        target_csv_path=var_7,
        issues=-1,
    )
    assert var_8 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_9 = 0
    assert var_9 == 0
    var_10 = 1713
    assert var_10 == 1713
    var_11 = "L!vdjZ/6CKKdb"
    assert var_11 == "L!vdjZ/6CKKdb"
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_9,
        area_count=var_9,
        postcode_count=var_10,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_13 = location_extractor_.format_location_extraction_report(result=var_12)
    assert (
        var_13
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_14 = 1
    assert var_14 == 1
    var_15 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_15
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_16 = location_extractor_.load_properties_csv()
    var_17 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_14,
        missing_count=var_14,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_14,
        postcode_count=var_14,
        persisted_count=[True, -657.18],
        target_csv_path=var_15,
        updated_records=var_16,
    )
    assert var_17 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_18 = location_extractor_.extract_location_details(raw_location=var_13)
    assert var_18 == ExtractedLocation(
        raw_location="======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================",
        city="",
        area="====================================================================== PROPERTY LOCATION EXTRACTION REPORT ======================================================================\nTotal Records : False\nExtracted Valid : {} - With City : 0 - With Area : 0 - With Postcode : 1713\nMissing Locations : 1829.069-3119.8412543j Records Stored : b'\\xde\\ \\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================",
        postcode="XB9",
        formatted_location="====================================================================== PROPERTY LOCATION EXTRACTION REPORT ======================================================================\nTotal Records : False\nExtracted Valid : {} - With City : 0 - With Area : 0 - With Postcode : 1713\nMissing Locations : 1829.069-3119.8412543j Records Stored : b'\\xde\\ \\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n====================================================================== XB9",
    )


def test_18():
    var_0 = 1890
    assert var_0 == 1890
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = '|,SN["='
    assert var_1 == '|,SN["='
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_0,
        city_count=False,
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=var_0,
        target_csv_path=var_1,
        issues=-1,
    )
    assert var_2 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_3 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_3 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_4 = 70
    assert var_4 == 70
    var_5 = "BS"
    assert var_5 == "BS"
    var_6 = "Filter by source type ("
    assert var_6 == "Filter by source type ("
    var_7 = location_extractor_.LocationIssue(
        index=var_4,
        property_id=var_5,
        issue_type=None,
        raw_location=var_5,
        reason=var_6,
    )
    assert var_7 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_8 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_8 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_9 = 0
    assert var_9 == 0
    var_10 = 1713
    assert var_10 == 1713
    var_11 = "L!vdjZ/6CKKdb"
    assert var_11 == "L!vdjZ/6CKKdb"
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_9,
        area_count=var_9,
        postcode_count=var_10,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_13 = location_extractor_.format_location_extraction_report(result=var_12)
    assert (
        var_13
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_14 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_14 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = 'zh";uL9\x0b-ACLB'
    assert var_16 == 'zh";uL9\x0b-ACLB'
    var_17 = "Manchester8apartment"
    assert var_17 == "Manchester8apartment"
    var_18 = location_extractor_.ExtractedLocation(raw_location=var_16, city=var_17)
    assert var_18 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_19 = location_extractor_.ExtractedLocation(raw_location=var_16)
    assert var_19 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_20 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_20 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_21 = -2581
    assert var_21 == -2581
    var_22 = 676
    assert var_22 == 676
    var_23 = location_extractor_.load_properties_csv()
    var_24 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_20,
        missing_count=var_21,
        city_count=var_21,
        area_count=None,
        postcode_count=var_22,
        persisted_count=var_21,
        target_csv_path=b"\x8ez=",
        updated_records=var_23,
    )
    assert var_24 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_18.__eq__(other=var_11)


def test_19():
    var_0 = 1890
    assert var_0 == 1890
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = '|,SN["='
    assert var_1 == '|,SN["='
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_0,
        city_count=False,
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=var_0,
        target_csv_path=var_1,
        issues=-1,
    )
    assert var_2 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_3 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_3 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_4 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_4 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_5 = 'zh";uL9\x0b-ACLB'
    assert var_5 == 'zh";uL9\x0b-ACLB'
    var_6 = "Manchester8apartment"
    assert var_6 == "Manchester8apartment"
    var_7 = location_extractor_.ExtractedLocation(raw_location=var_5, city=var_6)
    assert var_7 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_8 = 0
    assert var_8 == 0
    var_9 = 1713
    assert var_9 == 1713
    var_10 = "L!vdjZ/6CKKdb"
    assert var_10 == "L!vdjZ/6CKKdb"
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_8,
        area_count=var_8,
        postcode_count=var_9,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_10,
    )
    assert var_11 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_12 = location_extractor_.format_location_extraction_report(result=var_11)
    assert (
        var_12
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_13 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_13 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_14 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_14 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_15 = 'zh";uL9\x0b-ACLB'
    assert var_15 == 'zh";uL9\x0b-ACLB'
    var_16 = "Manchester8apartment"
    assert var_16 == "Manchester8apartment"
    var_17 = location_extractor_.ExtractedLocation(raw_location=var_15, city=var_16)
    assert var_17 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_18 = location_extractor_.ExtractedLocation(raw_location=var_15)
    assert var_18 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_19 = 3
    assert var_19 == 3
    var_20 = 2
    assert var_20 == 2
    var_21 = location_extractor_.load_properties_csv()
    var_22 = location_extractor_.LocationExtractionResult(
        total_records=var_7,
        extracted_count=var_19,
        missing_count={},
        city_count={
            "Identified Missing / Invalid Prices:": True,
            "Invalid property price value: ": 1372,
            "Invalid format in sources file '": -980.96,
        },
        area_count=var_11,
        postcode_count=var_20,
        persisted_count=var_9,
        target_csv_path=var_18,
        updated_records=var_21,
    )
    assert var_22 == LocationExtractionResult(
        total_records=ExtractedLocation(
            raw_location='zh";uL9\x0b-ACLB',
            city="Manchester8apartment",
            area="",
            postcode="",
            formatted_location="",
        ),
        extracted_count=3,
        missing_count={},
        city_count={
            "Identified Missing / Invalid Prices:": True,
            "Invalid property price value: ": 1372,
            "Invalid format in sources file '": -980.96,
        },
        area_count=LocationExtractionResult(
            total_records=False,
            extracted_count={},
            missing_count=(1829.069 - 3119.8412543j),
            city_count=0,
            area_count=0,
            postcode_count=1713,
            persisted_count=b"\xde\xb9\xfe\xbe\xa8",
            target_csv_path="L!vdjZ/6CKKdb",
            updated_records=[],
            issues=[],
        ),
        postcode_count=2,
        persisted_count=1713,
        target_csv_path=ExtractedLocation(
            raw_location='zh";uL9\x0b-ACLB',
            city="",
            area="",
            postcode="",
            formatted_location="",
        ),
        updated_records=[],
        issues=[],
    )


def test_20():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_4 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_5 = -2581
    assert var_5 == -2581
    var_6 = 676
    assert var_6 == 676
    var_7 = location_extractor_.load_properties_csv()
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_4,
        missing_count=var_5,
        city_count=var_5,
        area_count=None,
        postcode_count=var_6,
        persisted_count=var_5,
        target_csv_path=b"\x8ez=",
        updated_records=var_7,
    )
    assert var_8 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_9 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_9 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_10 = 70
    assert var_10 == 70
    var_11 = "BS"
    assert var_11 == "BS"
    var_12 = "Filter by source type ("
    assert var_12 == "Filter by source type ("
    var_13 = location_extractor_.LocationIssue(
        index=var_10,
        property_id=var_11,
        issue_type=None,
        raw_location=var_11,
        reason=var_12,
    )
    assert var_13 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_14 = 0
    assert var_14 == 0
    var_15 = 1713
    assert var_15 == 1713
    var_16 = "L!vdjZ/6CKKdb"
    assert var_16 == "L!vdjZ/6CKKdb"
    var_17 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_14,
        area_count=var_14,
        postcode_count=var_15,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_16,
    )
    assert var_17 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_18 = location_extractor_.format_location_extraction_report(result=var_17)
    assert (
        var_18
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_19 = 1
    assert var_19 == 1
    var_20 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_20
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_21 = location_extractor_.load_properties_csv()
    var_22 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_19,
        missing_count=var_19,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_19,
        postcode_count=var_19,
        persisted_count=[True, -657.18],
        target_csv_path=var_20,
        updated_records=var_21,
    )
    assert var_22 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_23 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_23 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_24 = 1890
    assert var_24 == 1890
    var_25 = '|,SN["='
    assert var_25 == '|,SN["='
    var_26 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_24,
        city_count=False,
        area_count=var_24,
        postcode_count=var_24,
        persisted_count=var_24,
        target_csv_path=var_25,
        issues=-1,
    )
    assert var_26 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_27 = -1995
    assert var_27 == -1995
    var_28 = 3
    assert var_28 == 3
    var_29 = 2871
    assert var_29 == 2871
    var_30 = 3
    assert var_30 == 3
    var_31 = 0
    assert var_31 == 0
    var_32 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_32
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_33 = location_extractor_.LocationExtractionResult(
        total_records=var_27,
        extracted_count=False,
        missing_count=var_28,
        city_count=var_29,
        area_count=var_30,
        postcode_count=var_28,
        persisted_count=var_31,
        target_csv_path=var_32,
        issues=True,
    )
    assert var_33 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_34 = True
    assert var_34 is True
    var_35 = location_extractor_.extract_locations_from_records(
        records=var_7, include_component_columns=var_34
    )
    assert var_35 == LocationExtractionResult(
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


def test_21():
    var_0 = 1890
    assert var_0 == 1890
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = '|,SN["='
    assert var_1 == '|,SN["='
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_0,
        city_count=False,
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=var_0,
        target_csv_path=var_1,
        issues=-1,
    )
    assert var_2 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_3 = -1995
    assert var_3 == -1995
    var_4 = 3
    assert var_4 == 3
    var_5 = 2871
    assert var_5 == 2871
    var_6 = 3
    assert var_6 == 3
    var_7 = 0
    assert var_7 == 0
    var_8 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_8
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_9 = location_extractor_.LocationExtractionResult(
        total_records=var_3,
        extracted_count=False,
        missing_count=var_4,
        city_count=var_5,
        area_count=var_6,
        postcode_count=var_4,
        persisted_count=var_7,
        target_csv_path=var_8,
        issues=True,
    )
    assert var_9 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_10 = 0
    assert var_10 == 0
    var_11 = 1713
    assert var_11 == 1713
    var_12 = "L!vdjZ/6CKKdb"
    assert var_12 == "L!vdjZ/6CKKdb"
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_10,
        area_count=var_10,
        postcode_count=var_11,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_12,
    )
    assert var_13 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_14 = location_extractor_.format_location_extraction_report(result=var_13)
    assert (
        var_14
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = 70
    assert var_16 == 70
    var_17 = "BS"
    assert var_17 == "BS"
    var_18 = "Filter by source type ("
    assert var_18 == "Filter by source type ("
    var_19 = location_extractor_.LocationIssue(
        index=var_16,
        property_id=var_17,
        issue_type=None,
        raw_location=var_17,
        reason=var_18,
    )
    assert var_19 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_20 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_20 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_21 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_21 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_22 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_22 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_23 = 'zh";uL9\x0b-ACLB'
    assert var_23 == 'zh";uL9\x0b-ACLB'
    var_24 = "Manchester8apartment"
    assert var_24 == "Manchester8apartment"
    var_25 = location_extractor_.ExtractedLocation(raw_location=var_23, city=var_24)
    assert var_25 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_26 = location_extractor_.ExtractedLocation(raw_location=var_23)
    assert var_26 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_27 = lambda *args, **kwargs: 2198
    var_15.__eq__(other=var_27)


def test_22():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = 'zh";uL9\x0b-ACLB'
    assert var_2 == 'zh";uL9\x0b-ACLB'
    var_3 = "Manchester8apartment"
    assert var_3 == "Manchester8apartment"
    var_4 = location_extractor_.ExtractedLocation(raw_location=var_2, city=var_3)
    assert var_4 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_5 = location_extractor_.ExtractedLocation(raw_location=var_2)
    assert var_5 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_6 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_6 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_7 = -2581
    assert var_7 == -2581
    var_8 = 676
    assert var_8 == 676
    var_9 = location_extractor_.load_properties_csv()
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_6,
        missing_count=var_7,
        city_count=var_7,
        area_count=None,
        postcode_count=var_8,
        persisted_count=var_7,
        target_csv_path=b"\x8ez=",
        updated_records=var_9,
    )
    assert var_10 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_11 = 0
    assert var_11 == 0
    var_12 = 1713
    assert var_12 == 1713
    var_13 = "L!vdjZ/6CKKdb"
    assert var_13 == "L!vdjZ/6CKKdb"
    var_14 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_11,
        area_count=var_11,
        postcode_count=var_12,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_13,
    )
    assert var_14 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_15 = location_extractor_.format_location_extraction_report(result=var_14)
    assert (
        var_15
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_16 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_16 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_17 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_17 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_18 = 70
    assert var_18 == 70
    var_19 = "BS"
    assert var_19 == "BS"
    var_20 = "Filter by source type ("
    assert var_20 == "Filter by source type ("
    var_21 = location_extractor_.LocationIssue(
        index=var_18,
        property_id=var_19,
        issue_type=None,
        raw_location=var_19,
        reason=var_20,
    )
    assert var_21 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_22 = -1995
    assert var_22 == -1995
    var_23 = 3
    assert var_23 == 3
    var_24 = 2871
    assert var_24 == 2871
    var_25 = 3
    assert var_25 == 3
    var_26 = 0
    assert var_26 == 0
    var_27 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_27
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_28 = location_extractor_.LocationExtractionResult(
        total_records=var_22,
        extracted_count=False,
        missing_count=var_23,
        city_count=var_24,
        area_count=var_25,
        postcode_count=var_23,
        persisted_count=var_26,
        target_csv_path=var_27,
        issues=True,
    )
    assert var_28 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_29 = 1890
    assert var_29 == 1890
    var_30 = '|,SN["='
    assert var_30 == '|,SN["='
    var_31 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_29,
        city_count=False,
        area_count=var_29,
        postcode_count=var_29,
        persisted_count=var_29,
        target_csv_path=var_30,
        issues=-1,
    )
    assert var_31 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_32 = -2141
    assert var_32 == -2141
    var_33 = "Invalid file type ' Remove an unwanted data source."
    assert var_33 == "Invalid file type ' Remove an unwanted data source."
    var_34 = location_extractor_.LocationIssue(
        index=var_32,
        property_id=-801.29,
        issue_type=var_16,
        raw_location=var_7,
        reason=var_33,
    )
    assert var_34 == LocationIssue(
        index=-2141,
        property_id=-801.29,
        issue_type=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        raw_location=-2581,
        reason="Invalid file type ' Remove an unwanted data source.",
    )


def test_23():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = 'zh";uL9\x0b-ACLB'
    assert var_2 == 'zh";uL9\x0b-ACLB'
    var_3 = "Manchester8apartment"
    assert var_3 == "Manchester8apartment"
    var_4 = location_extractor_.ExtractedLocation(raw_location=var_2, city=var_3)
    assert var_4 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_5 = 0
    assert var_5 == 0
    var_6 = 1713
    assert var_6 == 1713
    var_7 = "L!vdjZ/6CKKdb"
    assert var_7 == "L!vdjZ/6CKKdb"
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_5,
        area_count=var_5,
        postcode_count=var_6,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_7,
    )
    assert var_8 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_9 = location_extractor_.format_location_extraction_report(result=var_8)
    assert (
        var_9
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_10 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_10 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_11 = 70
    assert var_11 == 70
    var_12 = "BS"
    assert var_12 == "BS"
    var_13 = "Filter by source type ("
    assert var_13 == "Filter by source type ("
    var_14 = location_extractor_.LocationIssue(
        index=var_11,
        property_id=var_12,
        issue_type=None,
        raw_location=var_12,
        reason=var_13,
    )
    assert var_14 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_16 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_17 = 'zh";uL9\x0b-ACLB'
    assert var_17 == 'zh";uL9\x0b-ACLB'
    var_18 = "Manchester8apartment"
    assert var_18 == "Manchester8apartment"
    var_19 = location_extractor_.ExtractedLocation(raw_location=var_17, city=var_18)
    assert var_19 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_20 = location_extractor_.ExtractedLocation(raw_location=var_17)
    assert var_20 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_21 = -1995
    assert var_21 == -1995
    var_22 = 3
    assert var_22 == 3
    var_23 = 2871
    assert var_23 == 2871
    var_24 = 3
    assert var_24 == 3
    var_25 = 0
    assert var_25 == 0
    var_26 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_26
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_27 = location_extractor_.LocationExtractionResult(
        total_records=var_21,
        extracted_count=False,
        missing_count=var_22,
        city_count=var_23,
        area_count=var_24,
        postcode_count=var_22,
        persisted_count=var_25,
        target_csv_path=var_26,
        issues=True,
    )
    assert var_27 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_28 = 1890
    assert var_28 == 1890
    var_29 = '|,SN["='
    assert var_29 == '|,SN["='
    var_30 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_28,
        city_count=False,
        area_count=var_28,
        postcode_count=var_28,
        persisted_count=var_28,
        target_csv_path=var_29,
        issues=-1,
    )
    assert var_30 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    location_extractor_.identify_location_info(record=var_29)


def test_24():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_1
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_2 = location_extractor_.load_properties_csv()
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_0,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=[True, -657.18],
        target_csv_path=var_1,
        updated_records=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_4 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_4 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_5 = 'zh";uL9\x0b-ACLB'
    assert var_5 == 'zh";uL9\x0b-ACLB'
    var_6 = "Manchester8apartment"
    assert var_6 == "Manchester8apartment"
    var_7 = location_extractor_.ExtractedLocation(raw_location=var_5, city=var_6)
    assert var_7 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_8 = 0
    assert var_8 == 0
    var_9 = 1713
    assert var_9 == 1713
    var_10 = "L!vdjZ/6CKKdb"
    assert var_10 == "L!vdjZ/6CKKdb"
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_8,
        area_count=var_8,
        postcode_count=var_9,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_10,
    )
    assert var_11 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_12 = location_extractor_.format_location_extraction_report(result=var_11)
    assert (
        var_12
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_13 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_13 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_4.__eq__(other=True)


def test_25():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_5 = -3603
    assert var_5 == -3603
    var_6 = lambda *args, **kwargs: "HaP7"
    var_7 = "9"
    assert var_7 == "9"
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_5,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_6,
        target_csv_path=var_7,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_8, location_extractor_.LocationExtractionResult)
    assert var_8.total_records is False
    assert var_8.extracted_count == (-69.462 + 2325j)
    assert var_8.missing_count == -3603
    assert var_8.city_count == ()
    assert var_8.area_count == [-125]
    assert var_8.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_8.target_csv_path == "9"
    assert var_8.updated_records == []
    assert var_8.issues == b"\xeaU\x06I"


def test_26():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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


def test_27():
    var_0 = repr
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    location_extractor_.extract_location_details(raw_location=var_0)


def test_28():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_5 = repr
    location_extractor_.extract_location_details(raw_location=var_5)
    var_7 = 1890
    assert var_7 == 1890
    var_8 = '|,SN["='
    assert var_8 == '|,SN["='
    var_9 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_7,
        city_count=False,
        area_count=var_7,
        postcode_count=var_7,
        persisted_count=var_7,
        target_csv_path=var_8,
        issues=-1,
    )
    assert var_9 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_10 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_10 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_11 = 'zh";uL9\x0b-ACLB'
    assert var_11 == 'zh";uL9\x0b-ACLB'
    var_12 = "Manchester8apartment"
    assert var_12 == "Manchester8apartment"
    var_13 = location_extractor_.ExtractedLocation(raw_location=var_11, city=var_12)
    assert var_13 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_14 = location_extractor_.load_properties_csv()
    var_15 = False
    assert var_15 is False
    var_16 = location_extractor_.extract_locations_from_records(
        records=var_14, include_component_columns=var_15
    )
    assert var_16 == LocationExtractionResult(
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
    var_17 = 0
    assert var_17 == 0
    var_18 = 1713
    assert var_18 == 1713
    var_19 = "L!vdjZ/6CKKdb"
    assert var_19 == "L!vdjZ/6CKKdb"
    var_20 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_17,
        area_count=var_17,
        postcode_count=var_18,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_19,
    )
    assert var_20 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_21 = location_extractor_.format_location_extraction_report(result=var_20)
    assert (
        var_21
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_22 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_22 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_23 = 'zh";uL9\x0b-ACLB'
    assert var_23 == 'zh";uL9\x0b-ACLB'
    var_24 = "Manchester8apartment"
    assert var_24 == "Manchester8apartment"
    var_25 = location_extractor_.ExtractedLocation(raw_location=var_23, city=var_24)
    assert var_25 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_26 = -1995
    assert var_26 == -1995
    var_27 = 3
    assert var_27 == 3
    var_28 = 2871
    assert var_28 == 2871
    var_29 = 3
    assert var_29 == 3
    var_30 = 0
    assert var_30 == 0
    var_31 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_31
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_32 = location_extractor_.LocationExtractionResult(
        total_records=var_26,
        extracted_count=False,
        missing_count=var_27,
        city_count=var_28,
        area_count=var_29,
        postcode_count=var_27,
        persisted_count=var_30,
        target_csv_path=var_31,
        issues=True,
    )
    assert var_32 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_33 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_33 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_13.__eq__(other=var_3)


def test_29():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = 'zh";uL9\x0b-ACLB'
    assert var_2 == 'zh";uL9\x0b-ACLB'
    var_3 = "Manchester8apartment"
    assert var_3 == "Manchester8apartment"
    var_4 = location_extractor_.ExtractedLocation(raw_location=var_2, city=var_3)
    assert var_4 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_5 = location_extractor_.ExtractedLocation(raw_location=var_2)
    assert var_5 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_6 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_6 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_7 = 'zh";uL9\x0b-ACLB'
    assert var_7 == 'zh";uL9\x0b-ACLB'
    var_8 = "Manchester8apartment"
    assert var_8 == "Manchester8apartment"
    var_9 = location_extractor_.ExtractedLocation(raw_location=var_7, city=var_8)
    assert var_9 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_10 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_10 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_11 = 70
    assert var_11 == 70
    var_12 = "BS"
    assert var_12 == "BS"
    var_13 = "Filter by source type ("
    assert var_13 == "Filter by source type ("
    var_14 = location_extractor_.LocationIssue(
        index=var_11,
        property_id=var_12,
        issue_type=None,
        raw_location=var_12,
        reason=var_13,
    )
    assert var_14 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_15 = repr
    location_extractor_.extract_location_details(raw_location=var_15)
    var_17 = 1890
    assert var_17 == 1890
    var_18 = '|,SN["='
    assert var_18 == '|,SN["='
    var_19 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_17,
        city_count=False,
        area_count=var_17,
        postcode_count=var_17,
        persisted_count=var_17,
        target_csv_path=var_18,
        issues=-1,
    )
    assert var_19 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_20 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_20 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_21 = -2581
    assert var_21 == -2581
    var_22 = 676
    assert var_22 == 676
    var_23 = location_extractor_.load_properties_csv()
    var_24 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_20,
        missing_count=var_21,
        city_count=var_21,
        area_count=None,
        postcode_count=var_22,
        persisted_count=var_21,
        target_csv_path=b"\x8ez=",
        updated_records=var_23,
    )
    assert var_24 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_25 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_25 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_26 = -2581
    assert var_26 == -2581
    var_27 = 676
    assert var_27 == 676
    var_28 = location_extractor_.load_properties_csv()
    var_29 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_25,
        missing_count=var_26,
        city_count=var_26,
        area_count=None,
        postcode_count=var_27,
        persisted_count=var_26,
        target_csv_path=b"\x8ez=",
        updated_records=var_28,
    )
    assert var_29 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_30 = -3603
    assert var_30 == -3603
    var_31 = lambda *args, **kwargs: "HaP7"
    var_32 = "9"
    assert var_32 == "9"
    var_33 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_30,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_31,
        target_csv_path=var_32,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_33, location_extractor_.LocationExtractionResult)
    assert var_33.total_records is False
    assert var_33.extracted_count == (-69.462 + 2325j)
    assert var_33.missing_count == -3603
    assert var_33.city_count == ()
    assert var_33.area_count == [-125]
    assert var_33.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_33.target_csv_path == "9"
    assert var_33.updated_records == []
    assert var_33.issues == b"\xeaU\x06I"
    location_extractor_.extract_location_details(raw_location={})


def test_30():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = "+"
    assert var_7 == "+"
    var_8 = location_extractor_.ExtractedLocation(
        raw_location=var_2, formatted_location=var_7
    )
    assert var_8 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )


def test_31():
    var_0 = repr
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    location_extractor_.extract_location_details(raw_location=var_0)
    var_2 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_2 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_3 = 'zh";uL9\x0b-ACLB'
    assert var_3 == 'zh";uL9\x0b-ACLB'
    var_4 = "Manchester8apartment"
    assert var_4 == "Manchester8apartment"
    var_5 = location_extractor_.ExtractedLocation(raw_location=var_3, city=var_4)
    assert var_5 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_6 = location_extractor_.load_properties_csv()
    var_7 = False
    assert var_7 is False
    var_8 = location_extractor_.extract_locations_from_records(
        records=var_6, include_component_columns=var_7
    )
    assert var_8 == LocationExtractionResult(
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
    var_9 = "+"
    assert var_9 == "+"
    var_10 = location_extractor_.ExtractedLocation(
        raw_location=var_4, formatted_location=var_9
    )
    assert var_10 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_11 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_11 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_12 = -2581
    assert var_12 == -2581
    var_13 = 676
    assert var_13 == 676
    var_14 = location_extractor_.load_properties_csv()
    var_15 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_11,
        missing_count=var_12,
        city_count=var_12,
        area_count=None,
        postcode_count=var_13,
        persisted_count=var_12,
        target_csv_path=b"\x8ez=",
        updated_records=var_14,
    )
    assert var_15 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_16 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_16 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_17 = 'zh";uL9\x0b-ACLB'
    assert var_17 == 'zh";uL9\x0b-ACLB'
    var_18 = "Manchester8apartment"
    assert var_18 == "Manchester8apartment"
    var_19 = location_extractor_.ExtractedLocation(raw_location=var_17, city=var_18)
    assert var_19 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_20 = location_extractor_.load_properties_csv()
    var_21 = False
    assert var_21 is False
    var_22 = location_extractor_.extract_locations_from_records(
        records=var_20, include_component_columns=var_21
    )
    assert var_22 == LocationExtractionResult(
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
    var_2.__eq__(other=var_9)


def test_32():
    var_0 = bytes
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -3773
    assert var_1 == -3773
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_0,
        persisted_count=var_1,
        target_csv_path=var_0,
        updated_records=var_0,
    )
    assert isinstance(var_2, location_extractor_.LocationExtractionResult)
    assert var_2.total_records is True
    assert var_2.extracted_count == ()
    assert var_2.missing_count == 2
    assert (
        var_2.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_2.area_count == "MOCK_COLLECT_"
    assert var_2.persisted_count == -3773
    assert var_2.issues == []


def test_33():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = "+"
    assert var_7 == "+"
    var_8 = location_extractor_.ExtractedLocation(
        raw_location=var_2, formatted_location=var_7
    )
    assert var_8 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_9 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_9 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_10 = -2581
    assert var_10 == -2581
    var_11 = 676
    assert var_11 == 676
    var_12 = location_extractor_.load_properties_csv()
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_9,
        missing_count=var_10,
        city_count=var_10,
        area_count=None,
        postcode_count=var_11,
        persisted_count=var_10,
        target_csv_path=b"\x8ez=",
        updated_records=var_12,
    )
    assert var_13 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_14 = -3603
    assert var_14 == -3603
    var_15 = lambda *args, **kwargs: "HaP7"
    var_16 = "9"
    assert var_16 == "9"
    var_17 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_14,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_15,
        target_csv_path=var_16,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_17, location_extractor_.LocationExtractionResult)
    assert var_17.total_records is False
    assert var_17.extracted_count == (-69.462 + 2325j)
    assert var_17.missing_count == -3603
    assert var_17.city_count == ()
    assert var_17.area_count == [-125]
    assert var_17.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_17.target_csv_path == "9"
    assert var_17.updated_records == []
    assert var_17.issues == b"\xeaU\x06I"
    var_18 = 1890
    assert var_18 == 1890
    var_19 = '|,SN["='
    assert var_19 == '|,SN["='
    var_20 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_18,
        city_count=False,
        area_count=var_18,
        postcode_count=var_18,
        persisted_count=var_18,
        target_csv_path=var_19,
        issues=-1,
    )
    assert var_20 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_21 = repr
    location_extractor_.extract_location_details(raw_location=var_21)
    var_23 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_23 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_24 = 70
    assert var_24 == 70
    var_25 = "BS"
    assert var_25 == "BS"
    var_26 = "Filter by source type ("
    assert var_26 == "Filter by source type ("
    var_27 = location_extractor_.LocationIssue(
        index=var_24,
        property_id=var_25,
        issue_type=None,
        raw_location=var_25,
        reason=var_26,
    )
    assert var_27 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_28 = 0
    assert var_28 == 0
    var_29 = 1713
    assert var_29 == 1713
    var_30 = "L!vdjZ/6CKKdb"
    assert var_30 == "L!vdjZ/6CKKdb"
    var_31 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_28,
        area_count=var_28,
        postcode_count=var_29,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_30,
    )
    assert var_31 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_32 = location_extractor_.format_location_extraction_report(result=var_31)
    assert (
        var_32
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_33 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_33 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_34 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_34 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_35 = 'zh";uL9\x0b-ACLB'
    assert var_35 == 'zh";uL9\x0b-ACLB'
    var_36 = "Manchester8apartment"
    assert var_36 == "Manchester8apartment"
    var_37 = location_extractor_.ExtractedLocation(raw_location=var_35, city=var_36)
    assert var_37 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_38 = location_extractor_.ExtractedLocation(raw_location=var_35)
    assert var_38 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_39 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_39 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_40 = 'zh";uL9\x0b-ACLB'
    assert var_40 == 'zh";uL9\x0b-ACLB'
    var_41 = "Manchester8apartment"
    assert var_41 == "Manchester8apartment"
    var_42 = location_extractor_.ExtractedLocation(raw_location=var_40, city=var_41)
    assert var_42 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_6.__eq__(other=var_11)


def test_34():
    var_0 = 0
    assert var_0 == 0
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 1713
    assert var_1 == 1713
    var_2 = "L!vdjZ/6CKKdb"
    assert var_2 == "L!vdjZ/6CKKdb"
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_0,
        area_count=var_0,
        postcode_count=var_1,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_4 = location_extractor_.format_location_extraction_report(result=var_3)
    assert (
        var_4
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = 'zh";uL9\x0b-ACLB'
    assert var_6 == 'zh";uL9\x0b-ACLB'
    var_7 = "Manchester8apartment"
    assert var_7 == "Manchester8apartment"
    var_8 = location_extractor_.ExtractedLocation(raw_location=var_6, city=var_7)
    assert var_8 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_9 = location_extractor_.load_properties_csv()
    var_10 = False
    assert var_10 is False
    var_11 = location_extractor_.extract_locations_from_records(
        records=var_9, include_component_columns=var_10
    )
    assert var_11 == LocationExtractionResult(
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
    var_12 = -1995
    assert var_12 == -1995
    var_13 = 3
    assert var_13 == 3
    var_14 = 2871
    assert var_14 == 2871
    var_15 = 3
    assert var_15 == 3
    var_16 = 0
    assert var_16 == 0
    var_17 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_17
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_18 = location_extractor_.LocationExtractionResult(
        total_records=var_12,
        extracted_count=False,
        missing_count=var_13,
        city_count=var_14,
        area_count=var_15,
        postcode_count=var_13,
        persisted_count=var_16,
        target_csv_path=var_17,
        issues=True,
    )
    assert var_18 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_19 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_19 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_20 = 'zh";uL9\x0b-ACLB'
    assert var_20 == 'zh";uL9\x0b-ACLB'
    var_21 = "Manchester8apartment"
    assert var_21 == "Manchester8apartment"
    var_22 = location_extractor_.ExtractedLocation(raw_location=var_20, city=var_21)
    assert var_22 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_23 = bytes
    var_24 = -3773
    assert var_24 == -3773
    var_25 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_23,
        persisted_count=var_24,
        target_csv_path=var_23,
        updated_records=var_23,
    )
    assert isinstance(var_25, location_extractor_.LocationExtractionResult)
    assert var_25.total_records is True
    assert var_25.extracted_count == ()
    assert var_25.missing_count == 2
    assert (
        var_25.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_25.area_count == "MOCK_COLLECT_"
    assert var_25.persisted_count == -3773
    assert var_25.issues == []
    var_26 = location_extractor_.ExtractedLocation(raw_location=var_21)
    assert var_26 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="",
    )


def test_35():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = -2581
    assert var_2 == -2581
    var_3 = 676
    assert var_3 == 676
    var_4 = location_extractor_.load_properties_csv()
    var_5 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_1,
        missing_count=var_2,
        city_count=var_2,
        area_count=None,
        postcode_count=var_3,
        persisted_count=var_2,
        target_csv_path=b"\x8ez=",
        updated_records=var_4,
    )
    assert var_5 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_6 = repr
    location_extractor_.extract_location_details(raw_location=var_6)
    var_8 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_8 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_9 = -2581
    assert var_9 == -2581
    var_10 = 676
    assert var_10 == 676
    var_11 = location_extractor_.load_properties_csv()
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_8,
        missing_count=var_9,
        city_count=var_9,
        area_count=None,
        postcode_count=var_10,
        persisted_count=var_9,
        target_csv_path=b"\x8ez=",
        updated_records=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_13 = -3603
    assert var_13 == -3603
    var_14 = lambda *args, **kwargs: "HaP7"
    var_15 = "9"
    assert var_15 == "9"
    var_16 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_13,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_14,
        target_csv_path=var_15,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_16, location_extractor_.LocationExtractionResult)
    assert var_16.total_records is False
    assert var_16.extracted_count == (-69.462 + 2325j)
    assert var_16.missing_count == -3603
    assert var_16.city_count == ()
    assert var_16.area_count == [-125]
    assert var_16.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_16.target_csv_path == "9"
    assert var_16.updated_records == []
    assert var_16.issues == b"\xeaU\x06I"
    var_17 = 0
    assert var_17 == 0
    var_18 = 1713
    assert var_18 == 1713
    var_19 = "L!vdjZ/6CKKdb"
    assert var_19 == "L!vdjZ/6CKKdb"
    var_20 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_17,
        area_count=var_17,
        postcode_count=var_18,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_19,
    )
    assert var_20 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_21 = location_extractor_.format_location_extraction_report(result=var_20)
    assert (
        var_21
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_22 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_22 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_23 = 'zh";uL9\x0b-ACLB'
    assert var_23 == 'zh";uL9\x0b-ACLB'
    var_24 = "Manchester8apartment"
    assert var_24 == "Manchester8apartment"
    var_25 = location_extractor_.ExtractedLocation(raw_location=var_23, city=var_24)
    assert var_25 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_26 = location_extractor_.load_properties_csv()
    var_27 = False
    assert var_27 is False
    var_28 = location_extractor_.extract_locations_from_records(
        records=var_26, include_component_columns=var_27
    )
    assert var_28 == LocationExtractionResult(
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
    var_29 = "+"
    assert var_29 == "+"
    var_30 = location_extractor_.ExtractedLocation(
        raw_location=var_24, formatted_location=var_29
    )
    assert var_30 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    location_extractor_.identify_location_info(record=var_22)


def test_36():
    var_0 = -1995
    assert var_0 == -1995
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 3
    assert var_1 == 3
    var_2 = 2871
    assert var_2 == 2871
    var_3 = 3
    assert var_3 == 3
    var_4 = 0
    assert var_4 == 0
    var_5 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_5
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=var_0,
        extracted_count=False,
        missing_count=var_1,
        city_count=var_2,
        area_count=var_3,
        postcode_count=var_1,
        persisted_count=var_4,
        target_csv_path=var_5,
        issues=True,
    )
    assert var_6 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_7 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_7 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_8 = -2581
    assert var_8 == -2581
    var_9 = 676
    assert var_9 == 676
    var_10 = location_extractor_.load_properties_csv()
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_7,
        missing_count=var_8,
        city_count=var_8,
        area_count=None,
        postcode_count=var_9,
        persisted_count=var_8,
        target_csv_path=b"\x8ez=",
        updated_records=var_10,
    )
    assert var_11 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_12 = -3603
    assert var_12 == -3603
    var_13 = lambda *args, **kwargs: "HaP7"
    var_14 = "9"
    assert var_14 == "9"
    var_15 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_12,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_13,
        target_csv_path=var_14,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_15, location_extractor_.LocationExtractionResult)
    assert var_15.total_records is False
    assert var_15.extracted_count == (-69.462 + 2325j)
    assert var_15.missing_count == -3603
    assert var_15.city_count == ()
    assert var_15.area_count == [-125]
    assert var_15.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_15.target_csv_path == "9"
    assert var_15.updated_records == []
    assert var_15.issues == b"\xeaU\x06I"
    var_16 = 2
    assert var_16 == 2
    var_17 = location_extractor_.LocationExtractionResult(
        total_records=None,
        extracted_count=var_2,
        missing_count=var_0,
        city_count=var_0,
        area_count=var_0,
        postcode_count=var_3,
        persisted_count=var_16,
        target_csv_path=var_5,
        issues=var_10,
    )
    assert var_17 == LocationExtractionResult(
        total_records=None,
        extracted_count=2871,
        missing_count=-1995,
        city_count=-1995,
        area_count=-1995,
        postcode_count=3,
        persisted_count=2,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=[],
    )


def test_37():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = -2581
    assert var_2 == -2581
    var_3 = 676
    assert var_3 == 676
    var_4 = location_extractor_.load_properties_csv()
    var_5 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_1,
        missing_count=var_2,
        city_count=var_2,
        area_count=None,
        postcode_count=var_3,
        persisted_count=var_2,
        target_csv_path=b"\x8ez=",
        updated_records=var_4,
    )
    assert var_5 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_6 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_6 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_7 = 'zh";uL9\x0b-ACLB'
    assert var_7 == 'zh";uL9\x0b-ACLB'
    var_8 = "Manchester8apartment"
    assert var_8 == "Manchester8apartment"
    var_9 = location_extractor_.ExtractedLocation(raw_location=var_7, city=var_8)
    assert var_9 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_10 = location_extractor_.load_properties_csv()
    var_11 = False
    assert var_11 is False
    var_12 = location_extractor_.extract_locations_from_records(
        records=var_10, include_component_columns=var_11
    )
    assert var_12 == LocationExtractionResult(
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
    var_13 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_13 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_14 = 'zh";uL9\x0b-ACLB'
    assert var_14 == 'zh";uL9\x0b-ACLB'
    var_15 = "Manchester8apartment"
    assert var_15 == "Manchester8apartment"
    var_16 = location_extractor_.ExtractedLocation(raw_location=var_14, city=var_15)
    assert var_16 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_17 = 1
    assert var_17 == 1
    var_18 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_18
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_19 = location_extractor_.load_properties_csv()
    var_20 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_17,
        missing_count=var_17,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_17,
        postcode_count=var_17,
        persisted_count=[True, -657.18],
        target_csv_path=var_18,
        updated_records=var_19,
    )
    assert var_20 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_21 = 1957
    assert var_21 == 1957
    var_22 = location_extractor_.LocationIssue(
        index=var_21,
        property_id=var_14,
        issue_type=var_8,
        raw_location=var_3,
        reason=b"\xa9_F\xa7\x85\xfd-Nz\xac\xea\x15",
    )
    assert var_22 == LocationIssue(
        index=1957,
        property_id='zh";uL9\x0b-ACLB',
        issue_type="Manchester8apartment",
        raw_location=676,
        reason=b"\xa9_F\xa7\x85\xfd-Nz\xac\xea\x15",
    )


def test_38():
    var_0 = 5
    assert var_0 == 5
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "sI"
    assert var_1 == "sI"
    var_2 = location_extractor_.LocationIssue(
        index=var_0, property_id=2039, issue_type=var_1, raw_location={}, reason=var_1
    )
    assert var_2 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )


def test_39():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_5 = -3603
    assert var_5 == -3603
    var_6 = lambda *args, **kwargs: "HaP7"
    var_7 = "9"
    assert var_7 == "9"
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_5,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_6,
        target_csv_path=var_7,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_8, location_extractor_.LocationExtractionResult)
    assert var_8.total_records is False
    assert var_8.extracted_count == (-69.462 + 2325j)
    assert var_8.missing_count == -3603
    assert var_8.city_count == ()
    assert var_8.area_count == [-125]
    assert var_8.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_8.target_csv_path == "9"
    assert var_8.updated_records == []
    assert var_8.issues == b"\xeaU\x06I"
    var_9 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_9 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_10 = -2581
    assert var_10 == -2581
    var_11 = 676
    assert var_11 == 676
    var_12 = location_extractor_.load_properties_csv()
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_9,
        missing_count=var_10,
        city_count=var_10,
        area_count=None,
        postcode_count=var_11,
        persisted_count=var_10,
        target_csv_path=b"\x8ez=",
        updated_records=var_12,
    )
    assert var_13 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_14 = repr
    location_extractor_.extract_location_details(raw_location=var_14)
    var_16 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_16 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_17 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_17 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_18 = 'zh";uL9\x0b-ACLB'
    assert var_18 == 'zh";uL9\x0b-ACLB'
    var_19 = "Manchester8apartment"
    assert var_19 == "Manchester8apartment"
    var_20 = location_extractor_.ExtractedLocation(raw_location=var_18, city=var_19)
    assert var_20 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_21 = location_extractor_.ExtractedLocation(raw_location=var_18)
    assert var_21 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_22 = 0
    assert var_22 == 0
    var_23 = 1713
    assert var_23 == 1713
    var_24 = "L!vdjZ/6CKKdb"
    assert var_24 == "L!vdjZ/6CKKdb"
    var_25 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_22,
        area_count=var_22,
        postcode_count=var_23,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_24,
    )
    assert var_25 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_26 = location_extractor_.format_location_extraction_report(result=var_25)
    assert (
        var_26
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_27 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_27 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_28 = 'zh";uL9\x0b-ACLB'
    assert var_28 == 'zh";uL9\x0b-ACLB'
    var_29 = "Manchester8apartment"
    assert var_29 == "Manchester8apartment"
    var_30 = location_extractor_.ExtractedLocation(raw_location=var_28, city=var_29)
    assert var_30 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_31 = location_extractor_.load_properties_csv()
    var_32 = False
    assert var_32 is False
    var_33 = location_extractor_.extract_locations_from_records(
        records=var_31, include_component_columns=var_32
    )
    assert var_33 == LocationExtractionResult(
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
    var_34 = location_extractor_.format_location_extraction_report(result=var_33)
    assert (
        var_34
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : 0\nExtracted Valid    : 0\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 0\nMissing Locations  : 0\nRecords Stored     : 0\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )


def test_40():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = 'zh";uL9\x0b-ACLB'
    assert var_2 == 'zh";uL9\x0b-ACLB'
    var_3 = "Manchester8apartment"
    assert var_3 == "Manchester8apartment"
    var_4 = location_extractor_.ExtractedLocation(raw_location=var_2, city=var_3)
    assert var_4 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_5 = location_extractor_.ExtractedLocation(raw_location=var_2)
    assert var_5 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_6 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_6 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_7 = 'zh";uL9\x0b-ACLB'
    assert var_7 == 'zh";uL9\x0b-ACLB'
    var_8 = "Manchester8apartment"
    assert var_8 == "Manchester8apartment"
    var_9 = location_extractor_.ExtractedLocation(raw_location=var_7, city=var_8)
    assert var_9 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_10 = location_extractor_.load_properties_csv()
    var_11 = False
    assert var_11 is False
    var_12 = location_extractor_.extract_locations_from_records(
        records=var_10, include_component_columns=var_11
    )
    assert var_12 == LocationExtractionResult(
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
    var_13 = repr
    location_extractor_.extract_location_details(raw_location=var_13)
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = -2581
    assert var_16 == -2581
    var_17 = 676
    assert var_17 == 676
    var_18 = location_extractor_.load_properties_csv()
    var_19 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_15,
        missing_count=var_16,
        city_count=var_16,
        area_count=None,
        postcode_count=var_17,
        persisted_count=var_16,
        target_csv_path=b"\x8ez=",
        updated_records=var_18,
    )
    assert var_19 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_20 = -3603
    assert var_20 == -3603
    var_21 = lambda *args, **kwargs: "HaP7"
    var_22 = "9"
    assert var_22 == "9"
    var_23 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_20,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_21,
        target_csv_path=var_22,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_23, location_extractor_.LocationExtractionResult)
    assert var_23.total_records is False
    assert var_23.extracted_count == (-69.462 + 2325j)
    assert var_23.missing_count == -3603
    assert var_23.city_count == ()
    assert var_23.area_count == [-125]
    assert var_23.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_23.target_csv_path == "9"
    assert var_23.updated_records == []
    assert var_23.issues == b"\xeaU\x06I"
    var_24 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_24 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_25 = 70
    assert var_25 == 70
    var_26 = "BS"
    assert var_26 == "BS"
    var_27 = "Filter by source type ("
    assert var_27 == "Filter by source type ("
    var_28 = location_extractor_.LocationIssue(
        index=var_25,
        property_id=var_26,
        issue_type=None,
        raw_location=var_26,
        reason=var_27,
    )
    assert var_28 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_29 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_29 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_30 = -2581
    assert var_30 == -2581
    var_31 = 676
    assert var_31 == 676
    var_32 = location_extractor_.load_properties_csv()
    var_33 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_29,
        missing_count=var_30,
        city_count=var_30,
        area_count=None,
        postcode_count=var_31,
        persisted_count=var_30,
        target_csv_path=b"\x8ez=",
        updated_records=var_32,
    )
    assert var_33 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_34 = bytes
    var_35 = -3773
    assert var_35 == -3773
    var_36 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_34,
        persisted_count=var_35,
        target_csv_path=var_34,
        updated_records=var_34,
    )
    assert isinstance(var_36, location_extractor_.LocationExtractionResult)
    assert var_36.total_records is True
    assert var_36.extracted_count == ()
    assert var_36.missing_count == 2
    assert (
        var_36.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_36.area_count == "MOCK_COLLECT_"
    assert var_36.persisted_count == -3773
    assert var_36.issues == []
    var_37 = -1995
    assert var_37 == -1995
    var_38 = 3
    assert var_38 == 3
    var_39 = 2871
    assert var_39 == 2871
    var_40 = 3
    assert var_40 == 3
    var_41 = 0
    assert var_41 == 0
    var_42 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_42
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_43 = location_extractor_.LocationExtractionResult(
        total_records=var_37,
        extracted_count=False,
        missing_count=var_38,
        city_count=var_39,
        area_count=var_40,
        postcode_count=var_38,
        persisted_count=var_41,
        target_csv_path=var_42,
        issues=True,
    )
    assert var_43 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_12.__eq__(other=True)


def test_41():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_5 = bytes
    var_6 = -3773
    assert var_6 == -3773
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_5,
        persisted_count=var_6,
        target_csv_path=var_5,
        updated_records=var_5,
    )
    assert isinstance(var_7, location_extractor_.LocationExtractionResult)
    assert var_7.total_records is True
    assert var_7.extracted_count == ()
    assert var_7.missing_count == 2
    assert (
        var_7.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_7.area_count == "MOCK_COLLECT_"
    assert var_7.persisted_count == -3773
    assert var_7.issues == []
    var_8 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_8 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_9 = -2581
    assert var_9 == -2581
    var_10 = 676
    assert var_10 == 676
    var_11 = location_extractor_.load_properties_csv()
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_8,
        missing_count=var_9,
        city_count=var_9,
        area_count=None,
        postcode_count=var_10,
        persisted_count=var_9,
        target_csv_path=b"\x8ez=",
        updated_records=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_13 = -3603
    assert var_13 == -3603
    var_14 = lambda *args, **kwargs: "HaP7"
    var_15 = "9"
    assert var_15 == "9"
    var_16 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_13,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_14,
        target_csv_path=var_15,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_16, location_extractor_.LocationExtractionResult)
    assert var_16.total_records is False
    assert var_16.extracted_count == (-69.462 + 2325j)
    assert var_16.missing_count == -3603
    assert var_16.city_count == ()
    assert var_16.area_count == [-125]
    assert var_16.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_16.target_csv_path == "9"
    assert var_16.updated_records == []
    assert var_16.issues == b"\xeaU\x06I"
    var_17 = 0
    assert var_17 == 0
    var_18 = 1713
    assert var_18 == 1713
    var_19 = "L!vdjZ/6CKKdb"
    assert var_19 == "L!vdjZ/6CKKdb"
    var_20 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_17,
        area_count=var_17,
        postcode_count=var_18,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_19,
    )
    assert var_20 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_21 = location_extractor_.format_location_extraction_report(result=var_20)
    assert (
        var_21
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_22 = lambda *args, **kwargs: -3713
    location_extractor_.extract_location_details(raw_location=var_22)


def test_42():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = "+"
    assert var_7 == "+"
    var_8 = location_extractor_.ExtractedLocation(
        raw_location=var_2, formatted_location=var_7
    )
    assert var_8 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_9 = 1
    assert var_9 == 1
    var_10 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_10
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_11 = location_extractor_.load_properties_csv()
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_9,
        missing_count=var_9,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_9,
        postcode_count=var_9,
        persisted_count=[True, -657.18],
        target_csv_path=var_10,
        updated_records=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_13 = 5
    assert var_13 == 5
    var_14 = "sI"
    assert var_14 == "sI"
    var_15 = location_extractor_.LocationIssue(
        index=var_13,
        property_id=2039,
        issue_type=var_14,
        raw_location={},
        reason=var_14,
    )
    assert var_15 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_16 = -1995
    assert var_16 == -1995
    var_17 = 3
    assert var_17 == 3
    var_18 = 2871
    assert var_18 == 2871
    var_19 = 3
    assert var_19 == 3
    var_20 = 0
    assert var_20 == 0
    var_21 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_21
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_22 = location_extractor_.LocationExtractionResult(
        total_records=var_16,
        extracted_count=False,
        missing_count=var_17,
        city_count=var_18,
        area_count=var_19,
        postcode_count=var_17,
        persisted_count=var_20,
        target_csv_path=var_21,
        issues=True,
    )
    assert var_22 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_23 = 1890
    assert var_23 == 1890
    var_24 = '|,SN["='
    assert var_24 == '|,SN["='
    var_25 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_23,
        city_count=False,
        area_count=var_23,
        postcode_count=var_23,
        persisted_count=var_23,
        target_csv_path=var_24,
        issues=-1,
    )
    assert var_25 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_26 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_26 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_27 = -2581
    assert var_27 == -2581
    var_28 = 676
    assert var_28 == 676
    var_29 = location_extractor_.load_properties_csv()
    var_30 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_26,
        missing_count=var_27,
        city_count=var_27,
        area_count=None,
        postcode_count=var_28,
        persisted_count=var_27,
        target_csv_path=b"\x8ez=",
        updated_records=var_29,
    )
    assert var_30 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_31 = 3
    assert var_31 == 3
    var_32 = "items"
    assert var_32 == "items"
    var_33 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_31,
        missing_count=var_15,
        city_count=var_16,
        area_count=var_20,
        postcode_count=var_1,
        persisted_count=var_18,
        target_csv_path=var_32,
        updated_records=True,
    )
    assert var_33 == LocationExtractionResult(
        total_records=set(),
        extracted_count=3,
        missing_count=LocationIssue(
            index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
        ),
        city_count=-1995,
        area_count=0,
        postcode_count='zh";uL9\x0b-ACLB',
        persisted_count=2871,
        target_csv_path="items",
        updated_records=True,
        issues=[],
    )


def test_43():
    var_0 = 1890
    assert var_0 == 1890
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = '|,SN["='
    assert var_1 == '|,SN["='
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_0,
        city_count=False,
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=var_0,
        target_csv_path=var_1,
        issues=-1,
    )
    assert var_2 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_3 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_3 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_4 = -2581
    assert var_4 == -2581
    var_5 = 676
    assert var_5 == 676
    var_6 = location_extractor_.load_properties_csv()
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_3,
        missing_count=var_4,
        city_count=var_4,
        area_count=None,
        postcode_count=var_5,
        persisted_count=var_4,
        target_csv_path=b"\x8ez=",
        updated_records=var_6,
    )
    assert var_7 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_8 = -3603
    assert var_8 == -3603
    var_9 = lambda *args, **kwargs: "HaP7"
    var_10 = "9"
    assert var_10 == "9"
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_8,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_9,
        target_csv_path=var_10,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_11, location_extractor_.LocationExtractionResult)
    assert var_11.total_records is False
    assert var_11.extracted_count == (-69.462 + 2325j)
    assert var_11.missing_count == -3603
    assert var_11.city_count == ()
    assert var_11.area_count == [-125]
    assert var_11.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_11.target_csv_path == "9"
    assert var_11.updated_records == []
    assert var_11.issues == b"\xeaU\x06I"
    var_12 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_12 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_13 = 'zh";uL9\x0b-ACLB'
    assert var_13 == 'zh";uL9\x0b-ACLB'
    var_14 = "Manchester8apartment"
    assert var_14 == "Manchester8apartment"
    var_15 = location_extractor_.ExtractedLocation(raw_location=var_13, city=var_14)
    assert var_15 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_16 = bytes
    var_17 = -3773
    assert var_17 == -3773
    var_18 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_16,
        persisted_count=var_17,
        target_csv_path=var_16,
        updated_records=var_16,
    )
    assert isinstance(var_18, location_extractor_.LocationExtractionResult)
    assert var_18.total_records is True
    assert var_18.extracted_count == ()
    assert var_18.missing_count == 2
    assert (
        var_18.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_18.area_count == "MOCK_COLLECT_"
    assert var_18.persisted_count == -3773
    assert var_18.issues == []
    var_19 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_19 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_20 = 70
    assert var_20 == 70
    var_21 = "BS"
    assert var_21 == "BS"
    var_22 = "Filter by source type ("
    assert var_22 == "Filter by source type ("
    var_23 = location_extractor_.LocationIssue(
        index=var_20,
        property_id=var_21,
        issue_type=None,
        raw_location=var_21,
        reason=var_22,
    )
    assert var_23 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_24 = -1995
    assert var_24 == -1995
    var_25 = 3
    assert var_25 == 3
    var_26 = 2871
    assert var_26 == 2871
    var_27 = 3
    assert var_27 == 3
    var_28 = 0
    assert var_28 == 0
    var_29 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_29
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_30 = location_extractor_.LocationExtractionResult(
        total_records=var_24,
        extracted_count=False,
        missing_count=var_25,
        city_count=var_26,
        area_count=var_27,
        postcode_count=var_25,
        persisted_count=var_28,
        target_csv_path=var_29,
        issues=True,
    )
    assert var_30 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_31 = 0
    assert var_31 == 0
    var_32 = 1713
    assert var_32 == 1713
    var_33 = "L!vdjZ/6CKKdb"
    assert var_33 == "L!vdjZ/6CKKdb"
    var_34 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_31,
        area_count=var_31,
        postcode_count=var_32,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_33,
    )
    assert var_34 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_35 = location_extractor_.format_location_extraction_report(result=var_34)
    assert (
        var_35
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_36 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_36 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_37 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_37 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_38 = 'zh";uL9\x0b-ACLB'
    assert var_38 == 'zh";uL9\x0b-ACLB'
    var_39 = "Manchester8apartment"
    assert var_39 == "Manchester8apartment"
    var_40 = location_extractor_.ExtractedLocation(raw_location=var_38, city=var_39)
    assert var_40 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_41 = location_extractor_.ExtractedLocation(raw_location=var_38)
    assert var_41 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_42 = "  - With City      : "
    assert var_42 == "  - With City      : "
    var_43 = location_extractor_.LocationExtractionResult(
        total_records=var_17,
        extracted_count=var_8,
        missing_count=var_0,
        city_count=var_30,
        area_count=var_17,
        postcode_count=var_28,
        persisted_count=var_7,
        target_csv_path=var_42,
        issues=1.03,
    )
    assert var_43 == LocationExtractionResult(
        total_records=-3773,
        extracted_count=-3603,
        missing_count=1890,
        city_count=LocationExtractionResult(
            total_records=-1995,
            extracted_count=False,
            missing_count=3,
            city_count=2871,
            area_count=3,
            postcode_count=3,
            persisted_count=0,
            target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
            updated_records=[],
            issues=True,
        ),
        area_count=-3773,
        postcode_count=0,
        persisted_count=LocationExtractionResult(
            total_records=set(),
            extracted_count=LocationIssue(
                index=b"+7\xfe",
                property_id=b"\x92\xec\x1b",
                issue_type=".2\nUpdated source '",
                raw_location=6140.26,
                reason=0.0,
            ),
            missing_count=-2581,
            city_count=-2581,
            area_count=None,
            postcode_count=676,
            persisted_count=-2581,
            target_csv_path=b"\x8ez=",
            updated_records=[],
            issues=[],
        ),
        target_csv_path="  - With City      : ",
        updated_records=[],
        issues=1.03,
    )


def test_44():
    var_0 = 0
    assert var_0 == 0
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 1713
    assert var_1 == 1713
    var_2 = "L!vdjZ/6CKKdb"
    assert var_2 == "L!vdjZ/6CKKdb"
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_0,
        area_count=var_0,
        postcode_count=var_1,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_4 = location_extractor_.format_location_extraction_report(result=var_3)
    assert (
        var_4
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_6 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_7 = 'zh";uL9\x0b-ACLB'
    assert var_7 == 'zh";uL9\x0b-ACLB'
    var_8 = "Manchester8apartment"
    assert var_8 == "Manchester8apartment"
    var_9 = location_extractor_.ExtractedLocation(raw_location=var_7, city=var_8)
    assert var_9 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_10 = location_extractor_.ExtractedLocation(raw_location=var_7)
    assert var_10 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_11 = 1
    assert var_11 == 1
    var_12 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_12
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_13 = location_extractor_.load_properties_csv()
    var_14 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_11,
        missing_count=var_11,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_11,
        postcode_count=var_11,
        persisted_count=[True, -657.18],
        target_csv_path=var_12,
        updated_records=var_13,
    )
    assert var_14 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = 'zh";uL9\x0b-ACLB'
    assert var_16 == 'zh";uL9\x0b-ACLB'
    var_17 = "Manchester8apartment"
    assert var_17 == "Manchester8apartment"
    var_18 = location_extractor_.ExtractedLocation(raw_location=var_16, city=var_17)
    assert var_18 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_19 = location_extractor_.load_properties_csv()
    var_20 = False
    assert var_20 is False
    var_21 = location_extractor_.extract_locations_from_records(
        records=var_19, include_component_columns=var_20
    )
    assert var_21 == LocationExtractionResult(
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
    var_22 = lambda *args, **kwargs: ".pqx+OQAVRQ%C\rp^O6"
    var_23 = location_extractor_.LocationIssue(
        index=var_1,
        property_id="missing",
        issue_type=var_22,
        raw_location=complex(-1855.714, -3597.1),
        reason=var_9,
    )
    assert isinstance(var_23, location_extractor_.LocationIssue)
    assert var_23.index == 1713
    assert var_23.property_id == "missing"
    assert var_23.raw_location == (-1855.714 - 3597.1j)
    assert var_23.reason == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )


def test_45():
    var_0 = 5
    assert var_0 == 5
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "sI"
    assert var_1 == "sI"
    var_2 = location_extractor_.LocationIssue(
        index=var_0, property_id=2039, issue_type=var_1, raw_location={}, reason=var_1
    )
    assert var_2 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_3 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_3 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    location_extractor_.extract_location_details(raw_location=var_2)


def test_46():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_6 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_7 = 'zh";uL9\x0b-ACLB'
    assert var_7 == 'zh";uL9\x0b-ACLB'
    var_8 = "Manchester8apartment"
    assert var_8 == "Manchester8apartment"
    var_9 = location_extractor_.ExtractedLocation(raw_location=var_7, city=var_8)
    assert var_9 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_10 = location_extractor_.ExtractedLocation(raw_location=var_7)
    assert var_10 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_11 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_11 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_12 = 'zh";uL9\x0b-ACLB'
    assert var_12 == 'zh";uL9\x0b-ACLB'
    var_13 = "Manchester8apartment"
    assert var_13 == "Manchester8apartment"
    var_14 = location_extractor_.ExtractedLocation(raw_location=var_12, city=var_13)
    assert var_14 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_15 = 1890
    assert var_15 == 1890
    var_16 = '|,SN["='
    assert var_16 == '|,SN["='
    var_17 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_15,
        city_count=False,
        area_count=var_15,
        postcode_count=var_15,
        persisted_count=var_15,
        target_csv_path=var_16,
        issues=-1,
    )
    assert var_17 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_18 = 1
    assert var_18 == 1
    var_19 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_19
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_20 = location_extractor_.load_properties_csv()
    var_21 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_18,
        missing_count=var_18,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_18,
        postcode_count=var_18,
        persisted_count=[True, -657.18],
        target_csv_path=var_19,
        updated_records=var_20,
    )
    assert var_21 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_9.__eq__(other=None)


def test_47():
    var_0 = repr
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    location_extractor_.extract_location_details(raw_location=var_0)
    var_2 = location_extractor_.ExtractedLocation(raw_location=var_0, postcode=var_0)
    assert isinstance(var_2, location_extractor_.ExtractedLocation)
    assert var_2.city == ""
    assert var_2.area == ""
    assert var_2.formatted_location == ""
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_48():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_5 = 0
    assert var_5 == 0
    var_6 = 1713
    assert var_6 == 1713
    var_7 = "L!vdjZ/6CKKdb"
    assert var_7 == "L!vdjZ/6CKKdb"
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_5,
        area_count=var_5,
        postcode_count=var_6,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_7,
    )
    assert var_8 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_9 = location_extractor_.format_location_extraction_report(result=var_8)
    assert (
        var_9
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_10 = location_extractor_.ExtractedLocation
    var_11 = location_extractor_.LocationIssue(
        index=var_2, property_id=var_10, issue_type={}, raw_location=[], reason=var_9
    )
    assert isinstance(var_11, location_extractor_.LocationIssue)
    assert var_11.index == 676
    assert var_11.issue_type == {}
    assert var_11.raw_location == []
    assert (
        var_11.reason
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )


def test_49():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = -2581
    assert var_2 == -2581
    var_3 = 676
    assert var_3 == 676
    var_4 = location_extractor_.load_properties_csv()
    var_5 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_1,
        missing_count=var_2,
        city_count=var_2,
        area_count=None,
        postcode_count=var_3,
        persisted_count=var_2,
        target_csv_path=b"\x8ez=",
        updated_records=var_4,
    )
    assert var_5 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_6 = repr
    location_extractor_.extract_location_details(raw_location=var_6)
    var_8 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_8 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_9 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_9 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_10 = 'zh";uL9\x0b-ACLB'
    assert var_10 == 'zh";uL9\x0b-ACLB'
    var_11 = "Manchester8apartment"
    assert var_11 == "Manchester8apartment"
    var_12 = location_extractor_.ExtractedLocation(raw_location=var_10, city=var_11)
    assert var_12 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_13 = location_extractor_.ExtractedLocation(raw_location=var_10)
    assert var_13 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_14 = bytes
    var_15 = -3773
    assert var_15 == -3773
    var_16 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_14,
        persisted_count=var_15,
        target_csv_path=var_14,
        updated_records=var_14,
    )
    assert isinstance(var_16, location_extractor_.LocationExtractionResult)
    assert var_16.total_records is True
    assert var_16.extracted_count == ()
    assert var_16.missing_count == 2
    assert (
        var_16.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_16.area_count == "MOCK_COLLECT_"
    assert var_16.persisted_count == -3773
    assert var_16.issues == []
    var_17 = 5
    assert var_17 == 5
    var_18 = "sI"
    assert var_18 == "sI"
    var_19 = location_extractor_.LocationIssue(
        index=var_17,
        property_id=2039,
        issue_type=var_18,
        raw_location={},
        reason=var_18,
    )
    assert var_19 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_20 = "Location ["
    assert var_20 == "Location ["
    var_21 = location_extractor_.ExtractedLocation(
        raw_location=("", -2388.32, "gu;9Z,"), city=var_20, postcode=var_14
    )
    assert isinstance(var_21, location_extractor_.ExtractedLocation)
    assert var_21.raw_location == ("", -2388.32, "gu;9Z,")
    assert var_21.city == "Location ["
    assert var_21.area == ""
    assert var_21.formatted_location == ""


def test_50():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = 0
    assert var_4 == 0
    var_5 = 1713
    assert var_5 == 1713
    var_6 = "L!vdjZ/6CKKdb"
    assert var_6 == "L!vdjZ/6CKKdb"
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_4,
        area_count=var_4,
        postcode_count=var_5,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_6,
    )
    assert var_7 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_8 = location_extractor_.format_location_extraction_report(result=var_7)
    assert (
        var_8
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_9 = repr
    location_extractor_.extract_location_details(raw_location=var_9)
    var_11 = location_extractor_.ExtractedLocation(raw_location=var_9, postcode=var_9)
    assert isinstance(var_11, location_extractor_.ExtractedLocation)
    assert var_11.city == ""
    assert var_11.area == ""
    assert var_11.formatted_location == ""
    var_12 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_12 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_13 = 'zh";uL9\x0b-ACLB'
    assert var_13 == 'zh";uL9\x0b-ACLB'
    var_14 = "Manchester8apartment"
    assert var_14 == "Manchester8apartment"
    var_15 = location_extractor_.ExtractedLocation(raw_location=var_13, city=var_14)
    assert var_15 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_16 = location_extractor_.load_properties_csv()
    var_17 = False
    assert var_17 is False
    var_18 = location_extractor_.extract_locations_from_records(
        records=var_16, include_component_columns=var_17
    )
    assert var_18 == LocationExtractionResult(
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
    var_19 = "+"
    assert var_19 == "+"
    var_20 = location_extractor_.ExtractedLocation(
        raw_location=var_14, formatted_location=var_19
    )
    assert var_20 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_21 = 1
    assert var_21 == 1
    var_22 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_22
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_23 = location_extractor_.load_properties_csv()
    var_24 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_21,
        missing_count=var_21,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_21,
        postcode_count=var_21,
        persisted_count=[True, -657.18],
        target_csv_path=var_22,
        updated_records=var_23,
    )
    assert var_24 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_25 = 1890
    assert var_25 == 1890
    var_26 = '|,SN["='
    assert var_26 == '|,SN["='
    var_27 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_25,
        city_count=False,
        area_count=var_25,
        postcode_count=var_25,
        persisted_count=var_25,
        target_csv_path=var_26,
        issues=-1,
    )
    assert var_27 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_28 = -1995
    assert var_28 == -1995
    var_29 = 3
    assert var_29 == 3
    var_30 = 2871
    assert var_30 == 2871
    var_31 = 3
    assert var_31 == 3
    var_32 = 0
    assert var_32 == 0
    var_33 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_33
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_34 = location_extractor_.LocationExtractionResult(
        total_records=var_28,
        extracted_count=False,
        missing_count=var_29,
        city_count=var_30,
        area_count=var_31,
        postcode_count=var_29,
        persisted_count=var_32,
        target_csv_path=var_33,
        issues=True,
    )
    assert var_34 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_35 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_35 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_36 = 'zh";uL9\x0b-ACLB'
    assert var_36 == 'zh";uL9\x0b-ACLB'
    var_37 = "Manchester8apartment"
    assert var_37 == "Manchester8apartment"
    var_38 = location_extractor_.ExtractedLocation(raw_location=var_36, city=var_37)
    assert var_38 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_39 = location_extractor_.load_properties_csv()
    var_40 = False
    assert var_40 is False
    var_41 = location_extractor_.extract_locations_from_records(
        records=var_39, include_component_columns=var_40
    )
    assert var_41 == LocationExtractionResult(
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
    var_42 = 5
    assert var_42 == 5
    var_43 = "sI"
    assert var_43 == "sI"
    var_44 = location_extractor_.LocationIssue(
        index=var_42,
        property_id=2039,
        issue_type=var_43,
        raw_location={},
        reason=var_43,
    )
    assert var_44 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_35.__eq__(other=set())


def test_51():
    var_0 = bytes
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -3773
    assert var_1 == -3773
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_0,
        persisted_count=var_1,
        target_csv_path=var_0,
        updated_records=var_0,
    )
    assert isinstance(var_2, location_extractor_.LocationExtractionResult)
    assert var_2.total_records is True
    assert var_2.extracted_count == ()
    assert var_2.missing_count == 2
    assert (
        var_2.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_2.area_count == "MOCK_COLLECT_"
    assert var_2.persisted_count == -3773
    assert var_2.issues == []
    var_3 = 10000
    assert var_3 == 10000
    var_4 = 90
    assert var_4 == 90
    var_5 = -839
    assert var_5 == -839
    var_6 = "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    assert var_6 == "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=var_3,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=var_3,
        city_count=var_3,
        area_count=var_4,
        postcode_count=var_5,
        persisted_count=var_4,
        target_csv_path=var_6,
    )
    assert var_7 == LocationExtractionResult(
        total_records=10000,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=10000,
        city_count=10000,
        area_count=90,
        postcode_count=-839,
        persisted_count=90,
        target_csv_path="\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at",
        updated_records=[],
        issues=[],
    )


def test_52():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = "+"
    assert var_7 == "+"
    var_8 = location_extractor_.ExtractedLocation(
        raw_location=var_2, formatted_location=var_7
    )
    assert var_8 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_9 = bytes
    var_10 = -3773
    assert var_10 == -3773
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_9,
        persisted_count=var_10,
        target_csv_path=var_9,
        updated_records=var_9,
    )
    assert isinstance(var_11, location_extractor_.LocationExtractionResult)
    assert var_11.total_records is True
    assert var_11.extracted_count == ()
    assert var_11.missing_count == 2
    assert (
        var_11.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_11.area_count == "MOCK_COLLECT_"
    assert var_11.persisted_count == -3773
    assert var_11.issues == []
    var_12 = 10000
    assert var_12 == 10000
    var_13 = 90
    assert var_13 == 90
    var_14 = -839
    assert var_14 == -839
    var_15 = "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    assert var_15 == "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    var_16 = location_extractor_.LocationExtractionResult(
        total_records=var_12,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=var_12,
        city_count=var_12,
        area_count=var_13,
        postcode_count=var_14,
        persisted_count=var_13,
        target_csv_path=var_15,
    )
    assert var_16 == LocationExtractionResult(
        total_records=10000,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=10000,
        city_count=10000,
        area_count=90,
        postcode_count=-839,
        persisted_count=90,
        target_csv_path="\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at",
        updated_records=[],
        issues=[],
    )
    var_17 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_17 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_18 = 70
    assert var_18 == 70
    var_19 = "BS"
    assert var_19 == "BS"
    var_20 = "Filter by source type ("
    assert var_20 == "Filter by source type ("
    var_21 = location_extractor_.LocationIssue(
        index=var_18,
        property_id=var_19,
        issue_type=None,
        raw_location=var_19,
        reason=var_20,
    )
    assert var_21 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_22 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_22 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_23 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_23 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_24 = 'zh";uL9\x0b-ACLB'
    assert var_24 == 'zh";uL9\x0b-ACLB'
    var_25 = "Manchester8apartment"
    assert var_25 == "Manchester8apartment"
    var_26 = location_extractor_.ExtractedLocation(raw_location=var_24, city=var_25)
    assert var_26 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_27 = location_extractor_.ExtractedLocation(raw_location=var_24)
    assert var_27 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_28 = bytes
    var_29 = -3773
    assert var_29 == -3773
    var_30 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_28,
        persisted_count=var_29,
        target_csv_path=var_28,
        updated_records=var_28,
    )
    assert isinstance(var_30, location_extractor_.LocationExtractionResult)
    assert var_30.total_records is True
    assert var_30.extracted_count == ()
    assert var_30.missing_count == 2
    assert (
        var_30.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_30.area_count == "MOCK_COLLECT_"
    assert var_30.persisted_count == -3773
    assert var_30.issues == []
    var_31 = 2834
    assert var_31 == 2834
    var_32 = "@=a-ZoV5eWd; c{GH\tk"
    assert var_32 == "@=a-ZoV5eWd; c{GH\tk"
    var_33 = location_extractor_.LocationIssue(
        index=var_31,
        property_id=b"\xd3h\x9bP\xd8\xfc6$\xaac\xa7\x95\xc5T\xc8(y\xb6",
        issue_type=var_20,
        raw_location=var_29,
        reason=var_32,
    )
    assert var_33 == LocationIssue(
        index=2834,
        property_id=b"\xd3h\x9bP\xd8\xfc6$\xaac\xa7\x95\xc5T\xc8(y\xb6",
        issue_type="Filter by source type (",
        raw_location=-3773,
        reason="@=a-ZoV5eWd; c{GH\tk",
    )


def test_53():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_7 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_8 = 'zh";uL9\x0b-ACLB'
    assert var_8 == 'zh";uL9\x0b-ACLB'
    var_9 = "Manchester8apartment"
    assert var_9 == "Manchester8apartment"
    var_10 = location_extractor_.ExtractedLocation(raw_location=var_8, city=var_9)
    assert var_10 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_11 = location_extractor_.load_properties_csv()
    var_12 = False
    assert var_12 is False
    var_13 = location_extractor_.extract_locations_from_records(
        records=var_11, include_component_columns=var_12
    )
    assert var_13 == LocationExtractionResult(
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
    var_14 = "+"
    assert var_14 == "+"
    var_15 = location_extractor_.ExtractedLocation(
        raw_location=var_9, formatted_location=var_14
    )
    assert var_15 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_16 = 1
    assert var_16 == 1
    var_17 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_17
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_18 = location_extractor_.load_properties_csv()
    var_19 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_16,
        missing_count=var_16,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_16,
        postcode_count=var_16,
        persisted_count=[True, -657.18],
        target_csv_path=var_17,
        updated_records=var_18,
    )
    assert var_19 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_20 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_20 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_21 = -2581
    assert var_21 == -2581
    var_22 = 676
    assert var_22 == 676
    var_23 = location_extractor_.load_properties_csv()
    var_24 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_20,
        missing_count=var_21,
        city_count=var_21,
        area_count=None,
        postcode_count=var_22,
        persisted_count=var_21,
        target_csv_path=b"\x8ez=",
        updated_records=var_23,
    )
    assert var_24 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_25 = repr
    location_extractor_.extract_location_details(raw_location=var_25)
    var_27 = location_extractor_.ExtractedLocation(raw_location=var_25, postcode=var_25)
    assert isinstance(var_27, location_extractor_.ExtractedLocation)
    assert var_27.city == ""
    assert var_27.area == ""
    assert var_27.formatted_location == ""
    var_28 = bytes
    var_29 = -3773
    assert var_29 == -3773
    var_30 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_28,
        persisted_count=var_29,
        target_csv_path=var_28,
        updated_records=var_28,
    )
    assert isinstance(var_30, location_extractor_.LocationExtractionResult)
    assert var_30.total_records is True
    assert var_30.extracted_count == ()
    assert var_30.missing_count == 2
    assert (
        var_30.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_30.area_count == "MOCK_COLLECT_"
    assert var_30.persisted_count == -3773
    assert var_30.issues == []
    var_31 = -1995
    assert var_31 == -1995
    var_32 = 3
    assert var_32 == 3
    var_33 = 2871
    assert var_33 == 2871
    var_34 = 3
    assert var_34 == 3
    var_35 = 0
    assert var_35 == 0
    var_36 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_36
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_37 = location_extractor_.LocationExtractionResult(
        total_records=var_31,
        extracted_count=False,
        missing_count=var_32,
        city_count=var_33,
        area_count=var_34,
        postcode_count=var_32,
        persisted_count=var_35,
        target_csv_path=var_36,
        issues=True,
    )
    assert var_37 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_38 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_38 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_39 = -2581
    assert var_39 == -2581
    var_40 = 676
    assert var_40 == 676
    var_41 = location_extractor_.load_properties_csv()
    var_42 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_38,
        missing_count=var_39,
        city_count=var_39,
        area_count=None,
        postcode_count=var_40,
        persisted_count=var_39,
        target_csv_path=b"\x8ez=",
        updated_records=var_41,
    )
    assert var_42 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_43 = -3603
    assert var_43 == -3603
    var_44 = lambda *args, **kwargs: "HaP7"
    var_45 = "9"
    assert var_45 == "9"
    var_46 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_43,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_44,
        target_csv_path=var_45,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_46, location_extractor_.LocationExtractionResult)
    assert var_46.total_records is False
    assert var_46.extracted_count == (-69.462 + 2325j)
    assert var_46.missing_count == -3603
    assert var_46.city_count == ()
    assert var_46.area_count == [-125]
    assert var_46.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_46.target_csv_path == "9"
    assert var_46.updated_records == []
    assert var_46.issues == b"\xeaU\x06I"
    var_47 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_47 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_48 = 'zh";uL9\x0b-ACLB'
    assert var_48 == 'zh";uL9\x0b-ACLB'
    var_49 = "Manchester8apartment"
    assert var_49 == "Manchester8apartment"
    var_50 = location_extractor_.ExtractedLocation(raw_location=var_48, city=var_49)
    assert var_50 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_47.__eq__(other=var_49)


def test_54():
    var_0 = 2
    assert var_0 == 2
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol"
    assert (
        var_1
        == "Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol"
    )
    var_2 = location_extractor_.LocationIssue(
        index=var_0,
        property_id=(-57.79,),
        issue_type=var_1,
        raw_location=var_1,
        reason=var_1,
    )
    assert var_2 == LocationIssue(
        index=2,
        property_id=(-57.79,),
        issue_type="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
        raw_location="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
        reason="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
    )
    var_2.__eq__(other=var_1)


def test_55():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = -2581
    assert var_6 == -2581
    var_7 = 676
    assert var_7 == 676
    var_8 = location_extractor_.load_properties_csv()
    var_9 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_5,
        missing_count=var_6,
        city_count=var_6,
        area_count=None,
        postcode_count=var_7,
        persisted_count=var_6,
        target_csv_path=b"\x8ez=",
        updated_records=var_8,
    )
    assert var_9 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_10 = -3603
    assert var_10 == -3603
    var_11 = lambda *args, **kwargs: "HaP7"
    var_12 = "9"
    assert var_12 == "9"
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_10,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_11,
        target_csv_path=var_12,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_13, location_extractor_.LocationExtractionResult)
    assert var_13.total_records is False
    assert var_13.extracted_count == (-69.462 + 2325j)
    assert var_13.missing_count == -3603
    assert var_13.city_count == ()
    assert var_13.area_count == [-125]
    assert var_13.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_13.target_csv_path == "9"
    assert var_13.updated_records == []
    assert var_13.issues == b"\xeaU\x06I"
    var_14 = bytes
    var_15 = -3773
    assert var_15 == -3773
    var_16 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_14,
        persisted_count=var_15,
        target_csv_path=var_14,
        updated_records=var_14,
    )
    assert isinstance(var_16, location_extractor_.LocationExtractionResult)
    assert var_16.total_records is True
    assert var_16.extracted_count == ()
    assert var_16.missing_count == 2
    assert (
        var_16.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_16.area_count == "MOCK_COLLECT_"
    assert var_16.persisted_count == -3773
    assert var_16.issues == []
    var_17 = 10000
    assert var_17 == 10000
    var_18 = 90
    assert var_18 == 90
    var_19 = -839
    assert var_19 == -839
    var_20 = "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    assert var_20 == "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    var_21 = location_extractor_.LocationExtractionResult(
        total_records=var_17,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=var_17,
        city_count=var_17,
        area_count=var_18,
        postcode_count=var_19,
        persisted_count=var_18,
        target_csv_path=var_20,
    )
    assert var_21 == LocationExtractionResult(
        total_records=10000,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=10000,
        city_count=10000,
        area_count=90,
        postcode_count=-839,
        persisted_count=90,
        target_csv_path="\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at",
        updated_records=[],
        issues=[],
    )
    var_22 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_22 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_23 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_23 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_24 = -2581
    assert var_24 == -2581
    var_25 = 676
    assert var_25 == 676
    var_26 = location_extractor_.load_properties_csv()
    var_27 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_23,
        missing_count=var_24,
        city_count=var_24,
        area_count=None,
        postcode_count=var_25,
        persisted_count=var_24,
        target_csv_path=b"\x8ez=",
        updated_records=var_26,
    )
    assert var_27 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_28 = 1890
    assert var_28 == 1890
    var_29 = '|,SN["='
    assert var_29 == '|,SN["='
    var_30 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_28,
        city_count=False,
        area_count=var_28,
        postcode_count=var_28,
        persisted_count=var_28,
        target_csv_path=var_29,
        issues=-1,
    )
    assert var_30 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_31 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_31 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_32 = 'zh";uL9\x0b-ACLB'
    assert var_32 == 'zh";uL9\x0b-ACLB'
    var_33 = "Manchester8apartment"
    assert var_33 == "Manchester8apartment"
    var_34 = location_extractor_.ExtractedLocation(raw_location=var_32, city=var_33)
    assert var_34 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_35 = bytes
    var_36 = -3773
    assert var_36 == -3773
    var_37 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_35,
        persisted_count=var_36,
        target_csv_path=var_35,
        updated_records=var_35,
    )
    assert isinstance(var_37, location_extractor_.LocationExtractionResult)
    assert var_37.total_records is True
    assert var_37.extracted_count == ()
    assert var_37.missing_count == 2
    assert (
        var_37.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_37.area_count == "MOCK_COLLECT_"
    assert var_37.persisted_count == -3773
    assert var_37.issues == []
    var_38 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_38 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_39 = 'zh";uL9\x0b-ACLB'
    assert var_39 == 'zh";uL9\x0b-ACLB'
    var_40 = "Manchester8apartment"
    assert var_40 == "Manchester8apartment"
    var_41 = location_extractor_.ExtractedLocation(raw_location=var_39, city=var_40)
    assert var_41 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_42 = location_extractor_.load_properties_csv()
    var_43 = False
    assert var_43 is False
    var_44 = location_extractor_.extract_locations_from_records(
        records=var_42, include_component_columns=var_43
    )
    assert var_44 == LocationExtractionResult(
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
    var_45 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_45 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_46 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_46 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_47 = 'zh";uL9\x0b-ACLB'
    assert var_47 == 'zh";uL9\x0b-ACLB'
    var_48 = "Manchester8apartment"
    assert var_48 == "Manchester8apartment"
    var_49 = location_extractor_.ExtractedLocation(raw_location=var_47, city=var_48)
    assert var_49 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_50 = location_extractor_.ExtractedLocation(raw_location=var_47)
    assert var_50 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_51 = 90
    assert var_51 == 90
    var_52 = location_extractor_.LocationExtractionResult(
        total_records=var_51,
        extracted_count=var_14,
        missing_count=False,
        city_count=var_15,
        area_count=var_1,
        postcode_count=var_51,
        persisted_count=var_6,
        target_csv_path=var_12,
    )
    assert isinstance(var_52, location_extractor_.LocationExtractionResult)
    assert var_52.total_records == 90
    assert var_52.missing_count is False
    assert var_52.city_count == -3773
    assert var_52.area_count == 70
    assert var_52.postcode_count == 90
    assert var_52.persisted_count == -2581
    assert var_52.target_csv_path == "9"
    assert var_52.updated_records == []
    assert var_52.issues == []


def test_56():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_7 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_8 = 70
    assert var_8 == 70
    var_9 = "BS"
    assert var_9 == "BS"
    var_10 = "Filter by source type ("
    assert var_10 == "Filter by source type ("
    var_11 = location_extractor_.LocationIssue(
        index=var_8,
        property_id=var_9,
        issue_type=None,
        raw_location=var_9,
        reason=var_10,
    )
    assert var_11 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_12 = -1995
    assert var_12 == -1995
    var_13 = 3
    assert var_13 == 3
    var_14 = 2871
    assert var_14 == 2871
    var_15 = 3
    assert var_15 == 3
    var_16 = 0
    assert var_16 == 0
    var_17 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_17
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_18 = location_extractor_.LocationExtractionResult(
        total_records=var_12,
        extracted_count=False,
        missing_count=var_13,
        city_count=var_14,
        area_count=var_15,
        postcode_count=var_13,
        persisted_count=var_16,
        target_csv_path=var_17,
        issues=True,
    )
    assert var_18 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_19 = 2
    assert var_19 == 2
    var_20 = "Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol"
    assert (
        var_20
        == "Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol"
    )
    var_21 = location_extractor_.LocationIssue(
        index=var_19,
        property_id=(-57.79,),
        issue_type=var_20,
        raw_location=var_20,
        reason=var_20,
    )
    assert var_21 == LocationIssue(
        index=2,
        property_id=(-57.79,),
        issue_type="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
        raw_location="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
        reason="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
    )
    var_21.__eq__(other=var_20)
    var_23 = lambda *args, **kwargs: -2209
    var_24 = location_extractor_.ExtractedLocation(
        raw_location=var_23, postcode="^1*\x0bCII|@"
    )
    assert isinstance(var_24, location_extractor_.ExtractedLocation)
    assert var_24.city == ""
    assert var_24.area == ""
    assert var_24.postcode == "^1*\x0bCII|@"
    assert var_24.formatted_location == ""


def test_57():
    var_0 = "w[MISSING"
    assert var_0 == "w[MISSING"
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.ExtractedLocation(
        raw_location=True, city=None, area=False, postcode=var_0
    )
    assert var_1 == ExtractedLocation(
        raw_location=True,
        city=None,
        area=False,
        postcode="w[MISSING",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_58():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_1
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_2 = location_extractor_.load_properties_csv()
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_0,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=[True, -657.18],
        target_csv_path=var_1,
        updated_records=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_4 = 130
    assert var_4 == 130
    var_5 = 193
    assert var_5 == 193
    var_6 = -1877
    assert var_6 == -1877
    var_7 = 1793
    assert var_7 == 1793
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=var_3,
        extracted_count=var_4,
        missing_count={},
        city_count=var_5,
        area_count=var_6,
        postcode_count=var_5,
        persisted_count=var_7,
        target_csv_path=var_2,
    )
    assert var_8 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )


def test_59():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_1
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_2 = location_extractor_.load_properties_csv()
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_0,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=[True, -657.18],
        target_csv_path=var_1,
        updated_records=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_4 = 130
    assert var_4 == 130
    var_5 = 193
    assert var_5 == 193
    var_6 = -1877
    assert var_6 == -1877
    var_7 = 1793
    assert var_7 == 1793
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=var_3,
        extracted_count=var_4,
        missing_count={},
        city_count=var_5,
        area_count=var_6,
        postcode_count=var_5,
        persisted_count=var_7,
        target_csv_path=var_2,
    )
    assert var_8 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )
    var_9 = 0
    assert var_9 == 0
    var_10 = 1713
    assert var_10 == 1713
    var_11 = "L!vdjZ/6CKKdb"
    assert var_11 == "L!vdjZ/6CKKdb"
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_9,
        area_count=var_9,
        postcode_count=var_10,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_13 = location_extractor_.format_location_extraction_report(result=var_12)
    assert (
        var_13
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_14 = "w[MISSING"
    assert var_14 == "w[MISSING"
    var_15 = location_extractor_.ExtractedLocation(
        raw_location=True, city=None, area=False, postcode=var_14
    )
    assert var_15 == ExtractedLocation(
        raw_location=True,
        city=None,
        area=False,
        postcode="w[MISSING",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_16 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_16 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_17 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_17 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_18 = 'zh";uL9\x0b-ACLB'
    assert var_18 == 'zh";uL9\x0b-ACLB'
    var_19 = "Manchester8apartment"
    assert var_19 == "Manchester8apartment"
    var_20 = location_extractor_.ExtractedLocation(raw_location=var_18, city=var_19)
    assert var_20 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_21 = location_extractor_.ExtractedLocation(raw_location=var_18)
    assert var_21 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_22 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_22 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_23 = -2581
    assert var_23 == -2581
    var_24 = 676
    assert var_24 == 676
    var_25 = location_extractor_.load_properties_csv()
    var_26 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_22,
        missing_count=var_23,
        city_count=var_23,
        area_count=None,
        postcode_count=var_24,
        persisted_count=var_23,
        target_csv_path=b"\x8ez=",
        updated_records=var_25,
    )
    assert var_26 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_15.__eq__(other=var_5)


def test_60():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = "+"
    assert var_7 == "+"
    var_8 = location_extractor_.ExtractedLocation(
        raw_location=var_2, formatted_location=var_7
    )
    assert var_8 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_9 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_9 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_10 = -2581
    assert var_10 == -2581
    var_11 = 676
    assert var_11 == 676
    var_12 = location_extractor_.load_properties_csv()
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_9,
        missing_count=var_10,
        city_count=var_10,
        area_count=None,
        postcode_count=var_11,
        persisted_count=var_10,
        target_csv_path=b"\x8ez=",
        updated_records=var_12,
    )
    assert var_13 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_14 = -3603
    assert var_14 == -3603
    var_15 = lambda *args, **kwargs: "HaP7"
    var_16 = "9"
    assert var_16 == "9"
    var_17 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_14,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_15,
        target_csv_path=var_16,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_17, location_extractor_.LocationExtractionResult)
    assert var_17.total_records is False
    assert var_17.extracted_count == (-69.462 + 2325j)
    assert var_17.missing_count == -3603
    assert var_17.city_count == ()
    assert var_17.area_count == [-125]
    assert var_17.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_17.target_csv_path == "9"
    assert var_17.updated_records == []
    assert var_17.issues == b"\xeaU\x06I"
    var_18 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_18 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_19 = -2581
    assert var_19 == -2581
    var_20 = 676
    assert var_20 == 676
    var_21 = location_extractor_.load_properties_csv()
    var_22 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_18,
        missing_count=var_19,
        city_count=var_19,
        area_count=None,
        postcode_count=var_20,
        persisted_count=var_19,
        target_csv_path=b"\x8ez=",
        updated_records=var_21,
    )
    assert var_22 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_23 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_23 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_24 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_24 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_25 = 'zh";uL9\x0b-ACLB'
    assert var_25 == 'zh";uL9\x0b-ACLB'
    var_26 = "Manchester8apartment"
    assert var_26 == "Manchester8apartment"
    var_27 = location_extractor_.ExtractedLocation(raw_location=var_25, city=var_26)
    assert var_27 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_28 = location_extractor_.ExtractedLocation(raw_location=var_25)
    assert var_28 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_29 = bytes
    var_30 = -3773
    assert var_30 == -3773
    var_31 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_29,
        persisted_count=var_30,
        target_csv_path=var_29,
        updated_records=var_29,
    )
    assert isinstance(var_31, location_extractor_.LocationExtractionResult)
    assert var_31.total_records is True
    assert var_31.extracted_count == ()
    assert var_31.missing_count == 2
    assert (
        var_31.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_31.area_count == "MOCK_COLLECT_"
    assert var_31.persisted_count == -3773
    assert var_31.issues == []
    var_32 = 5
    assert var_32 == 5
    var_33 = "sI"
    assert var_33 == "sI"
    var_34 = location_extractor_.LocationIssue(
        index=var_32,
        property_id=2039,
        issue_type=var_33,
        raw_location={},
        reason=var_33,
    )
    assert var_34 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_35 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_35 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_36 = 'zh";uL9\x0b-ACLB'
    assert var_36 == 'zh";uL9\x0b-ACLB'
    var_37 = "Manchester8apartment"
    assert var_37 == "Manchester8apartment"
    var_38 = location_extractor_.ExtractedLocation(raw_location=var_36, city=var_37)
    assert var_38 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_39 = -1995
    assert var_39 == -1995
    var_40 = 3
    assert var_40 == 3
    var_41 = 2871
    assert var_41 == 2871
    var_42 = 3
    assert var_42 == 3
    var_43 = 0
    assert var_43 == 0
    var_44 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_44
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_45 = location_extractor_.LocationExtractionResult(
        total_records=var_39,
        extracted_count=False,
        missing_count=var_40,
        city_count=var_41,
        area_count=var_42,
        postcode_count=var_40,
        persisted_count=var_43,
        target_csv_path=var_44,
        issues=True,
    )
    assert var_45 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_46 = 1
    assert var_46 == 1
    var_47 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_47
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_48 = location_extractor_.load_properties_csv()
    var_49 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_46,
        missing_count=var_46,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_46,
        postcode_count=var_46,
        persisted_count=[True, -657.18],
        target_csv_path=var_47,
        updated_records=var_48,
    )
    assert var_49 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_50 = 130
    assert var_50 == 130
    var_51 = 193
    assert var_51 == 193
    var_52 = -1877
    assert var_52 == -1877
    var_53 = 1793
    assert var_53 == 1793
    var_54 = location_extractor_.LocationExtractionResult(
        total_records=var_49,
        extracted_count=var_50,
        missing_count={},
        city_count=var_51,
        area_count=var_52,
        postcode_count=var_51,
        persisted_count=var_53,
        target_csv_path=var_48,
    )
    assert var_54 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )
    var_55 = repr
    location_extractor_.extract_location_details(raw_location=var_55)
    var_57 = "RKKFGk!Tix8"
    assert var_57 == "RKKFGk!Tix8"
    var_58 = location_extractor_.ExtractedLocation(raw_location=var_57, postcode=-2238)
    assert var_58 == ExtractedLocation(
        raw_location="RKKFGk!Tix8",
        city="",
        area="",
        postcode=-2238,
        formatted_location="",
    )


def test_61():
    var_0 = location_extractor_.extract_location_details(
        raw_location={"/": ").", "Location": False, "3": True}
    )
    assert var_0 == ExtractedLocation(
        raw_location="{'/': ').', 'Location': False, '3': True}",
        city="'3': True}",
        area="{'/': ' .', 'Location': False",
        postcode="",
        formatted_location="{'/': ' .', 'Location': False, '3': True}",
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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


def test_62():
    var_0 = -1995
    assert var_0 == -1995
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 3
    assert var_1 == 3
    var_2 = 2871
    assert var_2 == 2871
    var_3 = 3
    assert var_3 == 3
    var_4 = 0
    assert var_4 == 0
    var_5 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_5
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=var_0,
        extracted_count=False,
        missing_count=var_1,
        city_count=var_2,
        area_count=var_3,
        postcode_count=var_1,
        persisted_count=var_4,
        target_csv_path=var_5,
        issues=True,
    )
    assert var_6 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_7 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_7 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_8 = 'zh";uL9\x0b-ACLB'
    assert var_8 == 'zh";uL9\x0b-ACLB'
    var_9 = "Manchester8apartment"
    assert var_9 == "Manchester8apartment"
    var_10 = location_extractor_.ExtractedLocation(raw_location=var_8, city=var_9)
    assert var_10 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_11 = location_extractor_.load_properties_csv()
    var_12 = False
    assert var_12 is False
    var_13 = location_extractor_.extract_locations_from_records(
        records=var_11, include_component_columns=var_12
    )
    assert var_13 == LocationExtractionResult(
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
    var_14 = "+"
    assert var_14 == "+"
    var_15 = location_extractor_.ExtractedLocation(
        raw_location=var_9, formatted_location=var_14
    )
    assert var_15 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_16 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_16 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_17 = 'zh";uL9\x0b-ACLB'
    assert var_17 == 'zh";uL9\x0b-ACLB'
    var_18 = "Manchester8apartment"
    assert var_18 == "Manchester8apartment"
    var_19 = location_extractor_.ExtractedLocation(raw_location=var_17, city=var_18)
    assert var_19 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_20 = 5
    assert var_20 == 5
    var_21 = "sI"
    assert var_21 == "sI"
    var_22 = location_extractor_.LocationIssue(
        index=var_20,
        property_id=2039,
        issue_type=var_21,
        raw_location={},
        reason=var_21,
    )
    assert var_22 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_23 = 1
    assert var_23 == 1
    var_24 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_24
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_25 = location_extractor_.load_properties_csv()
    var_26 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_23,
        missing_count=var_23,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_23,
        postcode_count=var_23,
        persisted_count=[True, -657.18],
        target_csv_path=var_24,
        updated_records=var_25,
    )
    assert var_26 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_27 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_27 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_28 = 70
    assert var_28 == 70
    var_29 = "BS"
    assert var_29 == "BS"
    var_30 = "Filter by source type ("
    assert var_30 == "Filter by source type ("
    var_31 = location_extractor_.LocationIssue(
        index=var_28,
        property_id=var_29,
        issue_type=None,
        raw_location=var_29,
        reason=var_30,
    )
    assert var_31 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_32 = repr
    location_extractor_.extract_location_details(raw_location=var_32)
    var_34 = location_extractor_.ExtractedLocation(raw_location=var_32, postcode=var_32)
    assert isinstance(var_34, location_extractor_.ExtractedLocation)
    assert var_34.city == ""
    assert var_34.area == ""
    assert var_34.formatted_location == ""
    var_35 = location_extractor_.extract_location_details(
        raw_location={"/": ").", "Location": False, "3": True}
    )
    assert var_35 == ExtractedLocation(
        raw_location="{'/': ').', 'Location': False, '3': True}",
        city="'3': True}",
        area="{'/': ' .', 'Location': False",
        postcode="",
        formatted_location="{'/': ' .', 'Location': False, '3': True}",
    )
    var_36 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_36 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_37 = 'zh";uL9\x0b-ACLB'
    assert var_37 == 'zh";uL9\x0b-ACLB'
    var_38 = "Manchester8apartment"
    assert var_38 == "Manchester8apartment"
    var_39 = location_extractor_.ExtractedLocation(raw_location=var_37, city=var_38)
    assert var_39 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_40 = location_extractor_.load_properties_csv()
    var_41 = False
    assert var_41 is False
    var_42 = location_extractor_.extract_locations_from_records(
        records=var_40, include_component_columns=var_41
    )
    assert var_42 == LocationExtractionResult(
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
    var_43 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_43 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_44 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_44 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_45 = 'zh";uL9\x0b-ACLB'
    assert var_45 == 'zh";uL9\x0b-ACLB'
    var_46 = "Manchester8apartment"
    assert var_46 == "Manchester8apartment"
    var_47 = location_extractor_.ExtractedLocation(raw_location=var_45, city=var_46)
    assert var_47 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_48 = location_extractor_.ExtractedLocation(raw_location=var_45)
    assert var_48 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_49 = location_extractor_.extract_locations_from_records(records=var_25)
    assert var_49 == LocationExtractionResult(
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


def test_63():
    var_0 = 5
    assert var_0 == 5
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "sI"
    assert var_1 == "sI"
    var_2 = location_extractor_.LocationIssue(
        index=var_0, property_id=2039, issue_type=var_1, raw_location={}, reason=var_1
    )
    assert var_2 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_3 = bytes
    var_4 = -3773
    assert var_4 == -3773
    var_5 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_3,
        persisted_count=var_4,
        target_csv_path=var_3,
        updated_records=var_3,
    )
    assert isinstance(var_5, location_extractor_.LocationExtractionResult)
    assert var_5.total_records is True
    assert var_5.extracted_count == ()
    assert var_5.missing_count == 2
    assert (
        var_5.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_5.area_count == "MOCK_COLLECT_"
    assert var_5.persisted_count == -3773
    assert var_5.issues == []
    var_6 = 10000
    assert var_6 == 10000
    var_7 = 90
    assert var_7 == 90
    var_8 = -839
    assert var_8 == -839
    var_9 = "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    assert var_9 == "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=var_6,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=var_6,
        city_count=var_6,
        area_count=var_7,
        postcode_count=var_8,
        persisted_count=var_7,
        target_csv_path=var_9,
    )
    assert var_10 == LocationExtractionResult(
        total_records=10000,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=10000,
        city_count=10000,
        area_count=90,
        postcode_count=-839,
        persisted_count=90,
        target_csv_path="\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at",
        updated_records=[],
        issues=[],
    )
    var_11 = 1
    assert var_11 == 1
    var_12 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_12
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_13 = location_extractor_.load_properties_csv()
    var_14 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_11,
        missing_count=var_11,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_11,
        postcode_count=var_11,
        persisted_count=[True, -657.18],
        target_csv_path=var_12,
        updated_records=var_13,
    )
    assert var_14 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = 70
    assert var_16 == 70
    var_17 = "BS"
    assert var_17 == "BS"
    var_18 = "Filter by source type ("
    assert var_18 == "Filter by source type ("
    var_19 = location_extractor_.LocationIssue(
        index=var_16,
        property_id=var_17,
        issue_type=None,
        raw_location=var_17,
        reason=var_18,
    )
    assert var_19 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_20 = 5
    assert var_20 == 5
    var_21 = "sI"
    assert var_21 == "sI"
    var_22 = location_extractor_.LocationIssue(
        index=var_20,
        property_id=2039,
        issue_type=var_21,
        raw_location={},
        reason=var_21,
    )
    assert var_22 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_23 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_23 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    location_extractor_.extract_location_details(raw_location=var_22)
    var_25 = location_extractor_.ExtractedLocation(raw_location=())
    assert var_25 == ExtractedLocation(
        raw_location=(), city="", area="", postcode="", formatted_location=""
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_64():
    var_0 = -1995
    assert var_0 == -1995
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 3
    assert var_1 == 3
    var_2 = 2871
    assert var_2 == 2871
    var_3 = 3
    assert var_3 == 3
    var_4 = 0
    assert var_4 == 0
    var_5 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_5
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=var_0,
        extracted_count=False,
        missing_count=var_1,
        city_count=var_2,
        area_count=var_3,
        postcode_count=var_1,
        persisted_count=var_4,
        target_csv_path=var_5,
        issues=True,
    )
    assert var_6 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_7 = 1
    assert var_7 == 1
    var_8 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_8
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_9 = location_extractor_.load_properties_csv()
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_7,
        missing_count=var_7,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_7,
        postcode_count=var_7,
        persisted_count=[True, -657.18],
        target_csv_path=var_8,
        updated_records=var_9,
    )
    assert var_10 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_11 = 130
    assert var_11 == 130
    var_12 = 193
    assert var_12 == 193
    var_13 = -1877
    assert var_13 == -1877
    var_14 = 1793
    assert var_14 == 1793
    var_15 = location_extractor_.LocationExtractionResult(
        total_records=var_10,
        extracted_count=var_11,
        missing_count={},
        city_count=var_12,
        area_count=var_13,
        postcode_count=var_12,
        persisted_count=var_14,
        target_csv_path=var_9,
    )
    assert var_15 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )
    var_16 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_16 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_17 = -2581
    assert var_17 == -2581
    var_18 = 676
    assert var_18 == 676
    var_19 = location_extractor_.load_properties_csv()
    var_20 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_16,
        missing_count=var_17,
        city_count=var_17,
        area_count=None,
        postcode_count=var_18,
        persisted_count=var_17,
        target_csv_path=b"\x8ez=",
        updated_records=var_19,
    )
    assert var_20 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_21 = -3603
    assert var_21 == -3603
    var_22 = lambda *args, **kwargs: "HaP7"
    var_23 = "9"
    assert var_23 == "9"
    var_24 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_21,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_22,
        target_csv_path=var_23,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_24, location_extractor_.LocationExtractionResult)
    assert var_24.total_records is False
    assert var_24.extracted_count == (-69.462 + 2325j)
    assert var_24.missing_count == -3603
    assert var_24.city_count == ()
    assert var_24.area_count == [-125]
    assert var_24.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_24.target_csv_path == "9"
    assert var_24.updated_records == []
    assert var_24.issues == b"\xeaU\x06I"
    var_25 = 0
    assert var_25 == 0
    var_26 = 1713
    assert var_26 == 1713
    var_27 = "L!vdjZ/6CKKdb"
    assert var_27 == "L!vdjZ/6CKKdb"
    var_28 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_25,
        area_count=var_25,
        postcode_count=var_26,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_27,
    )
    assert var_28 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_29 = location_extractor_.format_location_extraction_report(result=var_28)
    assert (
        var_29
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_30 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_30 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_31 = 'zh";uL9\x0b-ACLB'
    assert var_31 == 'zh";uL9\x0b-ACLB'
    var_32 = "Manchester8apartment"
    assert var_32 == "Manchester8apartment"
    var_33 = location_extractor_.ExtractedLocation(raw_location=var_31, city=var_32)
    assert var_33 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_34 = location_extractor_.load_properties_csv()
    var_35 = False
    assert var_35 is False
    var_36 = location_extractor_.extract_locations_from_records(
        records=var_34, include_component_columns=var_35
    )
    assert var_36 == LocationExtractionResult(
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
    var_37 = "+"
    assert var_37 == "+"
    var_38 = location_extractor_.ExtractedLocation(
        raw_location=var_32, formatted_location=var_37
    )
    assert var_38 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_39 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_39 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_40 = 'zh";uL9\x0b-ACLB'
    assert var_40 == 'zh";uL9\x0b-ACLB'
    var_41 = "Manchester8apartment"
    assert var_41 == "Manchester8apartment"
    var_42 = location_extractor_.ExtractedLocation(raw_location=var_40, city=var_41)
    assert var_42 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_43 = bytes
    var_44 = -3773
    assert var_44 == -3773
    var_45 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_43,
        persisted_count=var_44,
        target_csv_path=var_43,
        updated_records=var_43,
    )
    assert isinstance(var_45, location_extractor_.LocationExtractionResult)
    assert var_45.total_records is True
    assert var_45.extracted_count == ()
    assert var_45.missing_count == 2
    assert (
        var_45.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_45.area_count == "MOCK_COLLECT_"
    assert var_45.persisted_count == -3773
    assert var_45.issues == []
    var_46 = 5
    assert var_46 == 5
    var_47 = "sI"
    assert var_47 == "sI"
    var_48 = location_extractor_.LocationIssue(
        index=var_46,
        property_id=2039,
        issue_type=var_47,
        raw_location={},
        reason=var_47,
    )
    assert var_48 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_49 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_49 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    location_extractor_.extract_location_details(raw_location=var_48)
    var_51 = bytes
    var_52 = -3773
    assert var_52 == -3773
    var_53 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_51,
        persisted_count=var_52,
        target_csv_path=var_51,
        updated_records=var_51,
    )
    assert isinstance(var_53, location_extractor_.LocationExtractionResult)
    assert var_53.total_records is True
    assert var_53.extracted_count == ()
    assert var_53.missing_count == 2
    assert (
        var_53.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_53.area_count == "MOCK_COLLECT_"
    assert var_53.persisted_count == -3773
    assert var_53.issues == []
    var_54 = 10000
    assert var_54 == 10000
    var_55 = 90
    assert var_55 == 90
    var_56 = -839
    assert var_56 == -839
    var_57 = "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    assert var_57 == "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    var_58 = location_extractor_.LocationExtractionResult(
        total_records=var_54,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=var_54,
        city_count=var_54,
        area_count=var_55,
        postcode_count=var_56,
        persisted_count=var_55,
        target_csv_path=var_57,
    )
    assert var_58 == LocationExtractionResult(
        total_records=10000,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=10000,
        city_count=10000,
        area_count=90,
        postcode_count=-839,
        persisted_count=90,
        target_csv_path="\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at",
        updated_records=[],
        issues=[],
    )
    var_59 = location_extractor_.ExtractedLocation(raw_location=var_27, area=var_57)
    assert var_59 == ExtractedLocation(
        raw_location="L!vdjZ/6CKKdb",
        city="",
        area="\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at",
        postcode="",
        formatted_location="",
    )


def test_65():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_5 = bytes
    var_6 = -3773
    assert var_6 == -3773
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_5,
        persisted_count=var_6,
        target_csv_path=var_5,
        updated_records=var_5,
    )
    assert isinstance(var_7, location_extractor_.LocationExtractionResult)
    assert var_7.total_records is True
    assert var_7.extracted_count == ()
    assert var_7.missing_count == 2
    assert (
        var_7.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_7.area_count == "MOCK_COLLECT_"
    assert var_7.persisted_count == -3773
    assert var_7.issues == []
    var_8 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_8 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_9 = 5
    assert var_9 == 5
    var_10 = "sI"
    assert var_10 == "sI"
    var_11 = location_extractor_.LocationIssue(
        index=var_9, property_id=2039, issue_type=var_10, raw_location={}, reason=var_10
    )
    assert var_11 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_12 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_12 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_13 = 'zh";uL9\x0b-ACLB'
    assert var_13 == 'zh";uL9\x0b-ACLB'
    var_14 = "Manchester8apartment"
    assert var_14 == "Manchester8apartment"
    var_15 = location_extractor_.ExtractedLocation(raw_location=var_13, city=var_14)
    assert var_15 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_16 = location_extractor_.load_properties_csv()
    var_17 = False
    assert var_17 is False
    var_18 = location_extractor_.extract_locations_from_records(
        records=var_16, include_component_columns=var_17
    )
    assert var_18 == LocationExtractionResult(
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
    var_19 = 1890
    assert var_19 == 1890
    var_20 = '|,SN["='
    assert var_20 == '|,SN["='
    var_21 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_19,
        city_count=False,
        area_count=var_19,
        postcode_count=var_19,
        persisted_count=var_19,
        target_csv_path=var_20,
        issues=-1,
    )
    assert var_21 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_22 = 1
    assert var_22 == 1
    var_23 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_23
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_24 = location_extractor_.load_properties_csv()
    var_25 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_22,
        missing_count=var_22,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_22,
        postcode_count=var_22,
        persisted_count=[True, -657.18],
        target_csv_path=var_23,
        updated_records=var_24,
    )
    assert var_25 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_26 = 130
    assert var_26 == 130
    var_27 = 193
    assert var_27 == 193
    var_28 = -1877
    assert var_28 == -1877
    var_29 = 1793
    assert var_29 == 1793
    var_30 = location_extractor_.LocationExtractionResult(
        total_records=var_25,
        extracted_count=var_26,
        missing_count={},
        city_count=var_27,
        area_count=var_28,
        postcode_count=var_27,
        persisted_count=var_29,
        target_csv_path=var_24,
    )
    assert var_30 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )
    var_31 = location_extractor_.extract_locations_from_records(records=var_16)
    assert var_31 == LocationExtractionResult(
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


def test_66():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = 1
    assert var_4 == 1
    var_5 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_5
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_6 = location_extractor_.load_properties_csv()
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_4,
        missing_count=var_4,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_4,
        postcode_count=var_4,
        persisted_count=[True, -657.18],
        target_csv_path=var_5,
        updated_records=var_6,
    )
    assert var_7 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_8 = 130
    assert var_8 == 130
    var_9 = 193
    assert var_9 == 193
    var_10 = -1877
    assert var_10 == -1877
    var_11 = 1793
    assert var_11 == 1793
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=var_7,
        extracted_count=var_8,
        missing_count={},
        city_count=var_9,
        area_count=var_10,
        postcode_count=var_9,
        persisted_count=var_11,
        target_csv_path=var_6,
    )
    assert var_12 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )
    var_13 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_13 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_14 = 'zh";uL9\x0b-ACLB'
    assert var_14 == 'zh";uL9\x0b-ACLB'
    var_15 = "Manchester8apartment"
    assert var_15 == "Manchester8apartment"
    var_16 = location_extractor_.ExtractedLocation(raw_location=var_14, city=var_15)
    assert var_16 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_17 = location_extractor_.load_properties_csv()
    var_18 = False
    assert var_18 is False
    var_19 = location_extractor_.extract_locations_from_records(
        records=var_17, include_component_columns=var_18
    )
    assert var_19 == LocationExtractionResult(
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
    var_20 = "w[MISSING"
    assert var_20 == "w[MISSING"
    var_21 = location_extractor_.ExtractedLocation(
        raw_location=True, city=None, area=False, postcode=var_20
    )
    assert var_21 == ExtractedLocation(
        raw_location=True,
        city=None,
        area=False,
        postcode="w[MISSING",
        formatted_location="",
    )
    var_22 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_22 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_23 = -2581
    assert var_23 == -2581
    var_24 = 676
    assert var_24 == 676
    var_25 = location_extractor_.load_properties_csv()
    var_26 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_22,
        missing_count=var_23,
        city_count=var_23,
        area_count=None,
        postcode_count=var_24,
        persisted_count=var_23,
        target_csv_path=b"\x8ez=",
        updated_records=var_25,
    )
    assert var_26 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_27 = -3603
    assert var_27 == -3603
    var_28 = lambda *args, **kwargs: "HaP7"
    var_29 = "9"
    assert var_29 == "9"
    var_30 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_27,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_28,
        target_csv_path=var_29,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_30, location_extractor_.LocationExtractionResult)
    assert var_30.total_records is False
    assert var_30.extracted_count == (-69.462 + 2325j)
    assert var_30.missing_count == -3603
    assert var_30.city_count == ()
    assert var_30.area_count == [-125]
    assert var_30.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_30.target_csv_path == "9"
    assert var_30.updated_records == []
    assert var_30.issues == b"\xeaU\x06I"
    var_31 = 1890
    assert var_31 == 1890
    var_32 = '|,SN["='
    assert var_32 == '|,SN["='
    var_33 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_31,
        city_count=False,
        area_count=var_31,
        postcode_count=var_31,
        persisted_count=var_31,
        target_csv_path=var_32,
        issues=-1,
    )
    assert var_33 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_34 = bytes
    var_35 = -3773
    assert var_35 == -3773
    var_36 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_34,
        persisted_count=var_35,
        target_csv_path=var_34,
        updated_records=var_34,
    )
    assert isinstance(var_36, location_extractor_.LocationExtractionResult)
    assert var_36.total_records is True
    assert var_36.extracted_count == ()
    assert var_36.missing_count == 2
    assert (
        var_36.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_36.area_count == "MOCK_COLLECT_"
    assert var_36.persisted_count == -3773
    assert var_36.issues == []
    var_37 = repr
    location_extractor_.extract_location_details(raw_location=var_37)
    var_39 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_39 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_40 = 'zh";uL9\x0b-ACLB'
    assert var_40 == 'zh";uL9\x0b-ACLB'
    var_41 = "Manchester8apartment"
    assert var_41 == "Manchester8apartment"
    var_42 = location_extractor_.ExtractedLocation(raw_location=var_40, city=var_41)
    assert var_42 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_43 = location_extractor_.load_properties_csv()
    var_44 = False
    assert var_44 is False
    var_45 = location_extractor_.extract_locations_from_records(
        records=var_43, include_component_columns=var_44
    )
    assert var_45 == LocationExtractionResult(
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
    var_46 = "+"
    assert var_46 == "+"
    var_47 = location_extractor_.ExtractedLocation(
        raw_location=var_41, formatted_location=var_46
    )
    assert var_47 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_48 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_48 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_49 = 70
    assert var_49 == 70
    var_50 = "BS"
    assert var_50 == "BS"
    var_51 = "Filter by source type ("
    assert var_51 == "Filter by source type ("
    var_52 = location_extractor_.LocationIssue(
        index=var_49,
        property_id=var_50,
        issue_type=None,
        raw_location=var_50,
        reason=var_51,
    )
    assert var_52 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_53 = location_extractor_.ExtractedLocation(raw_location=var_39, area=var_15)
    assert var_53 == ExtractedLocation(
        raw_location=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        city="",
        area="Manchester8apartment",
        postcode="",
        formatted_location="",
    )


def test_67():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = bytes
    var_2 = -3773
    assert var_2 == -3773
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_1,
        persisted_count=var_2,
        target_csv_path=var_1,
        updated_records=var_1,
    )
    assert isinstance(var_3, location_extractor_.LocationExtractionResult)
    assert var_3.total_records is True
    assert var_3.extracted_count == ()
    assert var_3.missing_count == 2
    assert (
        var_3.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_3.area_count == "MOCK_COLLECT_"
    assert var_3.persisted_count == -3773
    assert var_3.issues == []
    var_4 = 10000
    assert var_4 == 10000
    var_5 = 90
    assert var_5 == 90
    var_6 = -839
    assert var_6 == -839
    var_7 = "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    assert var_7 == "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=var_4,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=var_4,
        city_count=var_4,
        area_count=var_5,
        postcode_count=var_6,
        persisted_count=var_5,
        target_csv_path=var_7,
    )
    assert var_8 == LocationExtractionResult(
        total_records=10000,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=10000,
        city_count=10000,
        area_count=90,
        postcode_count=-839,
        persisted_count=90,
        target_csv_path="\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at",
        updated_records=[],
        issues=[],
    )
    var_9 = 1
    assert var_9 == 1
    var_10 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_10
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_11 = location_extractor_.load_properties_csv()
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_9,
        missing_count=var_9,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_9,
        postcode_count=var_9,
        persisted_count=[True, -657.18],
        target_csv_path=var_10,
        updated_records=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_13 = 130
    assert var_13 == 130
    var_14 = 193
    assert var_14 == 193
    var_15 = -1877
    assert var_15 == -1877
    var_16 = 1793
    assert var_16 == 1793
    var_17 = location_extractor_.LocationExtractionResult(
        total_records=var_12,
        extracted_count=var_13,
        missing_count={},
        city_count=var_14,
        area_count=var_15,
        postcode_count=var_14,
        persisted_count=var_16,
        target_csv_path=var_11,
    )
    assert var_17 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )
    var_18 = "\n"
    assert var_18 == "\n"
    var_19 = location_extractor_.ExtractedLocation(
        raw_location=var_0, city=var_7, postcode=var_18
    )
    assert var_19 == ExtractedLocation(
        raw_location=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        city="\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at",
        area="",
        postcode="\n",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_68():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = "+"
    assert var_7 == "+"
    var_8 = location_extractor_.ExtractedLocation(
        raw_location=var_2, formatted_location=var_7
    )
    assert var_8 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_9 = 2
    assert var_9 == 2
    var_10 = "Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol"
    assert (
        var_10
        == "Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol"
    )
    var_11 = location_extractor_.LocationIssue(
        index=var_9,
        property_id=(-57.79,),
        issue_type=var_10,
        raw_location=var_10,
        reason=var_10,
    )
    assert var_11 == LocationIssue(
        index=2,
        property_id=(-57.79,),
        issue_type="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
        raw_location="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
        reason="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
    )
    var_11.__eq__(other=var_10)
    var_13 = 1
    assert var_13 == 1
    var_14 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_14
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_15 = location_extractor_.load_properties_csv()
    var_16 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_13,
        missing_count=var_13,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_13,
        postcode_count=var_13,
        persisted_count=[True, -657.18],
        target_csv_path=var_14,
        updated_records=var_15,
    )
    assert var_16 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_17 = 130
    assert var_17 == 130
    var_18 = 193
    assert var_18 == 193
    var_19 = -1877
    assert var_19 == -1877
    var_20 = 1793
    assert var_20 == 1793
    var_21 = location_extractor_.LocationExtractionResult(
        total_records=var_16,
        extracted_count=var_17,
        missing_count={},
        city_count=var_18,
        area_count=var_19,
        postcode_count=var_18,
        persisted_count=var_20,
        target_csv_path=var_15,
    )
    assert var_21 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )
    var_22 = 1
    assert var_22 == 1
    var_23 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_23
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_24 = location_extractor_.load_properties_csv()
    var_25 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_22,
        missing_count=var_22,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_22,
        postcode_count=var_22,
        persisted_count=[True, -657.18],
        target_csv_path=var_23,
        updated_records=var_24,
    )
    assert var_25 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_26 = location_extractor_.format_location_extraction_report(result=var_6)
    assert (
        var_26
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : 0\nExtracted Valid    : 0\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 0\nMissing Locations  : 0\nRecords Stored     : 0\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )


def test_69():
    var_0 = location_extractor_.extract_location_details(
        raw_location={"/": ").", "Location": False, "3": True}
    )
    assert var_0 == ExtractedLocation(
        raw_location="{'/': ').', 'Location': False, '3': True}",
        city="'3': True}",
        area="{'/': ' .', 'Location': False",
        postcode="",
        formatted_location="{'/': ' .', 'Location': False, '3': True}",
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = 'zh";uL9\x0b-ACLB'
    assert var_2 == 'zh";uL9\x0b-ACLB'
    var_3 = "Manchester8apartment"
    assert var_3 == "Manchester8apartment"
    var_4 = location_extractor_.ExtractedLocation(raw_location=var_2, city=var_3)
    assert var_4 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_5 = location_extractor_.load_properties_csv()
    var_6 = False
    assert var_6 is False
    var_7 = location_extractor_.extract_locations_from_records(
        records=var_5, include_component_columns=var_6
    )
    assert var_7 == LocationExtractionResult(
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
    var_8 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_8 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_9 = -2581
    assert var_9 == -2581
    var_10 = 676
    assert var_10 == 676
    var_11 = location_extractor_.load_properties_csv()
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_8,
        missing_count=var_9,
        city_count=var_9,
        area_count=None,
        postcode_count=var_10,
        persisted_count=var_9,
        target_csv_path=b"\x8ez=",
        updated_records=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_13 = int
    var_12.__eq__(other=var_13)


def test_70():
    var_0 = 1890
    assert var_0 == 1890
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = '|,SN["='
    assert var_1 == '|,SN["='
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_0,
        city_count=False,
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=var_0,
        target_csv_path=var_1,
        issues=-1,
    )
    assert var_2 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_3 = repr
    location_extractor_.extract_location_details(raw_location=var_3)
    var_5 = 2
    assert var_5 == 2
    var_6 = "Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol"
    assert (
        var_6
        == "Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol"
    )
    var_7 = location_extractor_.LocationIssue(
        index=var_5,
        property_id=(-57.79,),
        issue_type=var_6,
        raw_location=var_6,
        reason=var_6,
    )
    assert var_7 == LocationIssue(
        index=2,
        property_id=(-57.79,),
        issue_type="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
        raw_location="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
        reason="Failed to read sources file '=newcastle upon tyne=Validate and display CSV rows without persisting to storage.=Bristol",
    )
    var_7.__eq__(other=var_6)
    var_9 = "$O9b$lVrE"
    assert var_9 == "$O9b$lVrE"
    var_10 = location_extractor_.ExtractedLocation(
        raw_location=var_0, formatted_location=var_9
    )
    assert var_10 == ExtractedLocation(
        raw_location=1890, city="", area="", postcode="", formatted_location="$O9b$lVrE"
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""


def test_71():
    var_0 = 1890
    assert var_0 == 1890
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = '|,SN["='
    assert var_1 == '|,SN["='
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_0,
        city_count=False,
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=var_0,
        target_csv_path=var_1,
        issues=-1,
    )
    assert var_2 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_3 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_3 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_4 = -2581
    assert var_4 == -2581
    var_5 = 676
    assert var_5 == 676
    var_6 = location_extractor_.load_properties_csv()
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_3,
        missing_count=var_4,
        city_count=var_4,
        area_count=None,
        postcode_count=var_5,
        persisted_count=var_4,
        target_csv_path=b"\x8ez=",
        updated_records=var_6,
    )
    assert var_7 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_8 = -1995
    assert var_8 == -1995
    var_9 = 3
    assert var_9 == 3
    var_10 = 2871
    assert var_10 == 2871
    var_11 = 3
    assert var_11 == 3
    var_12 = 0
    assert var_12 == 0
    var_13 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_13
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_14 = location_extractor_.LocationExtractionResult(
        total_records=var_8,
        extracted_count=False,
        missing_count=var_9,
        city_count=var_10,
        area_count=var_11,
        postcode_count=var_9,
        persisted_count=var_12,
        target_csv_path=var_13,
        issues=True,
    )
    assert var_14 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_15 = repr
    location_extractor_.extract_location_details(raw_location=var_15)
    var_17 = location_extractor_.ExtractedLocation(raw_location=var_15, postcode=var_15)
    assert isinstance(var_17, location_extractor_.ExtractedLocation)
    assert var_17.city == ""
    assert var_17.area == ""
    assert var_17.formatted_location == ""
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_18 = location_extractor_.ExtractedLocation(
        raw_location=var_1, area=var_6, postcode=var_14, formatted_location=None
    )
    assert var_18 == ExtractedLocation(
        raw_location='|,SN["=',
        city="",
        area=[],
        postcode=LocationExtractionResult(
            total_records=-1995,
            extracted_count=False,
            missing_count=3,
            city_count=2871,
            area_count=3,
            postcode_count=3,
            persisted_count=0,
            target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
            updated_records=[],
            issues=True,
        ),
        formatted_location=None,
    )


def test_72():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_1
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_2 = location_extractor_.load_properties_csv()
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_0,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=[True, -657.18],
        target_csv_path=var_1,
        updated_records=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_4 = 130
    assert var_4 == 130
    var_5 = 193
    assert var_5 == 193
    var_6 = -1877
    assert var_6 == -1877
    var_7 = 1793
    assert var_7 == 1793
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=var_3,
        extracted_count=var_4,
        missing_count={},
        city_count=var_5,
        area_count=var_6,
        postcode_count=var_5,
        persisted_count=var_7,
        target_csv_path=var_2,
    )
    assert var_8 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )
    var_9 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_9 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_10 = 'zh";uL9\x0b-ACLB'
    assert var_10 == 'zh";uL9\x0b-ACLB'
    var_11 = "Manchester8apartment"
    assert var_11 == "Manchester8apartment"
    var_12 = location_extractor_.ExtractedLocation(raw_location=var_10, city=var_11)
    assert var_12 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_13 = location_extractor_.load_properties_csv()
    var_14 = False
    assert var_14 is False
    var_15 = location_extractor_.extract_locations_from_records(
        records=var_13, include_component_columns=var_14
    )
    assert var_15 == LocationExtractionResult(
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
    var_16 = "w[MISSING"
    assert var_16 == "w[MISSING"
    var_17 = location_extractor_.ExtractedLocation(
        raw_location=True, city=None, area=False, postcode=var_16
    )
    assert var_17 == ExtractedLocation(
        raw_location=True,
        city=None,
        area=False,
        postcode="w[MISSING",
        formatted_location="",
    )
    var_18 = 0
    assert var_18 == 0
    var_19 = 1713
    assert var_19 == 1713
    var_20 = "L!vdjZ/6CKKdb"
    assert var_20 == "L!vdjZ/6CKKdb"
    var_21 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_18,
        area_count=var_18,
        postcode_count=var_19,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_20,
    )
    assert var_21 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_22 = location_extractor_.format_location_extraction_report(result=var_21)
    assert (
        var_22
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_23 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_23 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_24 = -2581
    assert var_24 == -2581
    var_25 = 676
    assert var_25 == 676
    var_26 = location_extractor_.load_properties_csv()
    var_27 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_23,
        missing_count=var_24,
        city_count=var_24,
        area_count=None,
        postcode_count=var_25,
        persisted_count=var_24,
        target_csv_path=b"\x8ez=",
        updated_records=var_26,
    )
    assert var_27 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_28 = -3603
    assert var_28 == -3603
    var_29 = lambda *args, **kwargs: "HaP7"
    var_30 = "9"
    assert var_30 == "9"
    var_31 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_28,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_29,
        target_csv_path=var_30,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_31, location_extractor_.LocationExtractionResult)
    assert var_31.total_records is False
    assert var_31.extracted_count == (-69.462 + 2325j)
    assert var_31.missing_count == -3603
    assert var_31.city_count == ()
    assert var_31.area_count == [-125]
    assert var_31.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_31.target_csv_path == "9"
    assert var_31.updated_records == []
    assert var_31.issues == b"\xeaU\x06I"
    var_32 = location_extractor_.format_location_extraction_report(result=var_8)
    assert (
        var_32
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : LocationExtractionResult(total_records=set(), extracted_count=1, missing_count=1, city_count=[False, ' 4\\n    Identify and extract property prices across a list of collected property dictionaries,\\n    storing extracted prices on each matching record and recording missing/invalid prices.\\n    '], area_count=1, postcode_count=1, persisted_count=[True, -657.18], target_csv_path='apiM\\n    Automatically extract and normalize property records from raw source output\\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\\n    Mweb_scraper', updated_records=[], issues=[])\nExtracted Valid    : 130\n  - With City      : 193\n  - With Area      : -1877\n  - With Postcode  : 193\nMissing Locations  : {}\nRecords Stored     : 1793\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )


def test_73():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "bMGD\tiCY|)M\n!=M"
    assert var_1 == "bMGD\tiCY|)M\n!=M"
    var_2 = location_extractor_.ExtractedLocation(raw_location=690.26, city=var_1)
    assert var_2 == ExtractedLocation(
        raw_location=690.26,
        city="bMGD\tiCY|)M\n!=M",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_3 = var_2.__eq__(other=var_2)
    assert var_3 is True


@pytest.mark.xfail(strict=True)
def test_74():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationExtractionResult
    location_extractor_.format_location_extraction_report(result=var_1)


@pytest.mark.xfail(strict=True)
def test_75():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_1
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_2 = location_extractor_.load_properties_csv()
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_0,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=[True, -657.18],
        target_csv_path=var_1,
        updated_records=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_4 = 1890
    assert var_4 == 1890
    var_5 = '|,SN["='
    assert var_5 == '|,SN["='
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_4,
        city_count=False,
        area_count=var_4,
        postcode_count=var_4,
        persisted_count=var_4,
        target_csv_path=var_5,
        issues=-1,
    )
    assert var_6 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_7 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_7 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_8 = 70
    assert var_8 == 70
    var_9 = "BS"
    assert var_9 == "BS"
    var_10 = "Filter by source type ("
    assert var_10 == "Filter by source type ("
    var_11 = location_extractor_.LocationIssue(
        index=var_8,
        property_id=var_9,
        issue_type=None,
        raw_location=var_9,
        reason=var_10,
    )
    assert var_11 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_12 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_12 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    location_extractor_.format_location_extraction_report(
        result=complex(42.8385, -1102.716)
    )


def test_76():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_1
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_2 = location_extractor_.load_properties_csv()
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_0,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=[True, -657.18],
        target_csv_path=var_1,
        updated_records=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_4 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_4 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_3.__eq__(other=3099.32)


def test_77():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_5 = 1
    assert var_5 == 1
    var_6 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_6
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_7 = location_extractor_.load_properties_csv()
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_5,
        missing_count=var_5,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_5,
        postcode_count=var_5,
        persisted_count=[True, -657.18],
        target_csv_path=var_6,
        updated_records=var_7,
    )
    assert var_8 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_9 = 1890
    assert var_9 == 1890
    var_10 = '|,SN["='
    assert var_10 == '|,SN["='
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_9,
        city_count=False,
        area_count=var_9,
        postcode_count=var_9,
        persisted_count=var_9,
        target_csv_path=var_10,
        issues=-1,
    )
    assert var_11 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_12 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_12 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_13 = -2581
    assert var_13 == -2581
    var_14 = 676
    assert var_14 == 676
    var_15 = location_extractor_.load_properties_csv()
    var_16 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_12,
        missing_count=var_13,
        city_count=var_13,
        area_count=None,
        postcode_count=var_14,
        persisted_count=var_13,
        target_csv_path=b"\x8ez=",
        updated_records=var_15,
    )
    assert var_16 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_17 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_17 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    location_extractor_.identify_location_info(record=var_16)


def test_78():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = 1890
    assert var_6 == 1890
    var_7 = '|,SN["='
    assert var_7 == '|,SN["='
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_6,
        city_count=False,
        area_count=var_6,
        postcode_count=var_6,
        persisted_count=var_6,
        target_csv_path=var_7,
        issues=-1,
    )
    assert var_8 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_locations_from_records(records=var_4)


def test_79():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = 1890
    assert var_6 == 1890
    var_7 = '|,SN["='
    assert var_7 == '|,SN["='
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_6,
        city_count=False,
        area_count=var_6,
        postcode_count=var_6,
        persisted_count=var_6,
        target_csv_path=var_7,
        issues=-1,
    )
    assert var_8 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_9 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_9 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_10 = -2581
    assert var_10 == -2581
    var_11 = 676
    assert var_11 == 676
    var_12 = location_extractor_.load_properties_csv()
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_9,
        missing_count=var_10,
        city_count=var_10,
        area_count=None,
        postcode_count=var_11,
        persisted_count=var_10,
        target_csv_path=b"\x8ez=",
        updated_records=var_12,
    )
    assert var_13 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_14 = 1
    assert var_14 == 1
    var_15 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_15
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_16 = location_extractor_.load_properties_csv()
    var_17 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_14,
        missing_count=var_14,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_14,
        postcode_count=var_14,
        persisted_count=[True, -657.18],
        target_csv_path=var_15,
        updated_records=var_16,
    )
    assert var_17 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_8.__eq__(other=var_5)


@pytest.mark.xfail(strict=True)
def test_80():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = 70
    assert var_6 == 70
    var_7 = "BS"
    assert var_7 == "BS"
    var_8 = "Filter by source type ("
    assert var_8 == "Filter by source type ("
    var_9 = location_extractor_.LocationIssue(
        index=var_6,
        property_id=var_7,
        issue_type=None,
        raw_location=var_7,
        reason=var_8,
    )
    assert var_9 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_10 = 1890
    assert var_10 == 1890
    var_11 = '|,SN["='
    assert var_11 == '|,SN["='
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_10,
        city_count=False,
        area_count=var_10,
        postcode_count=var_10,
        persisted_count=var_10,
        target_csv_path=var_11,
        issues=-1,
    )
    assert var_12 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_13 = 1
    assert var_13 == 1
    var_14 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_14
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_15 = location_extractor_.load_properties_csv()
    var_16 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_13,
        missing_count=var_13,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_13,
        postcode_count=var_13,
        persisted_count=[True, -657.18],
        target_csv_path=var_14,
        updated_records=var_15,
    )
    assert var_16 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_17 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_17 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    location_extractor_.EnumDict()


def test_81():
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_and_store_locations()


def test_82():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 1
    assert var_1 == 1
    var_2 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_2
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_1,
        missing_count=var_1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_1,
        postcode_count=var_1,
        persisted_count=[True, -657.18],
        target_csv_path=var_2,
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_5 = 1890
    assert var_5 == 1890
    var_6 = '|,SN["='
    assert var_6 == '|,SN["='
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_5,
        city_count=False,
        area_count=var_5,
        postcode_count=var_5,
        persisted_count=var_5,
        target_csv_path=var_6,
        issues=-1,
    )
    assert var_7 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_8 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_8 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_9 = -2581
    assert var_9 == -2581
    var_10 = 676
    assert var_10 == 676
    var_11 = location_extractor_.load_properties_csv()
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_8,
        missing_count=var_9,
        city_count=var_9,
        area_count=None,
        postcode_count=var_10,
        persisted_count=var_9,
        target_csv_path=b"\x8ez=",
        updated_records=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_13 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_13 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_14 = 'zh";uL9\x0b-ACLB'
    assert var_14 == 'zh";uL9\x0b-ACLB'
    var_15 = "Manchester8apartment"
    assert var_15 == "Manchester8apartment"
    var_16 = location_extractor_.ExtractedLocation(raw_location=var_14, city=var_15)
    assert var_16 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_8.__eq__(other=" (ID: ")


@pytest.mark.xfail(strict=True)
def test_83():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = 70
    assert var_2 == 70
    var_3 = "BS"
    assert var_3 == "BS"
    var_4 = "Filter by source type ("
    assert var_4 == "Filter by source type ("
    var_5 = location_extractor_.LocationIssue(
        index=var_2,
        property_id=var_3,
        issue_type=None,
        raw_location=var_3,
        reason=var_4,
    )
    assert var_5 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_6 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_6 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_7 = -2581
    assert var_7 == -2581
    var_8 = 676
    assert var_8 == 676
    var_9 = location_extractor_.load_properties_csv()
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_6,
        missing_count=var_7,
        city_count=var_7,
        area_count=None,
        postcode_count=var_8,
        persisted_count=var_7,
        target_csv_path=b"\x8ez=",
        updated_records=var_9,
    )
    assert var_10 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_11 = 1
    assert var_11 == 1
    var_12 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_12
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_13 = location_extractor_.load_properties_csv()
    var_14 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_11,
        missing_count=var_11,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_11,
        postcode_count=var_11,
        persisted_count=[True, -657.18],
        target_csv_path=var_12,
        updated_records=var_13,
    )
    assert var_14 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = 'zh";uL9\x0b-ACLB'
    assert var_16 == 'zh";uL9\x0b-ACLB'
    var_17 = "Manchester8apartment"
    assert var_17 == "Manchester8apartment"
    var_18 = location_extractor_.ExtractedLocation(raw_location=var_16, city=var_17)
    assert var_18 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    location_extractor_.extract_and_store_locations(
        source_csv_path=3, include_component_columns=var_0
    )


def test_84():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = 'zh";uL9\x0b-ACLB'
    assert var_6 == 'zh";uL9\x0b-ACLB'
    var_7 = "Manchester8apartment"
    assert var_7 == "Manchester8apartment"
    var_8 = location_extractor_.ExtractedLocation(raw_location=var_6, city=var_7)
    assert var_8 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_9 = 1
    assert var_9 == 1
    var_10 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_10
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_11 = location_extractor_.load_properties_csv()
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_9,
        missing_count=var_9,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_9,
        postcode_count=var_9,
        persisted_count=[True, -657.18],
        target_csv_path=var_10,
        updated_records=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_13 = 1890
    assert var_13 == 1890
    var_14 = '|,SN["='
    assert var_14 == '|,SN["='
    var_15 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_13,
        city_count=False,
        area_count=var_13,
        postcode_count=var_13,
        persisted_count=var_13,
        target_csv_path=var_14,
        issues=-1,
    )
    assert var_15 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_16 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_16 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_17 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_17 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_18 = -2581
    assert var_18 == -2581
    var_19 = 676
    assert var_19 == 676
    var_20 = location_extractor_.load_properties_csv()
    var_21 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_17,
        missing_count=var_18,
        city_count=var_18,
        area_count=None,
        postcode_count=var_19,
        persisted_count=var_18,
        target_csv_path=b"\x8ez=",
        updated_records=var_20,
    )
    assert var_21 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_locations_from_records(
            records=var_15, include_component_columns='"hr<3#QOif|e'
        )


def test_85():
    var_0 = 1890
    assert var_0 == 1890
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = '|,SN["='
    assert var_1 == '|,SN["='
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_0,
        city_count=False,
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=var_0,
        target_csv_path=var_1,
        issues=-1,
    )
    assert var_2 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_3 = -1995
    assert var_3 == -1995
    var_4 = 3
    assert var_4 == 3
    var_5 = 2871
    assert var_5 == 2871
    var_6 = 3
    assert var_6 == 3
    var_7 = 0
    assert var_7 == 0
    var_8 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_8
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_9 = location_extractor_.LocationExtractionResult(
        total_records=var_3,
        extracted_count=False,
        missing_count=var_4,
        city_count=var_5,
        area_count=var_6,
        postcode_count=var_4,
        persisted_count=var_7,
        target_csv_path=var_8,
        issues=True,
    )
    assert var_9 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_10 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_10 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_11 = -2581
    assert var_11 == -2581
    var_12 = 676
    assert var_12 == 676
    var_13 = location_extractor_.load_properties_csv()
    var_14 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_10,
        missing_count=var_11,
        city_count=var_11,
        area_count=None,
        postcode_count=var_12,
        persisted_count=var_11,
        target_csv_path=b"\x8ez=",
        updated_records=var_13,
    )
    assert var_14 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_15 = 0
    assert var_15 == 0
    var_16 = 1713
    assert var_16 == 1713
    var_17 = "L!vdjZ/6CKKdb"
    assert var_17 == "L!vdjZ/6CKKdb"
    var_18 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_15,
        area_count=var_15,
        postcode_count=var_16,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_17,
    )
    assert var_18 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_19 = location_extractor_.format_location_extraction_report(result=var_18)
    assert (
        var_19
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_20 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_20 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_21 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_21 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_22 = 70
    assert var_22 == 70
    var_23 = "BS"
    assert var_23 == "BS"
    var_24 = "Filter by source type ("
    assert var_24 == "Filter by source type ("
    var_25 = location_extractor_.LocationIssue(
        index=var_22,
        property_id=var_23,
        issue_type=None,
        raw_location=var_23,
        reason=var_24,
    )
    assert var_25 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_26 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_26 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_27 = 'zh";uL9\x0b-ACLB'
    assert var_27 == 'zh";uL9\x0b-ACLB'
    var_28 = "Manchester8apartment"
    assert var_28 == "Manchester8apartment"
    var_29 = location_extractor_.ExtractedLocation(raw_location=var_27, city=var_28)
    assert var_29 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_locations_from_records(
            records=var_12, include_component_columns=var_14
        )


def test_86():
    var_0 = -1995
    assert var_0 == -1995
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 3
    assert var_1 == 3
    var_2 = 2871
    assert var_2 == 2871
    var_3 = 3
    assert var_3 == 3
    var_4 = 0
    assert var_4 == 0
    var_5 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_5
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=var_0,
        extracted_count=False,
        missing_count=var_1,
        city_count=var_2,
        area_count=var_3,
        postcode_count=var_1,
        persisted_count=var_4,
        target_csv_path=var_5,
        issues=True,
    )
    assert var_6 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_7 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_7 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_8 = 'zh";uL9\x0b-ACLB'
    assert var_8 == 'zh";uL9\x0b-ACLB'
    var_9 = "Manchester8apartment"
    assert var_9 == "Manchester8apartment"
    var_10 = location_extractor_.ExtractedLocation(raw_location=var_8, city=var_9)
    assert var_10 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_11 = 1890
    assert var_11 == 1890
    var_12 = '|,SN["='
    assert var_12 == '|,SN["='
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_11,
        city_count=False,
        area_count=var_11,
        postcode_count=var_11,
        persisted_count=var_11,
        target_csv_path=var_12,
        issues=-1,
    )
    assert var_13 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_14 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_14 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_16 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_17 = 'zh";uL9\x0b-ACLB'
    assert var_17 == 'zh";uL9\x0b-ACLB'
    var_18 = "Manchester8apartment"
    assert var_18 == "Manchester8apartment"
    var_19 = location_extractor_.ExtractedLocation(raw_location=var_17, city=var_18)
    assert var_19 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_20 = location_extractor_.ExtractedLocation(raw_location=var_17)
    assert var_20 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_21 = 0
    assert var_21 == 0
    var_22 = 1713
    assert var_22 == 1713
    var_23 = "L!vdjZ/6CKKdb"
    assert var_23 == "L!vdjZ/6CKKdb"
    var_24 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_21,
        area_count=var_21,
        postcode_count=var_22,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_23,
    )
    assert var_24 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_25 = location_extractor_.format_location_extraction_report(result=var_24)
    assert (
        var_25
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_14.__eq__(other=-276)


def test_87():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 1
    assert var_1 == 1
    var_2 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_2
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_1,
        missing_count=var_1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_1,
        postcode_count=var_1,
        persisted_count=[True, -657.18],
        target_csv_path=var_2,
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_5 = 1890
    assert var_5 == 1890
    var_6 = '|,SN["='
    assert var_6 == '|,SN["='
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_5,
        city_count=False,
        area_count=var_5,
        postcode_count=var_5,
        persisted_count=var_5,
        target_csv_path=var_6,
        issues=-1,
    )
    assert var_7 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_8 = 0
    assert var_8 == 0
    var_9 = 1713
    assert var_9 == 1713
    var_10 = "L!vdjZ/6CKKdb"
    assert var_10 == "L!vdjZ/6CKKdb"
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_8,
        area_count=var_8,
        postcode_count=var_9,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_10,
    )
    assert var_11 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_12 = location_extractor_.format_location_extraction_report(result=var_11)
    assert (
        var_12
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_13 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_13 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_14 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_14 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_15 = 'zh";uL9\x0b-ACLB'
    assert var_15 == 'zh";uL9\x0b-ACLB'
    var_16 = "Manchester8apartment"
    assert var_16 == "Manchester8apartment"
    var_17 = location_extractor_.ExtractedLocation(raw_location=var_15, city=var_16)
    assert var_17 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_18 = location_extractor_.ExtractedLocation(raw_location=var_15)
    assert var_18 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_19 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_19 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_20 = 70
    assert var_20 == 70
    var_21 = "BS"
    assert var_21 == "BS"
    var_22 = "Filter by source type ("
    assert var_22 == "Filter by source type ("
    var_23 = location_extractor_.LocationIssue(
        index=var_20,
        property_id=var_21,
        issue_type=None,
        raw_location=var_21,
        reason=var_22,
    )
    assert var_23 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_24 = location_extractor_.LocationIssue
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_locations_from_records(records=var_24)


@pytest.mark.xfail(strict=True)
def test_88():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = -1995
    assert var_7 == -1995
    var_8 = 3
    assert var_8 == 3
    var_9 = 2871
    assert var_9 == 2871
    var_10 = 3
    assert var_10 == 3
    var_11 = 0
    assert var_11 == 0
    var_12 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_12
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=var_7,
        extracted_count=False,
        missing_count=var_8,
        city_count=var_9,
        area_count=var_10,
        postcode_count=var_8,
        persisted_count=var_11,
        target_csv_path=var_12,
        issues=True,
    )
    assert var_13 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_14 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_14 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_15 = 1
    assert var_15 == 1
    var_16 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_16
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_17 = location_extractor_.load_properties_csv()
    var_18 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_15,
        missing_count=var_15,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_15,
        postcode_count=var_15,
        persisted_count=[True, -657.18],
        target_csv_path=var_16,
        updated_records=var_17,
    )
    assert var_18 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_19 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_19 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_20 = 'zh";uL9\x0b-ACLB'
    assert var_20 == 'zh";uL9\x0b-ACLB'
    var_21 = "Manchester8apartment"
    assert var_21 == "Manchester8apartment"
    var_22 = location_extractor_.ExtractedLocation(raw_location=var_20, city=var_21)
    assert var_22 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_23 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_23 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_24 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_24 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_25 = 'zh";uL9\x0b-ACLB'
    assert var_25 == 'zh";uL9\x0b-ACLB'
    var_26 = "Manchester8apartment"
    assert var_26 == "Manchester8apartment"
    var_27 = location_extractor_.ExtractedLocation(raw_location=var_25, city=var_26)
    assert var_27 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_28 = location_extractor_.ExtractedLocation(raw_location=var_25)
    assert var_28 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_29 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_29 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_30 = 70
    assert var_30 == 70
    var_31 = "BS"
    assert var_31 == "BS"
    var_32 = "Filter by source type ("
    assert var_32 == "Filter by source type ("
    var_33 = location_extractor_.LocationIssue(
        index=var_30,
        property_id=var_31,
        issue_type=None,
        raw_location=var_31,
        reason=var_32,
    )
    assert var_33 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_34 = 1890
    assert var_34 == 1890
    var_35 = '|,SN["='
    assert var_35 == '|,SN["='
    var_36 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_34,
        city_count=False,
        area_count=var_34,
        postcode_count=var_34,
        persisted_count=var_34,
        target_csv_path=var_35,
        issues=-1,
    )
    assert var_36 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_37 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_37 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_38 = -2581
    assert var_38 == -2581
    var_39 = 676
    assert var_39 == 676
    var_40 = location_extractor_.load_properties_csv()
    var_41 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_37,
        missing_count=var_38,
        city_count=var_38,
        area_count=None,
        postcode_count=var_39,
        persisted_count=var_38,
        target_csv_path=b"\x8ez=",
        updated_records=var_40,
    )
    assert var_41 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_42 = -3603
    assert var_42 == -3603
    var_43 = lambda *args, **kwargs: "HaP7"
    var_44 = "9"
    assert var_44 == "9"
    var_45 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_42,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_43,
        target_csv_path=var_44,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_45, location_extractor_.LocationExtractionResult)
    assert var_45.total_records is False
    assert var_45.extracted_count == (-69.462 + 2325j)
    assert var_45.missing_count == -3603
    assert var_45.city_count == ()
    assert var_45.area_count == [-125]
    assert var_45.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_45.target_csv_path == "9"
    assert var_45.updated_records == []
    assert var_45.issues == b"\xeaU\x06I"
    location_extractor_.EnumDict()


@pytest.mark.xfail(strict=True)
def test_89():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = 2
    assert var_7 == 2
    var_8 = 4424
    assert var_8 == 4424
    var_9 = 2
    assert var_9 == 2
    var_10 = 518
    assert var_10 == 518
    location_extractor_.PurePath(*1000000.0)


def test_90():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = 'zh";uL9\x0b-ACLB'
    assert var_2 == 'zh";uL9\x0b-ACLB'
    var_3 = "Manchester8apartment"
    assert var_3 == "Manchester8apartment"
    var_4 = location_extractor_.ExtractedLocation(raw_location=var_2, city=var_3)
    assert var_4 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_5 = location_extractor_.ExtractedLocation(raw_location=var_2)
    assert var_5 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_6 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_6 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_7 = -2581
    assert var_7 == -2581
    var_8 = 676
    assert var_8 == 676
    var_9 = location_extractor_.load_properties_csv()
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_6,
        missing_count=var_7,
        city_count=var_7,
        area_count=None,
        postcode_count=var_8,
        persisted_count=var_7,
        target_csv_path=b"\x8ez=",
        updated_records=var_9,
    )
    assert var_10 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_11 = 0
    assert var_11 == 0
    var_12 = 1713
    assert var_12 == 1713
    var_13 = "L!vdjZ/6CKKdb"
    assert var_13 == "L!vdjZ/6CKKdb"
    var_14 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_11,
        area_count=var_11,
        postcode_count=var_12,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_13,
    )
    assert var_14 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_15 = location_extractor_.format_location_extraction_report(result=var_14)
    assert (
        var_15
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_16 = repr
    location_extractor_.extract_location_details(raw_location=var_16)
    var_18 = 1
    assert var_18 == 1
    var_19 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_19
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_20 = location_extractor_.load_properties_csv()
    var_21 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_18,
        missing_count=var_18,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_18,
        postcode_count=var_18,
        persisted_count=[True, -657.18],
        target_csv_path=var_19,
        updated_records=var_20,
    )
    assert var_21 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_4.__eq__(other={})


def test_91():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_1 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_2 = 'zh";uL9\x0b-ACLB'
    assert var_2 == 'zh";uL9\x0b-ACLB'
    var_3 = "Manchester8apartment"
    assert var_3 == "Manchester8apartment"
    var_4 = location_extractor_.ExtractedLocation(raw_location=var_2, city=var_3)
    assert var_4 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_5 = location_extractor_.ExtractedLocation(raw_location=var_2)
    assert var_5 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_6 = 1890
    assert var_6 == 1890
    var_7 = '|,SN["='
    assert var_7 == '|,SN["='
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_6,
        city_count=False,
        area_count=var_6,
        postcode_count=var_6,
        persisted_count=var_6,
        target_csv_path=var_7,
        issues=-1,
    )
    assert var_8 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_9 = 1
    assert var_9 == 1
    var_10 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_10
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_11 = location_extractor_.load_properties_csv()
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_9,
        missing_count=var_9,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_9,
        postcode_count=var_9,
        persisted_count=[True, -657.18],
        target_csv_path=var_10,
        updated_records=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_13 = repr
    location_extractor_.extract_location_details(raw_location=var_13)
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_locations_from_records(records=var_13)


@pytest.mark.xfail(strict=True)
def test_92():
    var_0 = bytes
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -3773
    assert var_1 == -3773
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_0,
        persisted_count=var_1,
        target_csv_path=var_0,
        updated_records=var_0,
    )
    assert isinstance(var_2, location_extractor_.LocationExtractionResult)
    assert var_2.total_records is True
    assert var_2.extracted_count == ()
    assert var_2.missing_count == 2
    assert (
        var_2.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_2.area_count == "MOCK_COLLECT_"
    assert var_2.persisted_count == -3773
    assert var_2.issues == []
    location_extractor_.EnumDict(cls_name="H:)S(i\nD/WK\\d.`D(L")


@pytest.mark.xfail(strict=True)
def test_93():
    var_0 = -1995
    assert var_0 == -1995
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 3
    assert var_1 == 3
    var_2 = 2871
    assert var_2 == 2871
    var_3 = 3
    assert var_3 == 3
    var_4 = 0
    assert var_4 == 0
    var_5 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_5
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=var_0,
        extracted_count=False,
        missing_count=var_1,
        city_count=var_2,
        area_count=var_3,
        postcode_count=var_1,
        persisted_count=var_4,
        target_csv_path=var_5,
        issues=True,
    )
    assert var_6 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_7 = 1890
    assert var_7 == 1890
    var_8 = '|,SN["='
    assert var_8 == '|,SN["='
    var_9 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_7,
        city_count=False,
        area_count=var_7,
        postcode_count=var_7,
        persisted_count=var_7,
        target_csv_path=var_8,
        issues=-1,
    )
    assert var_9 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_10 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_10 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_11 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_11 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_12 = 'zh";uL9\x0b-ACLB'
    assert var_12 == 'zh";uL9\x0b-ACLB'
    var_13 = "Manchester8apartment"
    assert var_13 == "Manchester8apartment"
    var_14 = location_extractor_.ExtractedLocation(raw_location=var_12, city=var_13)
    assert var_14 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_15 = location_extractor_.load_properties_csv()
    var_16 = False
    assert var_16 is False
    var_17 = location_extractor_.extract_locations_from_records(
        records=var_15, include_component_columns=var_16
    )
    assert var_17 == LocationExtractionResult(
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
    var_18 = "+"
    assert var_18 == "+"
    var_19 = location_extractor_.ExtractedLocation(
        raw_location=var_13, formatted_location=var_18
    )
    assert var_19 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    location_extractor_.format_location_extraction_report(result=var_5)


def test_94():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_5 = -3603
    assert var_5 == -3603
    var_6 = lambda *args, **kwargs: "HaP7"
    var_7 = "9"
    assert var_7 == "9"
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_5,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_6,
        target_csv_path=var_7,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_8, location_extractor_.LocationExtractionResult)
    assert var_8.total_records is False
    assert var_8.extracted_count == (-69.462 + 2325j)
    assert var_8.missing_count == -3603
    assert var_8.city_count == ()
    assert var_8.area_count == [-125]
    assert var_8.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_8.target_csv_path == "9"
    assert var_8.updated_records == []
    assert var_8.issues == b"\xeaU\x06I"
    var_9 = 1
    assert var_9 == 1
    var_10 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_10
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_11 = location_extractor_.load_properties_csv()
    var_12 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_9,
        missing_count=var_9,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_9,
        postcode_count=var_9,
        persisted_count=[True, -657.18],
        target_csv_path=var_10,
        updated_records=var_11,
    )
    assert var_12 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_13 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_13 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_14 = -2581
    assert var_14 == -2581
    var_15 = 676
    assert var_15 == 676
    var_16 = location_extractor_.load_properties_csv()
    var_17 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_13,
        missing_count=var_14,
        city_count=var_14,
        area_count=None,
        postcode_count=var_15,
        persisted_count=var_14,
        target_csv_path=b"\x8ez=",
        updated_records=var_16,
    )
    assert var_17 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_18 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_18 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_19 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_19 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_20 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_20 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_21 = 'zh";uL9\x0b-ACLB'
    assert var_21 == 'zh";uL9\x0b-ACLB'
    var_22 = "Manchester8apartment"
    assert var_22 == "Manchester8apartment"
    var_23 = location_extractor_.ExtractedLocation(raw_location=var_21, city=var_22)
    assert var_23 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_24 = location_extractor_.ExtractedLocation(raw_location=var_21)
    assert var_24 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_25 = 0
    assert var_25 == 0
    var_26 = 1713
    assert var_26 == 1713
    var_27 = "L!vdjZ/6CKKdb"
    assert var_27 == "L!vdjZ/6CKKdb"
    var_28 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_25,
        area_count=var_25,
        postcode_count=var_26,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_27,
    )
    assert var_28 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_29 = location_extractor_.format_location_extraction_report(result=var_28)
    assert (
        var_29
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_30 = repr
    location_extractor_.extract_location_details(raw_location=var_30)
    var_32 = -1995
    assert var_32 == -1995
    var_33 = 3
    assert var_33 == 3
    var_34 = 2871
    assert var_34 == 2871
    var_35 = 3
    assert var_35 == 3
    var_36 = 0
    assert var_36 == 0
    var_37 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_37
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_38 = location_extractor_.LocationExtractionResult(
        total_records=var_32,
        extracted_count=False,
        missing_count=var_33,
        city_count=var_34,
        area_count=var_35,
        postcode_count=var_33,
        persisted_count=var_36,
        target_csv_path=var_37,
        issues=True,
    )
    assert var_38 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_39 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_39 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_40 = 'zh";uL9\x0b-ACLB'
    assert var_40 == 'zh";uL9\x0b-ACLB'
    var_41 = "Manchester8apartment"
    assert var_41 == "Manchester8apartment"
    var_42 = location_extractor_.ExtractedLocation(raw_location=var_40, city=var_41)
    assert var_42 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_43 = location_extractor_.load_properties_csv()
    var_44 = False
    assert var_44 is False
    var_45 = location_extractor_.extract_locations_from_records(
        records=var_43, include_component_columns=var_44
    )
    assert var_45 == LocationExtractionResult(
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
    var_46 = "+"
    assert var_46 == "+"
    var_47 = location_extractor_.ExtractedLocation(
        raw_location=var_41, formatted_location=var_46
    )
    assert var_47 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_locations_from_records(records=var_12)


def test_95():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = 0
    assert var_7 == 0
    var_8 = 1713
    assert var_8 == 1713
    var_9 = "L!vdjZ/6CKKdb"
    assert var_9 == "L!vdjZ/6CKKdb"
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_7,
        area_count=var_7,
        postcode_count=var_8,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_9,
    )
    assert var_10 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_11 = location_extractor_.format_location_extraction_report(result=var_10)
    assert (
        var_11
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_12 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_12 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_13 = 'zh";uL9\x0b-ACLB'
    assert var_13 == 'zh";uL9\x0b-ACLB'
    var_14 = "Manchester8apartment"
    assert var_14 == "Manchester8apartment"
    var_15 = location_extractor_.ExtractedLocation(raw_location=var_13, city=var_14)
    assert var_15 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_16 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_16 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_17 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_17 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_18 = 'zh";uL9\x0b-ACLB'
    assert var_18 == 'zh";uL9\x0b-ACLB'
    var_19 = "Manchester8apartment"
    assert var_19 == "Manchester8apartment"
    var_20 = location_extractor_.ExtractedLocation(raw_location=var_18, city=var_19)
    assert var_20 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_21 = location_extractor_.ExtractedLocation(raw_location=var_18)
    assert var_21 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_22 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_22 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_23 = 70
    assert var_23 == 70
    var_24 = "BS"
    assert var_24 == "BS"
    var_25 = "Filter by source type ("
    assert var_25 == "Filter by source type ("
    var_26 = location_extractor_.LocationIssue(
        index=var_23,
        property_id=var_24,
        issue_type=None,
        raw_location=var_24,
        reason=var_25,
    )
    assert var_26 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_27 = -1995
    assert var_27 == -1995
    var_28 = 3
    assert var_28 == 3
    var_29 = 2871
    assert var_29 == 2871
    var_30 = 3
    assert var_30 == 3
    var_31 = 0
    assert var_31 == 0
    var_32 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_32
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_33 = location_extractor_.LocationExtractionResult(
        total_records=var_27,
        extracted_count=False,
        missing_count=var_28,
        city_count=var_29,
        area_count=var_30,
        postcode_count=var_28,
        persisted_count=var_31,
        target_csv_path=var_32,
        issues=True,
    )
    assert var_33 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_34 = 1890
    assert var_34 == 1890
    var_35 = '|,SN["='
    assert var_35 == '|,SN["='
    var_36 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_34,
        city_count=False,
        area_count=var_34,
        postcode_count=var_34,
        persisted_count=var_34,
        target_csv_path=var_35,
        issues=-1,
    )
    assert var_36 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_37 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_37 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_38 = -2581
    assert var_38 == -2581
    var_39 = 676
    assert var_39 == 676
    var_40 = location_extractor_.load_properties_csv()
    var_41 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_37,
        missing_count=var_38,
        city_count=var_38,
        area_count=None,
        postcode_count=var_39,
        persisted_count=var_38,
        target_csv_path=b"\x8ez=",
        updated_records=var_40,
    )
    assert var_41 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_42 = -3603
    assert var_42 == -3603
    var_43 = lambda *args, **kwargs: "HaP7"
    var_44 = "9"
    assert var_44 == "9"
    var_45 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_42,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_43,
        target_csv_path=var_44,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_45, location_extractor_.LocationExtractionResult)
    assert var_45.total_records is False
    assert var_45.extracted_count == (-69.462 + 2325j)
    assert var_45.missing_count == -3603
    assert var_45.city_count == ()
    assert var_45.area_count == [-125]
    assert var_45.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_45.target_csv_path == "9"
    assert var_45.updated_records == []
    assert var_45.issues == b"\xeaU\x06I"
    var_46 = bytes
    var_47 = -3773
    assert var_47 == -3773
    var_48 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_46,
        persisted_count=var_47,
        target_csv_path=var_46,
        updated_records=var_46,
    )
    assert isinstance(var_48, location_extractor_.LocationExtractionResult)
    assert var_48.total_records is True
    assert var_48.extracted_count == ()
    assert var_48.missing_count == 2
    assert (
        var_48.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_48.area_count == "MOCK_COLLECT_"
    assert var_48.persisted_count == -3773
    assert var_48.issues == []
    var_49 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_49 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_50 = 'zh";uL9\x0b-ACLB'
    assert var_50 == 'zh";uL9\x0b-ACLB'
    var_51 = "Manchester8apartment"
    assert var_51 == "Manchester8apartment"
    var_52 = location_extractor_.ExtractedLocation(raw_location=var_50, city=var_51)
    assert var_52 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_53 = location_extractor_.load_properties_csv()
    var_54 = False
    assert var_54 is False
    var_55 = location_extractor_.extract_locations_from_records(
        records=var_53, include_component_columns=var_54
    )
    assert var_55 == LocationExtractionResult(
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
    var_56 = "+"
    assert var_56 == "+"
    var_57 = location_extractor_.ExtractedLocation(
        raw_location=var_51, formatted_location=var_56
    )
    assert var_57 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_locations_from_records(
            records=var_46, include_component_columns=()
        )


def test_96():
    location_extractor_.extract_location_details(
        raw_location=complex(2281.72874, -1430.8744)
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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


def test_97():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_4 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_5 = 'zh";uL9\x0b-ACLB'
    assert var_5 == 'zh";uL9\x0b-ACLB'
    var_6 = "Manchester8apartment"
    assert var_6 == "Manchester8apartment"
    var_7 = location_extractor_.ExtractedLocation(raw_location=var_5, city=var_6)
    assert var_7 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_8 = location_extractor_.load_properties_csv()
    var_9 = False
    assert var_9 is False
    var_10 = location_extractor_.extract_locations_from_records(
        records=var_8, include_component_columns=var_9
    )
    assert var_10 == LocationExtractionResult(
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
    var_11 = "+"
    assert var_11 == "+"
    var_12 = location_extractor_.ExtractedLocation(
        raw_location=var_6, formatted_location=var_11
    )
    assert var_12 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_7.__eq__(other=var_2)


def test_98():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 70
    assert var_1 == 70
    var_2 = "BS"
    assert var_2 == "BS"
    var_3 = "Filter by source type ("
    assert var_3 == "Filter by source type ("
    var_4 = location_extractor_.LocationIssue(
        index=var_1,
        property_id=var_2,
        issue_type=None,
        raw_location=var_2,
        reason=var_3,
    )
    assert var_4 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_5 = 0
    assert var_5 == 0
    var_6 = 1713
    assert var_6 == 1713
    var_7 = "L!vdjZ/6CKKdb"
    assert var_7 == "L!vdjZ/6CKKdb"
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_5,
        area_count=var_5,
        postcode_count=var_6,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_7,
    )
    assert var_8 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_9 = location_extractor_.format_location_extraction_report(result=var_8)
    assert (
        var_9
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_10 = 1
    assert var_10 == 1
    var_11 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_11
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_12 = location_extractor_.load_properties_csv()
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_10,
        missing_count=var_10,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_10,
        postcode_count=var_10,
        persisted_count=[True, -657.18],
        target_csv_path=var_11,
        updated_records=var_12,
    )
    assert var_13 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_14 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_14 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = 'zh";uL9\x0b-ACLB'
    assert var_16 == 'zh";uL9\x0b-ACLB'
    var_17 = "Manchester8apartment"
    assert var_17 == "Manchester8apartment"
    var_18 = location_extractor_.ExtractedLocation(raw_location=var_16, city=var_17)
    assert var_18 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_19 = location_extractor_.ExtractedLocation(raw_location=var_16)
    assert var_19 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_20 = 1890
    assert var_20 == 1890
    var_21 = '|,SN["='
    assert var_21 == '|,SN["='
    var_22 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_20,
        city_count=False,
        area_count=var_20,
        postcode_count=var_20,
        persisted_count=var_20,
        target_csv_path=var_21,
        issues=-1,
    )
    assert var_22 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_23 = bytes
    var_24 = -3773
    assert var_24 == -3773
    var_25 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_23,
        persisted_count=var_24,
        target_csv_path=var_23,
        updated_records=var_23,
    )
    assert isinstance(var_25, location_extractor_.LocationExtractionResult)
    assert var_25.total_records is True
    assert var_25.extracted_count == ()
    assert var_25.missing_count == 2
    assert (
        var_25.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_25.area_count == "MOCK_COLLECT_"
    assert var_25.persisted_count == -3773
    assert var_25.issues == []
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_and_store_locations(
            records={False, False, 0.0}, persist={2090, False, 2090.75}
        )


@pytest.mark.xfail(strict=True)
def test_99():
    location_extractor_.EnumDict()


def test_100():
    var_0 = 0
    assert var_0 == 0
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 1713
    assert var_1 == 1713
    var_2 = "L!vdjZ/6CKKdb"
    assert var_2 == "L!vdjZ/6CKKdb"
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_0,
        area_count=var_0,
        postcode_count=var_1,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_4 = location_extractor_.format_location_extraction_report(result=var_3)
    assert (
        var_4
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = -2581
    assert var_6 == -2581
    var_7 = 676
    assert var_7 == 676
    var_8 = location_extractor_.load_properties_csv()
    var_9 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_5,
        missing_count=var_6,
        city_count=var_6,
        area_count=None,
        postcode_count=var_7,
        persisted_count=var_6,
        target_csv_path=b"\x8ez=",
        updated_records=var_8,
    )
    assert var_9 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_10 = -3603
    assert var_10 == -3603
    var_11 = lambda *args, **kwargs: "HaP7"
    var_12 = "9"
    assert var_12 == "9"
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_10,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_11,
        target_csv_path=var_12,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_13, location_extractor_.LocationExtractionResult)
    assert var_13.total_records is False
    assert var_13.extracted_count == (-69.462 + 2325j)
    assert var_13.missing_count == -3603
    assert var_13.city_count == ()
    assert var_13.area_count == [-125]
    assert var_13.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_13.target_csv_path == "9"
    assert var_13.updated_records == []
    assert var_13.issues == b"\xeaU\x06I"
    var_14 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_14 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_15 = -2581
    assert var_15 == -2581
    var_16 = 676
    assert var_16 == 676
    var_17 = location_extractor_.load_properties_csv()
    var_18 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_14,
        missing_count=var_15,
        city_count=var_15,
        area_count=None,
        postcode_count=var_16,
        persisted_count=var_15,
        target_csv_path=b"\x8ez=",
        updated_records=var_17,
    )
    assert var_18 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_19 = 1890
    assert var_19 == 1890
    var_20 = '|,SN["='
    assert var_20 == '|,SN["='
    var_21 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_19,
        city_count=False,
        area_count=var_19,
        postcode_count=var_19,
        persisted_count=var_19,
        target_csv_path=var_20,
        issues=-1,
    )
    assert var_21 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_22 = 5
    assert var_22 == 5
    var_23 = "sI"
    assert var_23 == "sI"
    var_24 = location_extractor_.LocationIssue(
        index=var_22,
        property_id=2039,
        issue_type=var_23,
        raw_location={},
        reason=var_23,
    )
    assert var_24 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_25 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_25 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_26 = 70
    assert var_26 == 70
    var_27 = "BS"
    assert var_27 == "BS"
    var_28 = "Filter by source type ("
    assert var_28 == "Filter by source type ("
    var_29 = location_extractor_.LocationIssue(
        index=var_26,
        property_id=var_27,
        issue_type=None,
        raw_location=var_27,
        reason=var_28,
    )
    assert var_29 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_30 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_30 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_31 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_31 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_32 = 'zh";uL9\x0b-ACLB'
    assert var_32 == 'zh";uL9\x0b-ACLB'
    var_33 = "Manchester8apartment"
    assert var_33 == "Manchester8apartment"
    var_34 = location_extractor_.ExtractedLocation(raw_location=var_32, city=var_33)
    assert var_34 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_35 = location_extractor_.load_properties_csv()
    var_36 = False
    assert var_36 is False
    var_37 = location_extractor_.extract_locations_from_records(
        records=var_35, include_component_columns=var_36
    )
    assert var_37 == LocationExtractionResult(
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
    var_38 = "+"
    assert var_38 == "+"
    var_39 = location_extractor_.ExtractedLocation(
        raw_location=var_33, formatted_location=var_38
    )
    assert var_39 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_40 = -1995
    assert var_40 == -1995
    var_41 = 3
    assert var_41 == 3
    var_42 = 2871
    assert var_42 == 2871
    var_43 = 3
    assert var_43 == 3
    var_44 = 0
    assert var_44 == 0
    var_45 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_45
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_46 = location_extractor_.LocationExtractionResult(
        total_records=var_40,
        extracted_count=False,
        missing_count=var_41,
        city_count=var_42,
        area_count=var_43,
        postcode_count=var_41,
        persisted_count=var_44,
        target_csv_path=var_45,
        issues=True,
    )
    assert var_46 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_47 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_47 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_48 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_48 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_49 = 'zh";uL9\x0b-ACLB'
    assert var_49 == 'zh";uL9\x0b-ACLB'
    var_50 = "Manchester8apartment"
    assert var_50 == "Manchester8apartment"
    var_51 = location_extractor_.ExtractedLocation(raw_location=var_49, city=var_50)
    assert var_51 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_52 = location_extractor_.ExtractedLocation(raw_location=var_49)
    assert var_52 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    location_extractor_.extract_location_details(raw_location=-945)


@pytest.mark.xfail(strict=True)
def test_101():
    var_0 = 1
    assert var_0 == 1
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_1
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_2 = location_extractor_.load_properties_csv()
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_0,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_0,
        postcode_count=var_0,
        persisted_count=[True, -657.18],
        target_csv_path=var_1,
        updated_records=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_4 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_4 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = 'zh";uL9\x0b-ACLB'
    assert var_6 == 'zh";uL9\x0b-ACLB'
    var_7 = "Manchester8apartment"
    assert var_7 == "Manchester8apartment"
    var_8 = location_extractor_.ExtractedLocation(raw_location=var_6, city=var_7)
    assert var_8 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_9 = location_extractor_.load_properties_csv()
    var_10 = False
    assert var_10 is False
    var_11 = location_extractor_.extract_locations_from_records(
        records=var_9, include_component_columns=var_10
    )
    assert var_11 == LocationExtractionResult(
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
    var_12 = "+"
    assert var_12 == "+"
    var_13 = location_extractor_.ExtractedLocation(
        raw_location=var_7, formatted_location=var_12
    )
    assert var_13 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_14 = bytes
    var_15 = -3773
    assert var_15 == -3773
    var_16 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_14,
        persisted_count=var_15,
        target_csv_path=var_14,
        updated_records=var_14,
    )
    assert isinstance(var_16, location_extractor_.LocationExtractionResult)
    assert var_16.total_records is True
    assert var_16.extracted_count == ()
    assert var_16.missing_count == 2
    assert (
        var_16.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_16.area_count == "MOCK_COLLECT_"
    assert var_16.persisted_count == -3773
    assert var_16.issues == []
    var_17 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_17 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_18 = 'zh";uL9\x0b-ACLB'
    assert var_18 == 'zh";uL9\x0b-ACLB'
    var_19 = "Manchester8apartment"
    assert var_19 == "Manchester8apartment"
    var_20 = location_extractor_.ExtractedLocation(raw_location=var_18, city=var_19)
    assert var_20 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_21 = 5
    assert var_21 == 5
    var_22 = "sI"
    assert var_22 == "sI"
    var_23 = location_extractor_.LocationIssue(
        index=var_21,
        property_id=2039,
        issue_type=var_22,
        raw_location={},
        reason=var_22,
    )
    assert var_23 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    location_extractor_.EnumDict()


@pytest.mark.xfail(strict=True)
def test_102():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_4 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_5 = bytes
    var_6 = -3773
    assert var_6 == -3773
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_5,
        persisted_count=var_6,
        target_csv_path=var_5,
        updated_records=var_5,
    )
    assert isinstance(var_7, location_extractor_.LocationExtractionResult)
    assert var_7.total_records is True
    assert var_7.extracted_count == ()
    assert var_7.missing_count == 2
    assert (
        var_7.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_7.area_count == "MOCK_COLLECT_"
    assert var_7.persisted_count == -3773
    assert var_7.issues == []
    var_8 = 1890
    assert var_8 == 1890
    var_9 = '|,SN["='
    assert var_9 == '|,SN["='
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_8,
        city_count=False,
        area_count=var_8,
        postcode_count=var_8,
        persisted_count=var_8,
        target_csv_path=var_9,
        issues=-1,
    )
    assert var_10 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_11 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_11 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_12 = 'zh";uL9\x0b-ACLB'
    assert var_12 == 'zh";uL9\x0b-ACLB'
    var_13 = "Manchester8apartment"
    assert var_13 == "Manchester8apartment"
    var_14 = location_extractor_.ExtractedLocation(raw_location=var_12, city=var_13)
    assert var_14 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_15 = location_extractor_.load_properties_csv()
    var_16 = False
    assert var_16 is False
    var_17 = location_extractor_.extract_locations_from_records(
        records=var_15, include_component_columns=var_16
    )
    assert var_17 == LocationExtractionResult(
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
    var_18 = -1995
    assert var_18 == -1995
    var_19 = 3
    assert var_19 == 3
    var_20 = 2871
    assert var_20 == 2871
    var_21 = 3
    assert var_21 == 3
    var_22 = 0
    assert var_22 == 0
    var_23 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_23
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_24 = location_extractor_.LocationExtractionResult(
        total_records=var_18,
        extracted_count=False,
        missing_count=var_19,
        city_count=var_20,
        area_count=var_21,
        postcode_count=var_19,
        persisted_count=var_22,
        target_csv_path=var_23,
        issues=True,
    )
    assert var_24 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    location_extractor_.EnumDict()


def test_103():
    var_0 = -1995
    assert var_0 == -1995
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 3
    assert var_1 == 3
    var_2 = 2871
    assert var_2 == 2871
    var_3 = 3
    assert var_3 == 3
    var_4 = 0
    assert var_4 == 0
    var_5 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_5
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=var_0,
        extracted_count=False,
        missing_count=var_1,
        city_count=var_2,
        area_count=var_3,
        postcode_count=var_1,
        persisted_count=var_4,
        target_csv_path=var_5,
        issues=True,
    )
    assert var_6 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_7 = 1
    assert var_7 == 1
    var_8 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_8
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_9 = location_extractor_.load_properties_csv()
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_7,
        missing_count=var_7,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_7,
        postcode_count=var_7,
        persisted_count=[True, -657.18],
        target_csv_path=var_8,
        updated_records=var_9,
    )
    assert var_10 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_11 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_11 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_12 = 'zh";uL9\x0b-ACLB'
    assert var_12 == 'zh";uL9\x0b-ACLB'
    var_13 = "Manchester8apartment"
    assert var_13 == "Manchester8apartment"
    var_14 = location_extractor_.ExtractedLocation(raw_location=var_12, city=var_13)
    assert var_14 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_15 = repr
    location_extractor_.extract_location_details(raw_location=var_15)
    var_6.__eq__(other=var_15)


@pytest.mark.xfail(strict=True)
def test_104():
    var_0 = 0
    assert var_0 == 0
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 1713
    assert var_1 == 1713
    var_2 = "L!vdjZ/6CKKdb"
    assert var_2 == "L!vdjZ/6CKKdb"
    var_3 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_0,
        area_count=var_0,
        postcode_count=var_1,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_2,
    )
    assert var_3 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_4 = location_extractor_.format_location_extraction_report(result=var_3)
    assert (
        var_4
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_5 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_5 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_6 = -2581
    assert var_6 == -2581
    var_7 = 676
    assert var_7 == 676
    var_8 = location_extractor_.load_properties_csv()
    var_9 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_5,
        missing_count=var_6,
        city_count=var_6,
        area_count=None,
        postcode_count=var_7,
        persisted_count=var_6,
        target_csv_path=b"\x8ez=",
        updated_records=var_8,
    )
    assert var_9 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_10 = -3603
    assert var_10 == -3603
    var_11 = lambda *args, **kwargs: "HaP7"
    var_12 = "9"
    assert var_12 == "9"
    var_13 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_10,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_11,
        target_csv_path=var_12,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_13, location_extractor_.LocationExtractionResult)
    assert var_13.total_records is False
    assert var_13.extracted_count == (-69.462 + 2325j)
    assert var_13.missing_count == -3603
    assert var_13.city_count == ()
    assert var_13.area_count == [-125]
    assert var_13.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_13.target_csv_path == "9"
    assert var_13.updated_records == []
    assert var_13.issues == b"\xeaU\x06I"
    var_14 = repr
    location_extractor_.extract_location_details(raw_location=var_14)
    var_16 = location_extractor_.ExtractedLocation(raw_location=var_14, postcode=var_14)
    assert isinstance(var_16, location_extractor_.ExtractedLocation)
    assert var_16.city == ""
    assert var_16.area == ""
    assert var_16.formatted_location == ""
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_17 = 5
    assert var_17 == 5
    var_18 = "sI"
    assert var_18 == "sI"
    var_19 = location_extractor_.LocationIssue(
        index=var_17,
        property_id=2039,
        issue_type=var_18,
        raw_location={},
        reason=var_18,
    )
    assert var_19 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_20 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_20 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_21 = -2581
    assert var_21 == -2581
    var_22 = 676
    assert var_22 == 676
    var_23 = location_extractor_.load_properties_csv()
    var_24 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_20,
        missing_count=var_21,
        city_count=var_21,
        area_count=None,
        postcode_count=var_22,
        persisted_count=var_21,
        target_csv_path=b"\x8ez=",
        updated_records=var_23,
    )
    assert var_24 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_25 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_25 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_26 = 70
    assert var_26 == 70
    var_27 = "BS"
    assert var_27 == "BS"
    var_28 = "Filter by source type ("
    assert var_28 == "Filter by source type ("
    var_29 = location_extractor_.LocationIssue(
        index=var_26,
        property_id=var_27,
        issue_type=None,
        raw_location=var_27,
        reason=var_28,
    )
    assert var_29 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_30 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_30 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_31 = 'zh";uL9\x0b-ACLB'
    assert var_31 == 'zh";uL9\x0b-ACLB'
    var_32 = "Manchester8apartment"
    assert var_32 == "Manchester8apartment"
    var_33 = location_extractor_.ExtractedLocation(raw_location=var_31, city=var_32)
    assert var_33 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_34 = location_extractor_.load_properties_csv()
    var_35 = False
    assert var_35 is False
    var_36 = location_extractor_.extract_locations_from_records(
        records=var_34, include_component_columns=var_35
    )
    assert var_36 == LocationExtractionResult(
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
    var_37 = 1890
    assert var_37 == 1890
    var_38 = '|,SN["='
    assert var_38 == '|,SN["='
    var_39 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_37,
        city_count=False,
        area_count=var_37,
        postcode_count=var_37,
        persisted_count=var_37,
        target_csv_path=var_38,
        issues=-1,
    )
    assert var_39 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_40 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_40 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    location_extractor_.format_location_extraction_report(result=None)


def test_105():
    var_0 = bytes
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -3773
    assert var_1 == -3773
    var_2 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_0,
        persisted_count=var_1,
        target_csv_path=var_0,
        updated_records=var_0,
    )
    assert isinstance(var_2, location_extractor_.LocationExtractionResult)
    assert var_2.total_records is True
    assert var_2.extracted_count == ()
    assert var_2.missing_count == 2
    assert (
        var_2.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_2.area_count == "MOCK_COLLECT_"
    assert var_2.persisted_count == -3773
    assert var_2.issues == []
    var_3 = 5
    assert var_3 == 5
    var_4 = "sI"
    assert var_4 == "sI"
    var_5 = location_extractor_.LocationIssue(
        index=var_3, property_id=2039, issue_type=var_4, raw_location={}, reason=var_4
    )
    assert var_5 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_6 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_6 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_7 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_7 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_8 = 'zh";uL9\x0b-ACLB'
    assert var_8 == 'zh";uL9\x0b-ACLB'
    var_9 = "Manchester8apartment"
    assert var_9 == "Manchester8apartment"
    var_10 = location_extractor_.ExtractedLocation(raw_location=var_8, city=var_9)
    assert var_10 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_11 = location_extractor_.ExtractedLocation(raw_location=var_8)
    assert var_11 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_12 = 1890
    assert var_12 == 1890
    var_13 = '|,SN["='
    assert var_13 == '|,SN["='
    var_14 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_12,
        city_count=False,
        area_count=var_12,
        postcode_count=var_12,
        persisted_count=var_12,
        target_csv_path=var_13,
        issues=-1,
    )
    assert var_14 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = 'zh";uL9\x0b-ACLB'
    assert var_16 == 'zh";uL9\x0b-ACLB'
    var_17 = "Manchester8apartment"
    assert var_17 == "Manchester8apartment"
    var_18 = location_extractor_.ExtractedLocation(raw_location=var_16, city=var_17)
    assert var_18 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_19 = location_extractor_.load_properties_csv()
    var_20 = False
    assert var_20 is False
    var_21 = location_extractor_.extract_locations_from_records(
        records=var_19, include_component_columns=var_20
    )
    assert var_21 == LocationExtractionResult(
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
    var_22 = 5
    assert var_22 == 5
    var_23 = "sI"
    assert var_23 == "sI"
    var_24 = location_extractor_.LocationIssue(
        index=var_22,
        property_id=2039,
        issue_type=var_23,
        raw_location={},
        reason=var_23,
    )
    assert var_24 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_25 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_25 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    location_extractor_.extract_location_details(raw_location=var_24)
    var_27 = -1995
    assert var_27 == -1995
    var_28 = 3
    assert var_28 == 3
    var_29 = 2871
    assert var_29 == 2871
    var_30 = 3
    assert var_30 == 3
    var_31 = 0
    assert var_31 == 0
    var_32 = "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    assert (
        var_32
        == "monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates"
    )
    var_33 = location_extractor_.LocationExtractionResult(
        total_records=var_27,
        extracted_count=False,
        missing_count=var_28,
        city_count=var_29,
        area_count=var_30,
        postcode_count=var_28,
        persisted_count=var_31,
        target_csv_path=var_32,
        issues=True,
    )
    assert var_33 == LocationExtractionResult(
        total_records=-1995,
        extracted_count=False,
        missing_count=3,
        city_count=2871,
        area_count=3,
        postcode_count=3,
        persisted_count=0,
        target_csv_path="monthly_rent{Oxford{Source location (URL or path) must be non-empty.{--allow-duplicates",
        updated_records=[],
        issues=True,
    )
    var_34 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_34 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_35 = 'zh";uL9\x0b-ACLB'
    assert var_35 == 'zh";uL9\x0b-ACLB'
    var_36 = "Manchester8apartment"
    assert var_36 == "Manchester8apartment"
    var_37 = location_extractor_.ExtractedLocation(raw_location=var_35, city=var_36)
    assert var_37 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_38 = location_extractor_.load_properties_csv()
    var_39 = False
    assert var_39 is False
    var_40 = location_extractor_.extract_locations_from_records(
        records=var_38, include_component_columns=var_39
    )
    assert var_40 == LocationExtractionResult(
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
    var_41 = "+"
    assert var_41 == "+"
    var_42 = location_extractor_.ExtractedLocation(
        raw_location=var_36, formatted_location=var_41
    )
    assert var_42 == ExtractedLocation(
        raw_location="Manchester8apartment",
        city="",
        area="",
        postcode="",
        formatted_location="+",
    )
    var_40.__eq__(other=var_0)


def test_106():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = 'zh";uL9\x0b-ACLB'
    assert var_1 == 'zh";uL9\x0b-ACLB'
    var_2 = "Manchester8apartment"
    assert var_2 == "Manchester8apartment"
    var_3 = location_extractor_.ExtractedLocation(raw_location=var_1, city=var_2)
    assert var_3 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = location_extractor_.load_properties_csv()
    var_5 = False
    assert var_5 is False
    var_6 = location_extractor_.extract_locations_from_records(
        records=var_4, include_component_columns=var_5
    )
    assert var_6 == LocationExtractionResult(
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
    var_7 = 0
    assert var_7 == 0
    var_8 = 1713
    assert var_8 == 1713
    var_9 = "L!vdjZ/6CKKdb"
    assert var_9 == "L!vdjZ/6CKKdb"
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=complex(1829.069, -3119.8412543),
        city_count=var_7,
        area_count=var_7,
        postcode_count=var_8,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path=var_9,
    )
    assert var_10 == LocationExtractionResult(
        total_records=False,
        extracted_count={},
        missing_count=(1829.069 - 3119.8412543j),
        city_count=0,
        area_count=0,
        postcode_count=1713,
        persisted_count=b"\xde\xb9\xfe\xbe\xa8",
        target_csv_path="L!vdjZ/6CKKdb",
        updated_records=[],
        issues=[],
    )
    var_11 = location_extractor_.format_location_extraction_report(result=var_10)
    assert (
        var_11
        == "======================================================================\n                 PROPERTY LOCATION EXTRACTION REPORT                 \n======================================================================\nTotal Records      : False\nExtracted Valid    : {}\n  - With City      : 0\n  - With Area      : 0\n  - With Postcode  : 1713\nMissing Locations  : (1829.069-3119.8412543j)\nRecords Stored     : b'\\xde\\xb9\\xfe\\xbe\\xa8' -> L!vdjZ/6CKKdb\n----------------------------------------------------------------------\nAll property records contain identifiable location information.\n======================================================================"
    )
    var_12 = repr
    location_extractor_.extract_location_details(raw_location=var_12)
    var_14 = location_extractor_.ExtractedLocation(raw_location=var_12, postcode=var_12)
    assert isinstance(var_14, location_extractor_.ExtractedLocation)
    assert var_14.city == ""
    assert var_14.area == ""
    assert var_14.formatted_location == ""
    var_15 = repr
    location_extractor_.extract_location_details(raw_location=var_15)
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_locations_from_records(records=var_12)


@pytest.mark.xfail(strict=True)
def test_107():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    location_extractor_.extract_and_store_locations(
        target_csv_path=-1582.85, persist=None, include_component_columns=-65.1
    )


@pytest.mark.xfail(strict=True)
def test_108():
    var_0 = False
    assert var_0 is False
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    location_extractor_.extract_and_store_locations(
        target_csv_path=[181.21, 3728.18, 100], include_component_columns=var_0
    )


def test_109():
    var_0 = 5
    assert var_0 == 5
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "sI"
    assert var_1 == "sI"
    var_2 = location_extractor_.LocationIssue(
        index=var_0, property_id=2039, issue_type=var_1, raw_location={}, reason=var_1
    )
    assert var_2 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_3 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_3 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_4 = -2581
    assert var_4 == -2581
    var_5 = 676
    assert var_5 == 676
    var_6 = location_extractor_.load_properties_csv()
    var_7 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_3,
        missing_count=var_4,
        city_count=var_4,
        area_count=None,
        postcode_count=var_5,
        persisted_count=var_4,
        target_csv_path=b"\x8ez=",
        updated_records=var_6,
    )
    assert var_7 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_8 = -3603
    assert var_8 == -3603
    var_9 = lambda *args, **kwargs: "HaP7"
    var_10 = "9"
    assert var_10 == "9"
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_8,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_9,
        target_csv_path=var_10,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_11, location_extractor_.LocationExtractionResult)
    assert var_11.total_records is False
    assert var_11.extracted_count == (-69.462 + 2325j)
    assert var_11.missing_count == -3603
    assert var_11.city_count == ()
    assert var_11.area_count == [-125]
    assert var_11.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_11.target_csv_path == "9"
    assert var_11.updated_records == []
    assert var_11.issues == b"\xeaU\x06I"
    var_12 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_12 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_13 = 70
    assert var_13 == 70
    var_14 = "BS"
    assert var_14 == "BS"
    var_15 = "Filter by source type ("
    assert var_15 == "Filter by source type ("
    var_16 = location_extractor_.LocationIssue(
        index=var_13,
        property_id=var_14,
        issue_type=None,
        raw_location=var_14,
        reason=var_15,
    )
    assert var_16 == LocationIssue(
        index=70,
        property_id="BS",
        issue_type=None,
        raw_location="BS",
        reason="Filter by source type (",
    )
    var_17 = bytes
    var_18 = -3773
    assert var_18 == -3773
    var_19 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_17,
        persisted_count=var_18,
        target_csv_path=var_17,
        updated_records=var_17,
    )
    assert isinstance(var_19, location_extractor_.LocationExtractionResult)
    assert var_19.total_records is True
    assert var_19.extracted_count == ()
    assert var_19.missing_count == 2
    assert (
        var_19.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_19.area_count == "MOCK_COLLECT_"
    assert var_19.persisted_count == -3773
    assert var_19.issues == []
    var_20 = "D\x0b.:9{B85cFb_Na"
    assert var_20 == "D\x0b.:9{B85cFb_Na"
    var_21 = location_extractor_.ExtractedLocation(
        raw_location=var_3, area=var_20, formatted_location=var_1
    )
    assert var_21 == ExtractedLocation(
        raw_location=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        city="",
        area="D\x0b.:9{B85cFb_Na",
        postcode="",
        formatted_location="sI",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_21.__eq__(other=var_9)


@pytest.mark.xfail(strict=True)
def test_110():
    var_0 = 5
    assert var_0 == 5
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = "sI"
    assert var_1 == "sI"
    var_2 = location_extractor_.LocationIssue(
        index=var_0, property_id=2039, issue_type=var_1, raw_location={}, reason=var_1
    )
    assert var_2 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_3 = location_extractor_.extract_location_details(
        raw_location={"/": ").", "Location": False, "3": True}
    )
    assert var_3 == ExtractedLocation(
        raw_location="{'/': ').', 'Location': False, '3': True}",
        city="'3': True}",
        area="{'/': ' .', 'Location': False",
        postcode="",
        formatted_location="{'/': ' .', 'Location': False, '3': True}",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_4 = bytes
    var_5 = -3773
    assert var_5 == -3773
    var_6 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_4,
        persisted_count=var_5,
        target_csv_path=var_4,
        updated_records=var_4,
    )
    assert isinstance(var_6, location_extractor_.LocationExtractionResult)
    assert var_6.total_records is True
    assert var_6.extracted_count == ()
    assert var_6.missing_count == 2
    assert (
        var_6.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_6.area_count == "MOCK_COLLECT_"
    assert var_6.persisted_count == -3773
    assert var_6.issues == []
    var_7 = 10000
    assert var_7 == 10000
    var_8 = 90
    assert var_8 == 90
    var_9 = -839
    assert var_9 == -839
    var_10 = "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    assert var_10 == "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at"
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=var_7,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=var_7,
        city_count=var_7,
        area_count=var_8,
        postcode_count=var_9,
        persisted_count=var_8,
        target_csv_path=var_10,
    )
    assert var_11 == LocationExtractionResult(
        total_records=10000,
        extracted_count=["RealEstateDataCollector/1.0"],
        missing_count=10000,
        city_count=10000,
        area_count=90,
        postcode_count=-839,
        persisted_count=90,
        target_csv_path="\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b,created_at",
        updated_records=[],
        issues=[],
    )
    var_12 = 1
    assert var_12 == 1
    var_13 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_13
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_14 = location_extractor_.load_properties_csv()
    var_15 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_12,
        missing_count=var_12,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_12,
        postcode_count=var_12,
        persisted_count=[True, -657.18],
        target_csv_path=var_13,
        updated_records=var_14,
    )
    assert var_15 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_16 = 130
    assert var_16 == 130
    var_17 = 193
    assert var_17 == 193
    var_18 = -1877
    assert var_18 == -1877
    var_19 = 1793
    assert var_19 == 1793
    var_20 = location_extractor_.LocationExtractionResult(
        total_records=var_15,
        extracted_count=var_16,
        missing_count={},
        city_count=var_17,
        area_count=var_18,
        postcode_count=var_17,
        persisted_count=var_19,
        target_csv_path=var_14,
    )
    assert var_20 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )
    location_extractor_.extract_and_store_locations(target_csv_path=var_4)


@pytest.mark.xfail(strict=True)
def test_111():
    var_0 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_0 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = -2581
    assert var_1 == -2581
    var_2 = 676
    assert var_2 == 676
    var_3 = location_extractor_.load_properties_csv()
    var_4 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_0,
        missing_count=var_1,
        city_count=var_1,
        area_count=None,
        postcode_count=var_2,
        persisted_count=var_1,
        target_csv_path=b"\x8ez=",
        updated_records=var_3,
    )
    assert var_4 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_5 = -3603
    assert var_5 == -3603
    var_6 = lambda *args, **kwargs: "HaP7"
    var_7 = "9"
    assert var_7 == "9"
    var_8 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_5,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_6,
        target_csv_path=var_7,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_8, location_extractor_.LocationExtractionResult)
    assert var_8.total_records is False
    assert var_8.extracted_count == (-69.462 + 2325j)
    assert var_8.missing_count == -3603
    assert var_8.city_count == ()
    assert var_8.area_count == [-125]
    assert var_8.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_8.target_csv_path == "9"
    assert var_8.updated_records == []
    assert var_8.issues == b"\xeaU\x06I"
    var_9 = bytes
    var_10 = -3773
    assert var_10 == -3773
    var_11 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_9,
        persisted_count=var_10,
        target_csv_path=var_9,
        updated_records=var_9,
    )
    assert isinstance(var_11, location_extractor_.LocationExtractionResult)
    assert var_11.total_records is True
    assert var_11.extracted_count == ()
    assert var_11.missing_count == 2
    assert (
        var_11.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_11.area_count == "MOCK_COLLECT_"
    assert var_11.persisted_count == -3773
    assert var_11.issues == []
    var_12 = repr
    location_extractor_.extract_location_details(raw_location=var_12)
    var_14 = location_extractor_.ExtractedLocation(raw_location=var_12, postcode=var_12)
    assert isinstance(var_14, location_extractor_.ExtractedLocation)
    assert var_14.city == ""
    assert var_14.area == ""
    assert var_14.formatted_location == ""
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_15 = 5
    assert var_15 == 5
    var_16 = "sI"
    assert var_16 == "sI"
    var_17 = location_extractor_.LocationIssue(
        index=var_15,
        property_id=2039,
        issue_type=var_16,
        raw_location={},
        reason=var_16,
    )
    assert var_17 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    var_18 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_18 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    location_extractor_.extract_location_details(raw_location=var_17)
    var_20 = location_extractor_.extract_location_details(
        raw_location={"/": ").", "Location": False, "3": True}
    )
    assert var_20 == ExtractedLocation(
        raw_location="{'/': ').', 'Location': False, '3': True}",
        city="'3': True}",
        area="{'/': ' .', 'Location': False",
        postcode="",
        formatted_location="{'/': ' .', 'Location': False, '3': True}",
    )
    var_21 = 5
    assert var_21 == 5
    var_22 = "sI"
    assert var_22 == "sI"
    var_23 = location_extractor_.LocationIssue(
        index=var_21,
        property_id=2039,
        issue_type=var_22,
        raw_location={},
        reason=var_22,
    )
    assert var_23 == LocationIssue(
        index=5, property_id=2039, issue_type="sI", raw_location={}, reason="sI"
    )
    location_extractor_.format_location_extraction_report(result="d*1F\x0c")


def test_112():
    var_0 = "w[MISSING"
    assert var_0 == "w[MISSING"
    assert location_extractor_.MISSING_LOCATION_TOKENS == frozenset(
        {
            "",
            "none",
            "???",
            "--",
            "-",
            "tbd",
            "null",
            "n/a",
            "nan",
            "unknown",
            "na",
            "?",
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
    var_1 = location_extractor_.ExtractedLocation(
        raw_location=True, city=None, area=False, postcode=var_0
    )
    assert var_1 == ExtractedLocation(
        raw_location=True,
        city=None,
        area=False,
        postcode="w[MISSING",
        formatted_location="",
    )
    assert location_extractor_.ExtractedLocation.city == ""
    assert location_extractor_.ExtractedLocation.area == ""
    assert location_extractor_.ExtractedLocation.postcode == ""
    assert location_extractor_.ExtractedLocation.formatted_location == ""
    var_2 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_2 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_3 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_3 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_4 = 'zh";uL9\x0b-ACLB'
    assert var_4 == 'zh";uL9\x0b-ACLB'
    var_5 = "Manchester8apartment"
    assert var_5 == "Manchester8apartment"
    var_6 = location_extractor_.ExtractedLocation(raw_location=var_4, city=var_5)
    assert var_6 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_7 = location_extractor_.ExtractedLocation(raw_location=var_4)
    assert var_7 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="",
        area="",
        postcode="",
        formatted_location="",
    )
    var_8 = bytes
    var_9 = -3773
    assert var_9 == -3773
    var_10 = location_extractor_.LocationExtractionResult(
        total_records=True,
        extracted_count=(),
        missing_count=2,
        city_count=b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02",
        area_count="MOCK_COLLECT_",
        postcode_count=var_8,
        persisted_count=var_9,
        target_csv_path=var_8,
        updated_records=var_8,
    )
    assert isinstance(var_10, location_extractor_.LocationExtractionResult)
    assert var_10.total_records is True
    assert var_10.extracted_count == ()
    assert var_10.missing_count == 2
    assert (
        var_10.city_count
        == b"\xa1\xd8\x84\xd4\xe4\xbck\x9a\xe8s+\xdb\x01\xa5\xc7\x19An\x02"
    )
    assert var_10.area_count == "MOCK_COLLECT_"
    assert var_10.persisted_count == -3773
    assert var_10.issues == []
    var_11 = 1
    assert var_11 == 1
    var_12 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_12
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_13 = location_extractor_.load_properties_csv()
    var_14 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_11,
        missing_count=var_11,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_11,
        postcode_count=var_11,
        persisted_count=[True, -657.18],
        target_csv_path=var_12,
        updated_records=var_13,
    )
    assert var_14 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_15 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_15 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_16 = -2581
    assert var_16 == -2581
    var_17 = 676
    assert var_17 == 676
    var_18 = location_extractor_.load_properties_csv()
    var_19 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_15,
        missing_count=var_16,
        city_count=var_16,
        area_count=None,
        postcode_count=var_17,
        persisted_count=var_16,
        target_csv_path=b"\x8ez=",
        updated_records=var_18,
    )
    assert var_19 == LocationExtractionResult(
        total_records=set(),
        extracted_count=LocationIssue(
            index=b"+7\xfe",
            property_id=b"\x92\xec\x1b",
            issue_type=".2\nUpdated source '",
            raw_location=6140.26,
            reason=0.0,
        ),
        missing_count=-2581,
        city_count=-2581,
        area_count=None,
        postcode_count=676,
        persisted_count=-2581,
        target_csv_path=b"\x8ez=",
        updated_records=[],
        issues=[],
    )
    var_20 = -3603
    assert var_20 == -3603
    var_21 = lambda *args, **kwargs: "HaP7"
    var_22 = "9"
    assert var_22 == "9"
    var_23 = location_extractor_.LocationExtractionResult(
        total_records=False,
        extracted_count=complex(-69.462, 2325.0),
        missing_count=var_20,
        city_count=(),
        area_count=[-125],
        postcode_count=b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6",
        persisted_count=var_21,
        target_csv_path=var_22,
        issues=b"\xeaU\x06I",
    )
    assert isinstance(var_23, location_extractor_.LocationExtractionResult)
    assert var_23.total_records is False
    assert var_23.extracted_count == (-69.462 + 2325j)
    assert var_23.missing_count == -3603
    assert var_23.city_count == ()
    assert var_23.area_count == [-125]
    assert var_23.postcode_count == b"O\xb6R\xd5\r\xd8\xb7\xf4!&\xcd>\x18g\xf6"
    assert var_23.target_csv_path == "9"
    assert var_23.updated_records == []
    assert var_23.issues == b"\xeaU\x06I"
    var_24 = 1
    assert var_24 == 1
    var_25 = "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    assert (
        var_25
        == "apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper"
    )
    var_26 = location_extractor_.load_properties_csv()
    var_27 = location_extractor_.LocationExtractionResult(
        total_records=set(),
        extracted_count=var_24,
        missing_count=var_24,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=var_24,
        postcode_count=var_24,
        persisted_count=[True, -657.18],
        target_csv_path=var_25,
        updated_records=var_26,
    )
    assert var_27 == LocationExtractionResult(
        total_records=set(),
        extracted_count=1,
        missing_count=1,
        city_count=[
            False,
            " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
        ],
        area_count=1,
        postcode_count=1,
        persisted_count=[True, -657.18],
        target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
        updated_records=[],
        issues=[],
    )
    var_28 = 130
    assert var_28 == 130
    var_29 = 193
    assert var_29 == 193
    var_30 = -1877
    assert var_30 == -1877
    var_31 = 1793
    assert var_31 == 1793
    var_32 = location_extractor_.LocationExtractionResult(
        total_records=var_27,
        extracted_count=var_28,
        missing_count={},
        city_count=var_29,
        area_count=var_30,
        postcode_count=var_29,
        persisted_count=var_31,
        target_csv_path=var_26,
    )
    assert var_32 == LocationExtractionResult(
        total_records=LocationExtractionResult(
            total_records=set(),
            extracted_count=1,
            missing_count=1,
            city_count=[
                False,
                " 4\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ",
            ],
            area_count=1,
            postcode_count=1,
            persisted_count=[True, -657.18],
            target_csv_path="apiM\n    Automatically extract and normalize property records from raw source output\n    (list/dict JSON payloads, CSV text, or HTML containing JSON-LD / data-* tags).\n    Mweb_scraper",
            updated_records=[],
            issues=[],
        ),
        extracted_count=130,
        missing_count={},
        city_count=193,
        area_count=-1877,
        postcode_count=193,
        persisted_count=1793,
        target_csv_path=[],
        updated_records=[],
        issues=[],
    )
    var_33 = 1890
    assert var_33 == 1890
    var_34 = '|,SN["='
    assert var_34 == '|,SN["='
    var_35 = location_extractor_.LocationExtractionResult(
        total_records=(),
        extracted_count={True, False, 5370.14},
        missing_count=var_33,
        city_count=False,
        area_count=var_33,
        postcode_count=var_33,
        persisted_count=var_33,
        target_csv_path=var_34,
        issues=-1,
    )
    assert var_35 == LocationExtractionResult(
        total_records=(),
        extracted_count={False, True, 5370.14},
        missing_count=1890,
        city_count=False,
        area_count=1890,
        postcode_count=1890,
        persisted_count=1890,
        target_csv_path='|,SN["=',
        updated_records=[],
        issues=-1,
    )
    var_36 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_36 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    var_37 = 'zh";uL9\x0b-ACLB'
    assert var_37 == 'zh";uL9\x0b-ACLB'
    var_38 = "Manchester8apartment"
    assert var_38 == "Manchester8apartment"
    var_39 = location_extractor_.ExtractedLocation(raw_location=var_37, city=var_38)
    assert var_39 == ExtractedLocation(
        raw_location='zh";uL9\x0b-ACLB',
        city="Manchester8apartment",
        area="",
        postcode="",
        formatted_location="",
    )
    var_40 = location_extractor_.load_properties_csv()
    var_41 = False
    assert var_41 is False
    var_42 = location_extractor_.extract_locations_from_records(
        records=var_40, include_component_columns=var_41
    )
    assert var_42 == LocationExtractionResult(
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
    var_43 = location_extractor_.LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    assert var_43 == LocationIssue(
        index=b"+7\xfe",
        property_id=b"\x92\xec\x1b",
        issue_type=".2\nUpdated source '",
        raw_location=6140.26,
        reason=0.0,
    )
    with pytest.raises(LocationExtractionError):
        location_extractor_.extract_locations_from_records(records=var_31)
