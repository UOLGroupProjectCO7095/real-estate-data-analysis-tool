# ==============================================================================
# File: test/white_box/test_specification_extractor.py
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
        x = 1797614985557123300
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import SpecificationExtractionError
import sys
import src.specification_extractor

specification_extractor_ = sys.modules["src.specification_extractor"]
from src.specification_extractor import (
    ExtractedSpecifications,
    SpecificationExtractionResult,
    SpecificationIssue,
)


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1797614985557123300)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797614985557123300)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    specification_extractor_.extract_bathrooms(
        raw_value=specification_extractor_.ExtractedSpecifications
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_1():
    var_18 = specification_extractor_.extract_specification_details(record={})
    assert var_18 == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    assert specification_extractor_.ExtractedSpecifications.bedrooms is None
    assert specification_extractor_.ExtractedSpecifications.bathrooms is None
    assert specification_extractor_.ExtractedSpecifications.property_type == ""


def test_2():
    var_18 = specification_extractor_.extract_specification_details(
        record={
            "data-bathrooms": "\ufeffmls\ufeff\ufefffour",
            "birmingham": 573,
            "prop_id": 1076,
        }
    )
    assert var_18 == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    assert specification_extractor_.ExtractedSpecifications.bedrooms is None
    assert specification_extractor_.ExtractedSpecifications.bathrooms is None
    assert specification_extractor_.ExtractedSpecifications.property_type == ""


def test_3():
    specification_extractor_.identify_specification_info(record=None)
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_4():
    var_23 = specification_extractor_.extract_property_type(raw_value={True, "?"})
    assert var_23 == ""
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_5():
    var_23 = specification_extractor_.format_room_count(value=False)
    assert var_23 == "0"
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_6():
    var_0 = specification_extractor_.extract_specifications_from_records
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    specification_extractor_.identify_specification_info(
        record={
            "Enter path to CSV file to upload: ": "`j#(Va]K@\tplF.",
            "prop_id": 93,
            "Optional source notes.": True,
        }
    )
    specification_extractor_.identify_specification_info(record=None)
    with pytest.raises(SpecificationExtractionError):
        specification_extractor_.extract_specifications_from_records(records=var_0)


@pytest.mark.xfail(strict=True)
def test_7():
    var_23 = specification_extractor_.extract_property_type(
        raw_value=complex(1874.094155, -455.0)
    )
    assert var_23 == ""
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    specification_extractor_.extract_and_store_specifications(
        source_csv_path=var_23, target_csv_path=var_23
    )


def test_8():
    with pytest.raises(SpecificationExtractionError):
        specification_extractor_.extract_and_store_specifications()


def test_9():
    var_24 = specification_extractor_.extract_specification_details(
        record={
            "Only format the 'location' field without adding 'city', 'area', and 'postcode' columns.": -1040,
            "bedrooms": 4021,
            "nine": False,
        }
    )
    assert var_24 == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    assert specification_extractor_.ExtractedSpecifications.bedrooms is None
    assert specification_extractor_.ExtractedSpecifications.bathrooms is None
    assert specification_extractor_.ExtractedSpecifications.property_type == ""


def test_10():
    var_24 = specification_extractor_.extract_specification_details(
        record={
            "': file is empty.": 2457.89,
            "bathroom_count": "Source URL or feed path: ",
        }
    )
    assert var_24 == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    assert specification_extractor_.ExtractedSpecifications.bedrooms is None
    assert specification_extractor_.ExtractedSpecifications.bathrooms is None
    assert specification_extractor_.ExtractedSpecifications.property_type == ""


def test_11():
    var_18 = specification_extractor_.identify_specification_info(record={})
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    var_24 = specification_extractor_.extract_specification_details(record=var_18)
    assert var_24 == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert specification_extractor_.ExtractedSpecifications.bedrooms is None
    assert specification_extractor_.ExtractedSpecifications.bathrooms is None
    assert specification_extractor_.ExtractedSpecifications.property_type == ""


def test_12():
    specification_extractor_.extract_bathrooms(raw_value=-894)
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_13():
    specification_extractor_.extract_bedrooms(raw_value=-199)
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_14():
    specification_extractor_.extract_bathrooms(raw_value="@ww")
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_15():
    specification_extractor_.extract_bathrooms(raw_value=983.01)
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_16():
    specification_extractor_.extract_bedrooms(raw_value=[])
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_17():
    var_24 = specification_extractor_.extract_specification_details(
        record={
            "num_bedrooms": True,
            "L": True,
            "\n    Identify available property specification sources (bedrooms, bathrooms, property_type)\n    from dedicated fields, nested specification dictionaries, or descriptive text fields.\n    ": False,
        }
    )
    assert var_24 == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    assert specification_extractor_.ExtractedSpecifications.bedrooms is None
    assert specification_extractor_.ExtractedSpecifications.bathrooms is None
    assert specification_extractor_.ExtractedSpecifications.property_type == ""


def test_18():
    var_25 = specification_extractor_.extract_specifications_from_records(
        records=["Z^3`'\x0cP)*LHh#h", -2946.81, -3014.32]
    )
    assert var_25 == SpecificationExtractionResult(
        total_records=3,
        complete_count=0,
        partial_count=0,
        missing_count=3,
        bedrooms_extracted=0,
        bathrooms_extracted=0,
        property_type_extracted=0,
        persisted_count=0,
        target_csv_path="",
        updated_records=[],
        issues=[
            SpecificationIssue(
                index=0,
                property_id="UNKNOWN",
                missing_fields=["bedrooms", "bathrooms", "property_type"],
                raw_values={"record": "Z^3`'\x0cP)*LHh#h"},
                reason="Property record is not a dictionary.",
            ),
            SpecificationIssue(
                index=1,
                property_id="UNKNOWN",
                missing_fields=["bedrooms", "bathrooms", "property_type"],
                raw_values={"record": -2946.81},
                reason="Property record is not a dictionary.",
            ),
            SpecificationIssue(
                index=2,
                property_id="UNKNOWN",
                missing_fields=["bedrooms", "bathrooms", "property_type"],
                raw_values={"record": -3014.32},
                reason="Property record is not a dictionary.",
            ),
        ],
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


@pytest.mark.xfail(strict=True)
def test_19():
    var_23 = specification_extractor_.extract_bedrooms(raw_value=0)
    assert var_23 == 0
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    specification_extractor_.extract_and_store_specifications(target_csv_path=var_23)


def test_20():
    with pytest.raises(SpecificationExtractionError):
        specification_extractor_.extract_and_store_specifications(
            records=b'\x81{\xeat\r\x95\xd9v\x1b\xe9\xc9"\xe9\xb5!|\xff'
        )


def test_21():
    var_21 = specification_extractor_.load_properties_csv()
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    var_22 = specification_extractor_.extract_specifications_from_records(
        records=var_21
    )
    assert var_22 == SpecificationExtractionResult(
        total_records=0,
        complete_count=0,
        partial_count=0,
        missing_count=0,
        bedrooms_extracted=0,
        bathrooms_extracted=0,
        property_type_extracted=0,
        persisted_count=0,
        target_csv_path="",
        updated_records=[],
        issues=[],
    )
    var_23 = specification_extractor_.format_specification_extraction_report(
        result=var_22
    )
    assert (
        var_23
        == "======================================================================\n              PROPERTY SPECIFICATION EXTRACTION REPORT                \n======================================================================\nTotal Records        : 0\nComplete Specs       : 0\nPartial Specs        : 0\nAll Missing Specs    : 0\n  - Bedrooms Found   : 0\n  - Bathrooms Found  : 0\n  - Types Found      : 0\nRecords Stored       : 0\nNo missing property specification details detected.\n======================================================================"
    )


def test_22():
    var_24 = specification_extractor_.extract_specification_details(record={})
    assert var_24 == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    assert specification_extractor_.ExtractedSpecifications.bedrooms is None
    assert specification_extractor_.ExtractedSpecifications.bathrooms is None
    assert specification_extractor_.ExtractedSpecifications.property_type == ""
    var_29 = 3059
    assert var_29 == 3059
    var_30 = specification_extractor_.ExtractedSpecifications
    var_31 = 1042
    assert var_31 == 1042
    var_32 = 1
    assert var_32 == 1
    var_33 = specification_extractor_.SpecificationExtractionResult(
        total_records=var_29,
        complete_count=var_24,
        partial_count=var_30,
        missing_count=b"\x84\xa7\xcb\x11\xaeh+$#\xaf\x9a\x0fOv\x0e\x12",
        bedrooms_extracted=var_31,
        bathrooms_extracted=var_32,
        property_type_extracted=var_30,
        persisted_count=var_24,
        target_csv_path=var_29,
    )
    assert isinstance(var_33, specification_extractor_.SpecificationExtractionResult)
    assert var_33.total_records == 3059
    assert var_33.complete_count == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert var_33.missing_count == b"\x84\xa7\xcb\x11\xaeh+$#\xaf\x9a\x0fOv\x0e\x12"
    assert var_33.bedrooms_extracted == 1042
    assert var_33.bathrooms_extracted == 1
    assert var_33.persisted_count == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert var_33.target_csv_path == 3059
    assert var_33.updated_records == []
    assert var_33.issues == []
    var_34 = specification_extractor_.format_specification_extraction_report(
        result=var_33
    )
    assert (
        var_34
        == "======================================================================\n              PROPERTY SPECIFICATION EXTRACTION REPORT                \n======================================================================\nTotal Records        : 3059\nComplete Specs       : ExtractedSpecifications(bedrooms=None, bathrooms=None, property_type='', sources_used={})\nPartial Specs        : <class 'src.specification_extractor.ExtractedSpecifications'>\nAll Missing Specs    : b'\\x84\\xa7\\xcb\\x11\\xaeh+$#\\xaf\\x9a\\x0fOv\\x0e\\x12'\n  - Bedrooms Found   : 1042\n  - Bathrooms Found  : 1\n  - Types Found      : <class 'src.specification_extractor.ExtractedSpecifications'>\nRecords Stored       : ExtractedSpecifications(bedrooms=None, bathrooms=None, property_type='', sources_used={}) -> 3059\nNo missing property specification details detected.\n======================================================================"
    )


def test_23():
    var_0 = specification_extractor_.extract_bathrooms(raw_value=-894)
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    specification_extractor_.extract_bedrooms(raw_value=".2fGrecordG7GPrice")
    var_17 = specification_extractor_.format_room_count(value=var_0)
    assert var_17 == ""


def test_24():
    var_23 = specification_extractor_.extract_bedrooms(raw_value=".studio.list.):")
    assert var_23 == 0
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_25():
    var_0 = specification_extractor_.extract_bathrooms(raw_value=0.0)
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    var_17 = -1118
    assert var_17 == -1118
    var_24 = -2660
    assert var_24 == -2660
    var_25 = "ykPYXOloyYD('}wg%x"
    assert var_25 == "ykPYXOloyYD('}wg%x"
    specification_extractor_.Path()


def test_26():
    var_23 = specification_extractor_.extract_property_type(raw_value=1)
    assert var_23 == ""
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    specification_extractor_.extract_bedrooms(raw_value=var_23)


def test_27():
    var_23 = specification_extractor_.extract_property_type(
        raw_value="studio88  - With Postcode  : 8num_bathrooms"
    )
    assert var_23 == "studio"
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    var_25 = 1
    assert var_25 == 1
    var_26 = tuple
    var_27 = specification_extractor_.SpecificationIssue(
        index=var_25,
        property_id=var_25,
        missing_fields=[True, 0.0, -3445],
        raw_values=2520,
        reason=var_26,
    )
    assert isinstance(var_27, specification_extractor_.SpecificationIssue)
    assert var_27.index == 1
    assert var_27.property_id == 1
    assert var_27.missing_fields == [True, 0.0, -3445]
    assert var_27.raw_values == 2520


def test_28():
    var_24 = specification_extractor_.extract_specification_details(
        record={"attributes": 426}
    )
    assert var_24 == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    assert specification_extractor_.ExtractedSpecifications.bedrooms is None
    assert specification_extractor_.ExtractedSpecifications.bathrooms is None
    assert specification_extractor_.ExtractedSpecifications.property_type == ""


def test_29():
    var_24 = specification_extractor_.extract_specification_details(
        record={"file_path": "UQSmdIe\\k4c T'oR{ 5", "price": 10.0, "raw_text": False}
    )
    assert var_24 == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    assert specification_extractor_.ExtractedSpecifications.bedrooms is None
    assert specification_extractor_.ExtractedSpecifications.bathrooms is None
    assert specification_extractor_.ExtractedSpecifications.property_type == ""


def test_30():
    var_23 = specification_extractor_.format_room_count(value=732.3)
    assert var_23 == "732.3"
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )


def test_31():
    var_24 = specification_extractor_.extract_specification_details(record={})
    assert var_24 == ExtractedSpecifications(
        bedrooms=None, bathrooms=None, property_type="", sources_used={}
    )
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    assert specification_extractor_.ExtractedSpecifications.bedrooms is None
    assert specification_extractor_.ExtractedSpecifications.bathrooms is None
    assert specification_extractor_.ExtractedSpecifications.property_type == ""
    var_33 = specification_extractor_.extract_specifications_from_records(
        records=[-207]
    )
    assert var_33 == SpecificationExtractionResult(
        total_records=1,
        complete_count=0,
        partial_count=0,
        missing_count=1,
        bedrooms_extracted=0,
        bathrooms_extracted=0,
        property_type_extracted=0,
        persisted_count=0,
        target_csv_path="",
        updated_records=[],
        issues=[
            SpecificationIssue(
                index=0,
                property_id="UNKNOWN",
                missing_fields=["bedrooms", "bathrooms", "property_type"],
                raw_values={"record": -207},
                reason="Property record is not a dictionary.",
            )
        ],
    )
    var_34 = specification_extractor_.format_specification_extraction_report(
        result=var_33
    )
    assert (
        var_34
        == "======================================================================\n              PROPERTY SPECIFICATION EXTRACTION REPORT                \n======================================================================\nTotal Records        : 1\nComplete Specs       : 0\nPartial Specs        : 0\nAll Missing Specs    : 1\n  - Bedrooms Found   : 0\n  - Bathrooms Found  : 0\n  - Types Found      : 0\nRecords Stored       : 0\n----------------------------------------------------------------------\nMissing / Incomplete Specification Issues (1):\n  - Row 1 (UNKNOWN): missing=bedrooms,bathrooms,property_type -> Property record is not a dictionary.\n======================================================================"
    )


def test_32():
    var_23 = specification_extractor_.extract_bedrooms(raw_value="studio")
    assert var_23 == 0
    assert specification_extractor_.MISSING_SPEC_TOKENS == frozenset(
        {
            "",
            "none",
            "null",
            "unknown",
            "n/a",
            "-",
            "--",
            "nan",
            "???",
            "?",
            "tbd",
            "na",
        }
    )
    assert specification_extractor_.BEDROOM_FIELD_ALIASES == (
        "bedrooms",
        "beds",
        "bedroom_count",
        "num_bedrooms",
        "numberofbedrooms",
        "rooms",
    )
    assert specification_extractor_.BATHROOM_FIELD_ALIASES == (
        "bathrooms",
        "baths",
        "bathroom_count",
        "num_bathrooms",
        "numberofbathroomstotal",
    )
    assert specification_extractor_.PROPERTY_TYPE_FIELD_ALIASES == (
        "property_type",
        "type",
        "category",
        "propertytype",
        "home_type",
    )
    assert specification_extractor_.TEXT_SPEC_FIELDS == (
        "specifications",
        "specs",
        "details",
        "features",
        "title",
        "summary",
        "description",
        "raw_text",
    )
    assert specification_extractor_.ALLOWED_PROPERTY_TYPES == frozenset(
        {
            "non-ensuite",
            "penthouse",
            "condo",
            "land",
            "house",
            "ensuite",
            "warehouse",
            "studio",
            "shop",
            "plot",
            "apartment",
            "villa",
            "bungalow",
            "flat",
            "semi-detached",
            "detached",
            "terraced",
            "industrial",
            "retail",
            "cottage",
            "shared-room",
            "office",
            "townhouse",
            "duplex",
        }
    )
    assert specification_extractor_.PROPERTY_TYPE_SYNONYMS == {
        "flat": "apartment",
        "apt": "apartment",
        "apartments": "apartment",
        "en-suite": "ensuite",
        "en suite": "ensuite",
        "en_suite": "ensuite",
        "non ensuite": "non-ensuite",
        "non-en-suite": "non-ensuite",
        "non_ensuite": "non-ensuite",
        "semi detached": "semi-detached",
        "semi_detached": "semi-detached",
        "semidetached": "semi-detached",
        "town house": "townhouse",
        "town-house": "townhouse",
        "terrace": "terraced",
        "terraced house": "terraced",
        "condominium": "condo",
        "studio flat": "studio",
        "studio apartment": "studio",
        "shared room": "shared-room",
        "shared_room": "shared-room",
        "plot": "land",
    }
    assert specification_extractor_.NUMBER_WORDS == {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }
    assert specification_extractor_.MAX_BEDROOMS == 50
    assert specification_extractor_.MAX_BATHROOMS == pytest.approx(
        50.0, abs=0.01, rel=0.01
    )
    specification_extractor_.extract_bathrooms(raw_value=())
    specification_extractor_.identify_specification_info(record=var_23)
