# ==============================================================================
# File: test/black_box/test_data_collection.py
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
        x = 1798235047838836700
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import InvalidCsvFileError, InvalidSourceDataError
import sys
import src.data_collection

data_collection_ = sys.modules["src.data_collection"]
import re
from src.data_collection import LocationExtractionResult, SourceCollectionStatus


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1798235047838836700)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1798235047838836700)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0


def test_1():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)


def test_2():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()


def test_3():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_4():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_5 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_6 = data_collection_.deduplicate_property_records(new_records=var_5)
    var_8 = var_6[1]
    assert var_8 == 0
    data_collection_.seed_default_sources()
    var_10 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_10, data_collection_._PropertyHtmlParser)
    assert var_10.convert_charrefs is True
    assert var_10.scripting is False
    assert var_10.rawdata == ""
    assert var_10.lasttag == "???"
    assert var_10.interesting == re.compile("[&<]")
    assert var_10.cdata_elem is None
    assert var_10.lineno == 1
    assert var_10.offset == 0
    assert var_10.json_ld_blocks == []
    assert var_10.next_data_blocks == []
    assert var_10.html_records == []


def test_5():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


def test_6():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)


def test_7():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_4 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_5 = data_collection_.deduplicate_property_records(new_records=var_4)
    var_7 = var_5[1]
    assert var_7 == 0
    data_collection_.seed_default_sources()
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    var_13 = "&%ha`m,Name [,&%ha`m"
    assert var_13 == "&%ha`m,Name [,&%ha`m"
    var_14 = lambda *args, **kwargs: False
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_13, source_name=[], source_type=var_4, status=var_14
    )
    assert isinstance(var_15, data_collection_.SourceCollectionStatus)
    assert var_15.source_id == "&%ha`m,Name [,&%ha`m"
    assert var_15.source_name == []
    assert var_15.source_type == []
    assert var_15.extracted_count == 0
    assert var_15.new_count == 0
    assert var_15.duplicates_skipped == 0
    assert var_15.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


def test_8():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    data_collection_.seed_default_sources()
    var_8 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    var_13 = "(QVr"
    assert var_13 == "(QVr"
    var_0.handle_starttag(tag=var_13, attrs=var_8)


def test_9():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = "&%HA`M"
    assert var_6 == "&%HA`M"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_5,
        source_type=var_6,
        status=(),
        error_message=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_8, data_collection_._PropertyHtmlParser)
    assert var_8.convert_charrefs is True
    assert var_8.scripting is False
    assert var_8.rawdata == ""
    assert var_8.lasttag == "???"
    assert var_8.interesting == re.compile("[&<]")
    assert var_8.cdata_elem is None
    assert var_8.lineno == 1
    assert var_8.offset == 0
    assert var_8.json_ld_blocks == []
    assert var_8.next_data_blocks == []
    assert var_8.html_records == []
    var_9 = "duplex"
    assert var_9 == "duplex"
    var_8.handle_data(data=var_9)
    var_11 = data_collection_.deduplicate_property_records(
        new_records=var_0,
        existing_records=var_5,
        ignored_urls=b"\x8b\xd2k\xbd\xd0\x9c$\xdf,\x03j\x1a\x1f\xc9\xb5O/\x0b",
    )
    var_13 = var_11[1]
    assert var_13 == 0


def test_10():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_7 = "&%HA`M"
    assert var_7 == "&%HA`M"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=var_6,
        source_type=var_7,
        status=(),
        error_message=var_7,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_9 = True
    assert var_9 is True
    var_10 = data_collection_.run_automated_collection(persist_to_properties_csv=var_9)
    var_11 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_11, data_collection_._PropertyHtmlParser)
    assert var_11.convert_charrefs is True
    assert var_11.scripting is False
    assert var_11.rawdata == ""
    assert var_11.lasttag == "???"
    assert var_11.interesting == re.compile("[&<]")
    assert var_11.cdata_elem is None
    assert var_11.lineno == 1
    assert var_11.offset == 0
    assert var_11.json_ld_blocks == []
    assert var_11.next_data_blocks == []
    assert var_11.html_records == []
    var_12 = "duplex"
    assert var_12 == "duplex"
    var_11.handle_data(data=var_12)
    data_collection_.format_collection_report(result=var_10)


def test_11():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)


def test_12():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_5, data_collection_._PropertyHtmlParser)
    assert var_5.convert_charrefs is True
    assert var_5.scripting is False
    assert var_5.rawdata == ""
    assert var_5.lasttag == "???"
    assert var_5.interesting == re.compile("[&<]")
    assert var_5.cdata_elem is None
    assert var_5.lineno == 1
    assert var_5.offset == 0
    assert var_5.json_ld_blocks == []
    assert var_5.next_data_blocks == []
    assert var_5.html_records == []
    var_6 = "duplex"
    assert var_6 == "duplex"
    var_5.handle_data(data=var_6)
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    var_12 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    var_16 = data_collection_.seed_default_sources()
    var_17 = "cX[tA\n"
    assert var_17 == "cX[tA\n"
    var_18 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_18
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name={"organization": "script", "status": 4279},
        source_type=var_18,
        status=False,
    )
    assert var_19 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_19.__eq__(other=var_16)
    data_collection_.get_reliable_sources()


def test_13():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    var_7 = data_collection_.seed_default_sources()
    var_8 = "cX[tA\n"
    assert var_8 == "cX[tA\n"
    var_9 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_9
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name={"organization": "script", "status": 4279},
        source_type=var_9,
        status=False,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_10.__eq__(other=var_7)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_13 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_14 = data_collection_.deduplicate_property_records(new_records=var_13)
    var_16 = var_14[1]
    assert var_16 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_18 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_19 = "&%HA`M"
    assert var_19 == "&%HA`M"
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=var_18,
        source_type=var_19,
        status=(),
        error_message=var_19,
    )
    assert var_20 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_21 = True
    assert var_21 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_21)
    var_23 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_23, data_collection_._PropertyHtmlParser)
    assert var_23.convert_charrefs is True
    assert var_23.scripting is False
    assert var_23.rawdata == ""
    assert var_23.lasttag == "???"
    assert var_23.interesting == re.compile("[&<]")
    assert var_23.cdata_elem is None
    assert var_23.lineno == 1
    assert var_23.offset == 0
    assert var_23.json_ld_blocks == []
    assert var_23.next_data_blocks == []
    assert var_23.html_records == []
    var_24 = "duplex"
    assert var_24 == "duplex"
    var_23.handle_data(data=var_24)
    data_collection_.seed_default_sources()


def test_14():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)


def test_15():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = "&%HA`M"
    assert var_6 == "&%HA`M"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_5,
        source_type=var_6,
        status=(),
        error_message=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_8, data_collection_._PropertyHtmlParser)
    assert var_8.convert_charrefs is True
    assert var_8.scripting is False
    assert var_8.rawdata == ""
    assert var_8.lasttag == "???"
    assert var_8.interesting == re.compile("[&<]")
    assert var_8.cdata_elem is None
    assert var_8.lineno == 1
    assert var_8.offset == 0
    assert var_8.json_ld_blocks == []
    assert var_8.next_data_blocks == []
    assert var_8.html_records == []
    var_9 = "duplex"
    assert var_9 == "duplex"
    var_8.handle_data(data=var_9)
    data_collection_.get_reliable_sources()


def test_16():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_12 = data_collection_.extract_collected_property_prices
    var_13 = -1
    assert var_13 == -1
    var_14 = "6-;`M\nl+:hCpiv-5g6"
    assert var_14 == "6-;`M\nl+:hCpiv-5g6"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_12,
        sources_succeeded=var_11,
        sources_failed=var_9,
        total_extracted=var_12,
        duplicates_skipped=var_12,
        new_records_collected=var_10,
        records_persisted=var_13,
        target_csv_path=None,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_15.sources_failed == []
    assert var_15.new_records_collected == "&%HA`M"
    assert var_15.records_persisted == -1
    assert var_15.target_csv_path is None
    assert var_15.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_15.__eq__(other=var_14)
    var_17 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_17, data_collection_._PropertyHtmlParser)
    assert var_17.convert_charrefs is True
    assert var_17.scripting is False
    assert var_17.rawdata == ""
    assert var_17.lasttag == "???"
    assert var_17.interesting == re.compile("[&<]")
    assert var_17.cdata_elem is None
    assert var_17.lineno == 1
    assert var_17.offset == 0
    assert var_17.json_ld_blocks == []
    assert var_17.next_data_blocks == []
    assert var_17.html_records == []
    var_18 = "duplex"
    assert var_18 == "duplex"
    var_17.handle_data(data=var_18)
    var_7.__eq__(other=var_12)


def test_17():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = "'. Valid options: "
    assert var_5 == "'. Valid options: "
    var_6 = "<V"
    assert var_6 == "<V"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=None,
        source_type="R",
        status=var_6,
        new_count=var_3,
        error_message=-2602,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


def test_18():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_3 = "&%HA`M"
    assert var_3 == "&%HA`M"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_2,
        source_type=var_3,
        status=(),
        error_message=var_3,
    )
    assert var_4 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = True
    assert var_5 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_5)
    var_7 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_8 = data_collection_.deduplicate_property_records(new_records=var_7)
    var_10 = var_8[1]
    assert var_10 == 0
    data_collection_.seed_default_sources()
    var_12 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    data_collection_.seed_default_sources()
    var_17 = "'. Valid options: "
    assert var_17 == "'. Valid options: "
    var_18 = "<V"
    assert var_18 == "<V"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=None,
        source_type="R",
        status=var_18,
        new_count=var_15,
        error_message=-2602,
    )
    assert var_19 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_20 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_21 = data_collection_.deduplicate_property_records(new_records=var_20)
    var_23 = var_21[1]
    assert var_23 == 0
    var_24 = data_collection_.seed_default_sources()
    var_25 = "cX[tA\n"
    assert var_25 == "cX[tA\n"
    var_26 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_26
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name={"organization": "script", "status": 4279},
        source_type=var_26,
        status=False,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_27.__eq__(other=var_24)
    var_29 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_30 = "&%HA`M"
    assert var_30 == "&%HA`M"
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_30,
        source_name=var_29,
        source_type=var_30,
        status=(),
        error_message=var_30,
    )
    assert var_31 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_32 = lambda *args, **kwargs: "(qvr9(qvr"
    var_31.__eq__(other=var_32)


def test_19():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    var_13 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_14 = "&%HA`M"
    assert var_14 == "&%HA`M"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_13,
        source_type=var_14,
        status=(),
        error_message=var_14,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_16 = data_collection_.extract_collected_property_prices
    var_17 = -1
    assert var_17 == -1
    var_18 = "6-;`M\nl+:hCpiv-5g6"
    assert var_18 == "6-;`M\nl+:hCpiv-5g6"
    var_19 = data_collection_.CollectionResult(
        sources_evaluated=var_16,
        sources_processed=var_16,
        sources_succeeded=var_15,
        sources_failed=var_13,
        total_extracted=var_16,
        duplicates_skipped=var_16,
        new_records_collected=var_14,
        records_persisted=var_17,
        target_csv_path=None,
        collected_at=var_18,
    )
    assert isinstance(var_19, data_collection_.CollectionResult)
    assert var_19.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_19.sources_failed == []
    assert var_19.new_records_collected == "&%HA`M"
    assert var_19.records_persisted == -1
    assert var_19.target_csv_path is None
    assert var_19.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_19.source_statuses == []
    assert var_19.collected_records == []
    var_19.__eq__(other=var_18)
    var_21 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    var_25 = data_collection_.seed_default_sources()
    var_26 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_27 = "&%HA`M"
    assert var_27 == "&%HA`M"
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_27,
        source_name=var_26,
        source_type=var_27,
        status=(),
        error_message=var_27,
    )
    assert var_28 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_30 = 783
    assert var_30 == 783
    var_31 = data_collection_.CollectionResult(
        sources_evaluated=var_25,
        sources_processed=var_16,
        sources_succeeded=5029.58,
        sources_failed=var_17,
        total_extracted=var_17,
        duplicates_skipped=var_30,
        new_records_collected=var_24,
        records_persisted=var_14,
        target_csv_path=[],
        collected_at=var_22,
    )
    assert isinstance(var_31, data_collection_.CollectionResult)
    assert var_31.sources_evaluated == []
    assert var_31.sources_succeeded == pytest.approx(5029.58, abs=0.01, rel=0.01)
    assert var_31.sources_failed == -1
    assert var_31.total_extracted == -1
    assert var_31.duplicates_skipped == 783
    assert var_31.new_records_collected == 0
    assert var_31.records_persisted == "&%HA`M"
    assert var_31.target_csv_path == []
    assert var_31.collected_at == ([], 0)
    assert var_31.source_statuses == []
    assert var_31.collected_records == []


def test_20():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    var_12 = data_collection_.seed_default_sources()
    var_13 = "cX[tA\n"
    assert var_13 == "cX[tA\n"
    var_14 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_14
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name={"organization": "script", "status": 4279},
        source_type=var_14,
        status=False,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_15.__eq__(other=var_12)
    var_17 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_17, data_collection_._PropertyHtmlParser)
    assert var_17.convert_charrefs is True
    assert var_17.scripting is False
    assert var_17.rawdata == ""
    assert var_17.lasttag == "???"
    assert var_17.interesting == re.compile("[&<]")
    assert var_17.cdata_elem is None
    assert var_17.lineno == 1
    assert var_17.offset == 0
    assert var_17.json_ld_blocks == []
    assert var_17.next_data_blocks == []
    assert var_17.html_records == []
    var_18 = "duplex"
    assert var_18 == "duplex"
    var_17.handle_data(data=var_18)
    var_20 = "n@\x0bIXTT/{V2aE/"
    assert var_20 == "n@\x0bIXTT/{V2aE/"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_13,
        source_type=var_3,
        status=var_20,
        duplicates_skipped=set(),
    )
    assert isinstance(var_21, data_collection_.SourceCollectionStatus)
    assert isinstance(var_21.source_id, data_collection_.CollectionResult)
    assert var_21.source_name == "cX[tA\n"
    assert var_21.status == "n@\x0bIXTT/{V2aE/"
    assert var_21.extracted_count == 0
    assert var_21.new_count == 0
    assert var_21.duplicates_skipped == set()
    assert var_21.error_message == ""


def test_21():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    var_7 = data_collection_.seed_default_sources()
    var_8 = "cX[tA\n"
    assert var_8 == "cX[tA\n"
    var_9 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_9
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name={"organization": "script", "status": 4279},
        source_type=var_9,
        status=False,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_11 = var_10.__eq__(other=var_7)
    var_10.__eq__(other=var_11)


def test_22():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_3, data_collection_._PropertyHtmlParser)
    assert var_3.convert_charrefs is True
    assert var_3.scripting is False
    assert var_3.rawdata == ""
    assert var_3.lasttag == "???"
    assert var_3.interesting == re.compile("[&<]")
    assert var_3.cdata_elem is None
    assert var_3.lineno == 1
    assert var_3.offset == 0
    assert var_3.json_ld_blocks == []
    assert var_3.next_data_blocks == []
    assert var_3.html_records == []
    var_4 = "duplex"
    assert var_4 == "duplex"
    var_5 = var_3.handle_data(data=var_4)
    data_collection_.get_reliable_sources(manager=[], source_type=var_5)


def test_23():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = "&%HA`M"
    assert var_6 == "&%HA`M"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_5,
        source_type=var_6,
        status=(),
        error_message=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = data_collection_.extract_collected_property_prices
    var_9 = -1
    assert var_9 == -1
    var_10 = "6-;`M\nl+:hCpiv-5g6"
    assert var_10 == "6-;`M\nl+:hCpiv-5g6"
    var_11 = data_collection_.CollectionResult(
        sources_evaluated=var_8,
        sources_processed=var_8,
        sources_succeeded=var_7,
        sources_failed=var_5,
        total_extracted=var_8,
        duplicates_skipped=var_8,
        new_records_collected=var_6,
        records_persisted=var_9,
        target_csv_path=None,
        collected_at=var_10,
    )
    assert isinstance(var_11, data_collection_.CollectionResult)
    assert var_11.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_11.sources_failed == []
    assert var_11.new_records_collected == "&%HA`M"
    assert var_11.records_persisted == -1
    assert var_11.target_csv_path is None
    assert var_11.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_11.source_statuses == []
    assert var_11.collected_records == []
    var_11.__eq__(other=var_10)
    var_13 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_13, data_collection_._PropertyHtmlParser)
    assert var_13.convert_charrefs is True
    assert var_13.scripting is False
    assert var_13.rawdata == ""
    assert var_13.lasttag == "???"
    assert var_13.interesting == re.compile("[&<]")
    assert var_13.cdata_elem is None
    assert var_13.lineno == 1
    assert var_13.offset == 0
    assert var_13.json_ld_blocks == []
    assert var_13.next_data_blocks == []
    assert var_13.html_records == []
    var_14 = "duplex"
    assert var_14 == "duplex"
    var_13.handle_data(data=var_14)
    var_16 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_17 = "&%HA`M"
    assert var_17 == "&%HA`M"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_16,
        source_type=var_17,
        status=(),
        error_message=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_19 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_19, data_collection_._PropertyHtmlParser)
    assert var_19.convert_charrefs is True
    assert var_19.scripting is False
    assert var_19.rawdata == ""
    assert var_19.lasttag == "???"
    assert var_19.interesting == re.compile("[&<]")
    assert var_19.cdata_elem is None
    assert var_19.lineno == 1
    assert var_19.offset == 0
    assert var_19.json_ld_blocks == []
    assert var_19.next_data_blocks == []
    assert var_19.html_records == []
    var_20 = "duplex"
    assert var_20 == "duplex"
    var_21 = var_19.handle_data(data=var_20)
    data_collection_.get_reliable_sources(manager=[], source_type=var_21)
    var_23 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_24 = "&%HA`M"
    assert var_24 == "&%HA`M"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=var_23,
        source_type=var_24,
        status=(),
        error_message=var_24,
    )
    assert var_25 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_26 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_27 = data_collection_.deduplicate_property_records(new_records=var_26)
    var_29 = var_27[1]
    assert var_29 == 0
    data_collection_.seed_default_sources()
    var_31 = "'. Valid options: "
    assert var_31 == "'. Valid options: "
    var_32 = "<V"
    assert var_32 == "<V"
    var_33 = data_collection_.SourceCollectionStatus(
        source_id=var_31,
        source_name=None,
        source_type="R",
        status=var_32,
        new_count=var_29,
        error_message=-2602,
    )
    assert var_33 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_34 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_35 = data_collection_.deduplicate_property_records(new_records=var_34)
    var_37 = var_35[1]
    assert var_37 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_40 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_41 = "&%HA`M"
    assert var_41 == "&%HA`M"
    var_42 = data_collection_.SourceCollectionStatus(
        source_id=var_41,
        source_name=var_40,
        source_type=var_41,
        status=(),
        error_message=var_41,
    )
    assert var_42 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_43 = True
    assert var_43 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_43)
    data_collection_.fetch_raw_collected_data(csv_path={}, manager={})


def test_24():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = False
    assert var_5 is False
    var_6 = 1261.26
    assert var_6 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_7 = data_collection_.run_automated_collection(deduplicate=var_5, timeout=var_6)
    data_collection_.format_collection_report(result=var_7)


def test_25():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_13 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_14 = data_collection_.deduplicate_property_records(new_records=var_13)
    var_16 = var_14[1]
    assert var_16 == 0
    var_17 = data_collection_.seed_default_sources()
    var_18 = "cX[tA\n"
    assert var_18 == "cX[tA\n"
    var_19 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_19
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name={"organization": "script", "status": 4279},
        source_type=var_19,
        status=False,
    )
    assert var_20 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_20.__eq__(other=var_17)
    var_22 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_23 = "&%HA`M"
    assert var_23 == "&%HA`M"
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=var_22,
        source_type=var_23,
        status=(),
        error_message=var_23,
    )
    assert var_24 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_25 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_25, data_collection_._PropertyHtmlParser)
    assert var_25.convert_charrefs is True
    assert var_25.scripting is False
    assert var_25.rawdata == ""
    assert var_25.lasttag == "???"
    assert var_25.interesting == re.compile("[&<]")
    assert var_25.cdata_elem is None
    assert var_25.lineno == 1
    assert var_25.offset == 0
    assert var_25.json_ld_blocks == []
    assert var_25.next_data_blocks == []
    assert var_25.html_records == []
    var_26 = "duplex"
    assert var_26 == "duplex"
    var_27 = var_25.handle_data(data=var_26)
    data_collection_.get_reliable_sources(manager=[], source_type=var_27)
    var_29 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_30 = data_collection_.deduplicate_property_records(new_records=var_29)
    var_32 = var_30[1]
    assert var_32 == 0
    data_collection_.seed_default_sources()
    var_34 = False
    assert var_34 is False
    var_35 = 1261.26
    assert var_35 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_36 = data_collection_.run_automated_collection(
        deduplicate=var_34, timeout=var_35
    )
    data_collection_.format_collection_report(result=var_36)
    var_38 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_39 = "&%HA`M"
    assert var_39 == "&%HA`M"
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=var_39,
        source_name=var_38,
        source_type=var_39,
        status=(),
        error_message=var_39,
    )
    assert var_40 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_41 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_42 = data_collection_.deduplicate_property_records(new_records=var_41)
    var_44 = var_42[1]
    assert var_44 == 0
    data_collection_.seed_default_sources()
    var_46 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_47 = data_collection_.deduplicate_property_records(new_records=var_46)
    var_49 = var_47[1]
    assert var_49 == 0
    data_collection_.seed_default_sources()
    var_51 = "'. Valid options: "
    assert var_51 == "'. Valid options: "
    var_52 = "<V"
    assert var_52 == "<V"
    var_53 = data_collection_.SourceCollectionStatus(
        source_id=var_51,
        source_name=None,
        source_type="R",
        status=var_52,
        new_count=var_49,
        error_message=-2602,
    )
    assert var_53 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_55 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_56 = "&%HA`M"
    assert var_56 == "&%HA`M"
    var_57 = data_collection_.SourceCollectionStatus(
        source_id=var_56,
        source_name=var_55,
        source_type=var_56,
        status=(),
        error_message=var_56,
    )
    assert var_57 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_58 = True
    assert var_58 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_58)
    var_6.__eq__(other=1000000.0)


def test_26():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    data_collection_.seed_default_sources()
    var_11 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = "&%HA`M"
    assert var_12 == "&%HA`M"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_11,
        source_type=var_12,
        status=(),
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_14 = data_collection_.extract_collected_property_locations(records=var_11)
    assert var_14 == LocationExtractionResult(
        total_records=0,
        extracted_count=0,
        missing_count=0,
        city_count=0,
        area_count=0,
        postcode_count=0,
        persisted_count=0,
        target_csv_path=str(data_collection_.DEFAULT_PROPERTIES_CSV_PATH),
        updated_records=[],
        issues=[],
    )


def test_27():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_7 = "&%HA`M"
    assert var_7 == "&%HA`M"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=var_6,
        source_type=var_7,
        status=(),
        error_message=var_7,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    data_collection_.seed_default_sources()
    var_14 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_15 = "&%HA`M"
    assert var_15 == "&%HA`M"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=var_14,
        source_type=var_15,
        status=(),
        error_message=var_15,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_17 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_17, data_collection_._PropertyHtmlParser)
    assert var_17.convert_charrefs is True
    assert var_17.scripting is False
    assert var_17.rawdata == ""
    assert var_17.lasttag == "???"
    assert var_17.interesting == re.compile("[&<]")
    assert var_17.cdata_elem is None
    assert var_17.lineno == 1
    assert var_17.offset == 0
    assert var_17.json_ld_blocks == []
    assert var_17.next_data_blocks == []
    assert var_17.html_records == []
    var_18 = "duplex"
    assert var_18 == "duplex"
    var_19 = var_17.handle_data(data=var_18)
    data_collection_.get_reliable_sources(manager=[], source_type=var_19)
    var_21 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    data_collection_.seed_default_sources()
    var_26 = False
    assert var_26 is False
    var_27 = 1261.26
    assert var_27 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_28 = data_collection_.run_automated_collection(
        deduplicate=var_26, timeout=var_27
    )
    data_collection_.format_collection_report(result=var_28)
    var_30 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_31 = "&%HA`M"
    assert var_31 == "&%HA`M"
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_31,
        source_name=var_30,
        source_type=var_31,
        status=(),
        error_message=var_31,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_33 = data_collection_.extract_collected_property_prices
    var_34 = -1
    assert var_34 == -1
    var_35 = "6-;`M\nl+:hCpiv-5g6"
    assert var_35 == "6-;`M\nl+:hCpiv-5g6"
    var_36 = data_collection_.CollectionResult(
        sources_evaluated=var_33,
        sources_processed=var_33,
        sources_succeeded=var_32,
        sources_failed=var_30,
        total_extracted=var_33,
        duplicates_skipped=var_33,
        new_records_collected=var_31,
        records_persisted=var_34,
        target_csv_path=None,
        collected_at=var_35,
    )
    assert isinstance(var_36, data_collection_.CollectionResult)
    assert var_36.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_36.sources_failed == []
    assert var_36.new_records_collected == "&%HA`M"
    assert var_36.records_persisted == -1
    assert var_36.target_csv_path is None
    assert var_36.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_36.source_statuses == []
    assert var_36.collected_records == []
    var_36.__eq__(other=var_35)
    var_38 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_38, data_collection_._PropertyHtmlParser)
    assert var_38.convert_charrefs is True
    assert var_38.scripting is False
    assert var_38.rawdata == ""
    assert var_38.lasttag == "???"
    assert var_38.interesting == re.compile("[&<]")
    assert var_38.cdata_elem is None
    assert var_38.lineno == 1
    assert var_38.offset == 0
    assert var_38.json_ld_blocks == []
    assert var_38.next_data_blocks == []
    assert var_38.html_records == []
    var_39 = "duplex"
    assert var_39 == "duplex"
    var_38.handle_data(data=var_39)
    var_41 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_42 = data_collection_.deduplicate_property_records(new_records=var_41)
    var_44 = var_42[1]
    assert var_44 == 0
    var_45 = data_collection_.seed_default_sources()
    var_46 = "cX[tA\n"
    assert var_46 == "cX[tA\n"
    var_47 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_47
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_48 = data_collection_.SourceCollectionStatus(
        source_id=var_46,
        source_name={"organization": "script", "status": 4279},
        source_type=var_47,
        status=False,
    )
    assert var_48 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_48.__eq__(other=var_45)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_51 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_52 = data_collection_.deduplicate_property_records(new_records=var_51)
    var_54 = var_52[1]
    assert var_54 == 0
    data_collection_.seed_default_sources(data_dir="KD")


def test_28():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    var_8 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = "&%HA`M"
    assert var_9 == "&%HA`M"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_8,
        source_type=var_9,
        status=(),
        error_message=var_9,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_11 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_11, data_collection_._PropertyHtmlParser)
    assert var_11.convert_charrefs is True
    assert var_11.scripting is False
    assert var_11.rawdata == ""
    assert var_11.lasttag == "???"
    assert var_11.interesting == re.compile("[&<]")
    assert var_11.cdata_elem is None
    assert var_11.lineno == 1
    assert var_11.offset == 0
    assert var_11.json_ld_blocks == []
    assert var_11.next_data_blocks == []
    assert var_11.html_records == []
    var_12 = "duplex"
    assert var_12 == "duplex"
    var_13 = var_11.handle_data(data=var_12)
    data_collection_.get_reliable_sources(manager=[], source_type=var_13)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_16 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_17 = "&%HA`M"
    assert var_17 == "&%HA`M"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_16,
        source_type=var_17,
        status=(),
        error_message=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_19 = True
    assert var_19 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_19)
    var_21 = 839
    assert var_21 == 839
    var_22 = data_collection_.CollectionResult(
        sources_evaluated=-1436,
        sources_processed=var_6,
        sources_succeeded=var_21,
        sources_failed=var_21,
        total_extracted=var_19,
        duplicates_skipped=var_21,
        new_records_collected=var_5,
        records_persisted=1878.56,
        target_csv_path=var_13,
        collected_at=var_18,
        collected_records=var_19,
    )
    assert isinstance(var_22, data_collection_.CollectionResult)
    assert var_22.sources_evaluated == -1436
    assert isinstance(var_22.sources_processed, data_collection_.CollectionResult)
    assert var_22.sources_succeeded == 839
    assert var_22.sources_failed == 839
    assert var_22.total_extracted is True
    assert var_22.duplicates_skipped == 839
    assert var_22.new_records_collected == "6-;`M\nl+:hCpiv-5g6"
    assert var_22.records_persisted == pytest.approx(1878.56, abs=0.01, rel=0.01)
    assert var_22.target_csv_path is None
    assert var_22.collected_at == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_22.source_statuses == []
    assert var_22.collected_records is True


def test_29():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_12 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_12, data_collection_._PropertyHtmlParser)
    assert var_12.convert_charrefs is True
    assert var_12.scripting is False
    assert var_12.rawdata == ""
    assert var_12.lasttag == "???"
    assert var_12.interesting == re.compile("[&<]")
    assert var_12.cdata_elem is None
    assert var_12.lineno == 1
    assert var_12.offset == 0
    assert var_12.json_ld_blocks == []
    assert var_12.next_data_blocks == []
    assert var_12.html_records == []
    var_13 = "duplex"
    assert var_13 == "duplex"
    var_14 = var_12.handle_data(data=var_13)
    data_collection_.get_reliable_sources(manager=[], source_type=var_14)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_17 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_18 = "&%HA`M"
    assert var_18 == "&%HA`M"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=var_17,
        source_type=var_18,
        status=(),
        error_message=var_18,
    )
    assert var_19 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_20 = True
    assert var_20 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_20)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_23 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_23, data_collection_._PropertyHtmlParser)
    assert var_23.convert_charrefs is True
    assert var_23.scripting is False
    assert var_23.rawdata == ""
    assert var_23.lasttag == "???"
    assert var_23.interesting == re.compile("[&<]")
    assert var_23.cdata_elem is None
    assert var_23.lineno == 1
    assert var_23.offset == 0
    assert var_23.json_ld_blocks == []
    assert var_23.next_data_blocks == []
    assert var_23.html_records == []
    var_24 = "duplex"
    assert var_24 == "duplex"
    var_23.handle_data(data=var_24)
    var_26 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_27 = data_collection_.deduplicate_property_records(new_records=var_26)
    var_29 = var_27[1]
    assert var_29 == 0
    data_collection_.seed_default_sources()
    var_31 = False
    assert var_31 is False
    var_32 = 1261.26
    assert var_32 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_33 = data_collection_.run_automated_collection(
        deduplicate=var_31, timeout=var_32
    )
    data_collection_.format_collection_report(result=var_33)
    var_35 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_36 = data_collection_.deduplicate_property_records(new_records=var_35)
    var_38 = var_36[1]
    assert var_38 == 0
    data_collection_.seed_default_sources()
    var_40 = "'. Valid options: "
    assert var_40 == "'. Valid options: "
    var_41 = "<V"
    assert var_41 == "<V"
    var_42 = data_collection_.SourceCollectionStatus(
        source_id=var_40,
        source_name=None,
        source_type="R",
        status=var_41,
        new_count=var_38,
        error_message=-2602,
    )
    assert var_42 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_43 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_44 = "&%HA`M"
    assert var_44 == "&%HA`M"
    var_45 = data_collection_.SourceCollectionStatus(
        source_id=var_44,
        source_name=var_43,
        source_type=var_44,
        status=(),
        error_message=var_44,
    )
    assert var_45 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_46 = data_collection_.extract_collected_property_prices
    var_47 = -1
    assert var_47 == -1
    var_48 = "6-;`M\nl+:hCpiv-5g6"
    assert var_48 == "6-;`M\nl+:hCpiv-5g6"
    var_49 = data_collection_.CollectionResult(
        sources_evaluated=var_46,
        sources_processed=var_46,
        sources_succeeded=var_45,
        sources_failed=var_43,
        total_extracted=var_46,
        duplicates_skipped=var_46,
        new_records_collected=var_44,
        records_persisted=var_47,
        target_csv_path=None,
        collected_at=var_48,
    )
    assert isinstance(var_49, data_collection_.CollectionResult)
    assert var_49.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_49.sources_failed == []
    assert var_49.new_records_collected == "&%HA`M"
    assert var_49.records_persisted == -1
    assert var_49.target_csv_path is None
    assert var_49.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_49.source_statuses == []
    assert var_49.collected_records == []
    var_49.__eq__(other=var_48)
    data_collection_.run_automated_collection(manager=var_17)


def test_30():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    data_collection_.seed_default_sources()
    var_8 = "'. Valid options: "
    assert var_8 == "'. Valid options: "
    var_9 = "<V"
    assert var_9 == "<V"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=None,
        source_type="R",
        status=var_9,
        new_count=var_6,
        error_message=-2602,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_13 = "&%HA`M"
    assert var_13 == "&%HA`M"
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name=var_12,
        source_type=var_13,
        status=(),
        error_message=var_13,
    )
    assert var_14 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_15 = True
    assert var_15 is True
    var_16 = data_collection_.run_automated_collection(persist_to_properties_csv=var_15)
    var_17 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_18 = data_collection_.deduplicate_property_records(new_records=var_17)
    var_20 = var_18[1]
    assert var_20 == 0
    var_21 = data_collection_.seed_default_sources()
    var_22 = "cX[tA\n"
    assert var_22 == "cX[tA\n"
    var_23 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_23
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_22,
        source_name={"organization": "script", "status": 4279},
        source_type=var_23,
        status=False,
    )
    assert var_24 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_24.__eq__(other=var_21)
    var_26 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_27 = "&%HA`M"
    assert var_27 == "&%HA`M"
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_27,
        source_name=var_26,
        source_type=var_27,
        status=(),
        error_message=var_27,
    )
    assert var_28 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_29 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_29, data_collection_._PropertyHtmlParser)
    assert var_29.convert_charrefs is True
    assert var_29.scripting is False
    assert var_29.rawdata == ""
    assert var_29.lasttag == "???"
    assert var_29.interesting == re.compile("[&<]")
    assert var_29.cdata_elem is None
    assert var_29.lineno == 1
    assert var_29.offset == 0
    assert var_29.json_ld_blocks == []
    assert var_29.next_data_blocks == []
    assert var_29.html_records == []
    var_30 = "duplex"
    assert var_30 == "duplex"
    var_31 = var_29.handle_data(data=var_30)
    data_collection_.get_reliable_sources(manager=[], source_type=var_31)
    var_33 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_34 = data_collection_.deduplicate_property_records(new_records=var_33)
    var_36 = var_34[1]
    assert var_36 == 0
    data_collection_.seed_default_sources()
    var_38 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_39 = data_collection_.deduplicate_property_records(new_records=var_38)
    var_41 = var_39[1]
    assert var_41 == 0
    var_42 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_43 = "&%HA`M"
    assert var_43 == "&%HA`M"
    var_44 = data_collection_.SourceCollectionStatus(
        source_id=var_43,
        source_name=var_42,
        source_type=var_43,
        status=(),
        error_message=var_43,
    )
    assert var_44 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_45 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_46 = "&%HA`M"
    assert var_46 == "&%HA`M"
    var_47 = data_collection_.SourceCollectionStatus(
        source_id=var_46,
        source_name=var_45,
        source_type=var_46,
        status=(),
        error_message=var_46,
    )
    assert var_47 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_48 = data_collection_.extract_collected_property_prices
    var_49 = -1
    assert var_49 == -1
    var_50 = "6-;`M\nl+:hCpiv-5g6"
    assert var_50 == "6-;`M\nl+:hCpiv-5g6"
    var_51 = data_collection_.CollectionResult(
        sources_evaluated=var_48,
        sources_processed=var_48,
        sources_succeeded=var_47,
        sources_failed=var_45,
        total_extracted=var_48,
        duplicates_skipped=var_48,
        new_records_collected=var_46,
        records_persisted=var_49,
        target_csv_path=None,
        collected_at=var_50,
    )
    assert isinstance(var_51, data_collection_.CollectionResult)
    assert var_51.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_51.sources_failed == []
    assert var_51.new_records_collected == "&%HA`M"
    assert var_51.records_persisted == -1
    assert var_51.target_csv_path is None
    assert var_51.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_51.source_statuses == []
    assert var_51.collected_records == []
    var_51.__eq__(other=var_50)
    data_collection_.format_collection_report(result=var_16)


def test_31():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_4 = "&%HA`M"
    assert var_4 == "&%HA`M"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_3,
        source_type=var_4,
        status=(),
        error_message=var_4,
    )
    assert var_5 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6 = data_collection_.extract_collected_property_prices
    var_7 = -1
    assert var_7 == -1
    var_8 = "6-;`M\nl+:hCpiv-5g6"
    assert var_8 == "6-;`M\nl+:hCpiv-5g6"
    var_9 = data_collection_.CollectionResult(
        sources_evaluated=var_6,
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=var_3,
        total_extracted=var_6,
        duplicates_skipped=var_6,
        new_records_collected=var_4,
        records_persisted=var_7,
        target_csv_path=None,
        collected_at=var_8,
    )
    assert isinstance(var_9, data_collection_.CollectionResult)
    assert var_9.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_9.sources_failed == []
    assert var_9.new_records_collected == "&%HA`M"
    assert var_9.records_persisted == -1
    assert var_9.target_csv_path is None
    assert var_9.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_9.source_statuses == []
    assert var_9.collected_records == []
    var_9.__eq__(other=var_8)
    var_11 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_12 = data_collection_.deduplicate_property_records(new_records=var_11)
    var_14 = var_12[1]
    assert var_14 == 0
    data_collection_.seed_default_sources()
    var_16 = "'. Valid options: "
    assert var_16 == "'. Valid options: "
    var_17 = "<V"
    assert var_17 == "<V"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=None,
        source_type="R",
        status=var_17,
        new_count=var_14,
        error_message=-2602,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_19 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_20 = data_collection_.deduplicate_property_records(new_records=var_19)
    var_22 = var_20[1]
    assert var_22 == 0
    var_23 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_24 = "&%HA`M"
    assert var_24 == "&%HA`M"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=var_23,
        source_type=var_24,
        status=(),
        error_message=var_24,
    )
    assert var_25 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_26 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_26, data_collection_._PropertyHtmlParser)
    assert var_26.convert_charrefs is True
    assert var_26.scripting is False
    assert var_26.rawdata == ""
    assert var_26.lasttag == "???"
    assert var_26.interesting == re.compile("[&<]")
    assert var_26.cdata_elem is None
    assert var_26.lineno == 1
    assert var_26.offset == 0
    assert var_26.json_ld_blocks == []
    assert var_26.next_data_blocks == []
    assert var_26.html_records == []
    var_27 = "duplex"
    assert var_27 == "duplex"
    var_28 = var_26.handle_data(data=var_27)
    data_collection_.get_reliable_sources(manager=[], source_type=var_28)
    var_30 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_31 = data_collection_.deduplicate_property_records(new_records=var_30)
    var_33 = var_31[1]
    assert var_33 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_36 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_37 = "&%HA`M"
    assert var_37 == "&%HA`M"
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=var_37,
        source_name=var_36,
        source_type=var_37,
        status=(),
        error_message=var_37,
    )
    assert var_38 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_39 = True
    assert var_39 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_39)
    var_41 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_41, data_collection_._PropertyHtmlParser)
    assert var_41.convert_charrefs is True
    assert var_41.scripting is False
    assert var_41.rawdata == ""
    assert var_41.lasttag == "???"
    assert var_41.interesting == re.compile("[&<]")
    assert var_41.cdata_elem is None
    assert var_41.lineno == 1
    assert var_41.offset == 0
    assert var_41.json_ld_blocks == []
    assert var_41.next_data_blocks == []
    assert var_41.html_records == []


def test_32():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_3, data_collection_._PropertyHtmlParser)
    assert var_3.convert_charrefs is True
    assert var_3.scripting is False
    assert var_3.rawdata == ""
    assert var_3.lasttag == "???"
    assert var_3.interesting == re.compile("[&<]")
    assert var_3.cdata_elem is None
    assert var_3.lineno == 1
    assert var_3.offset == 0
    assert var_3.json_ld_blocks == []
    assert var_3.next_data_blocks == []
    assert var_3.html_records == []
    var_4 = "duplex"
    assert var_4 == "duplex"
    var_5 = var_3.handle_data(data=var_4)
    data_collection_.get_reliable_sources(manager=[], source_type=var_5)
    var_7 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_8 = "&%HA`M"
    assert var_8 == "&%HA`M"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=var_7,
        source_type=var_8,
        status=(),
        error_message=var_8,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = "&%HA`M"
    assert var_12 == "&%HA`M"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_11,
        source_type=var_12,
        status=(),
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_14 = True
    assert var_14 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_14)
    var_16 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_17 = data_collection_.deduplicate_property_records(new_records=var_16)
    var_19 = var_17[1]
    assert var_19 == 0
    var_20 = data_collection_.seed_default_sources()
    var_21 = "cX[tA\n"
    assert var_21 == "cX[tA\n"
    var_22 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_22
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_21,
        source_name={"organization": "script", "status": 4279},
        source_type=var_22,
        status=False,
    )
    assert var_23 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_23.__eq__(other=var_20)
    var_25 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_26 = data_collection_.deduplicate_property_records(new_records=var_25)
    var_28 = var_26[1]
    assert var_28 == 0
    data_collection_.seed_default_sources()
    var_30 = "'. Valid options: "
    assert var_30 == "'. Valid options: "
    var_31 = "<V"
    assert var_31 == "<V"
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_30,
        source_name=None,
        source_type="R",
        status=var_31,
        new_count=var_28,
        error_message=-2602,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )


def test_33():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    data_collection_.seed_default_sources()
    var_11 = False
    assert var_11 is False
    var_12 = 1261.26
    assert var_12 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_13 = data_collection_.run_automated_collection(
        deduplicate=var_11, timeout=var_12
    )
    data_collection_.format_collection_report(result=var_13)
    var_15 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_21 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_22 = "&%HA`M"
    assert var_22 == "&%HA`M"
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_22,
        source_name=var_21,
        source_type=var_22,
        status=(),
        error_message=var_22,
    )
    assert var_23 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.generate_mock_collected_properties(include_area_fields=var_11)


def test_34():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = "'. Valid options: "
    assert var_5 == "'. Valid options: "
    var_6 = "<V"
    assert var_6 == "<V"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=None,
        source_type="R",
        status=var_6,
        new_count=var_3,
        error_message=-2602,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = "&%HA`M"
    assert var_9 == "&%HA`M"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_8,
        source_type=var_9,
        status=(),
        error_message=var_9,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_11 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_11, data_collection_._PropertyHtmlParser)
    assert var_11.convert_charrefs is True
    assert var_11.scripting is False
    assert var_11.rawdata == ""
    assert var_11.lasttag == "???"
    assert var_11.interesting == re.compile("[&<]")
    assert var_11.cdata_elem is None
    assert var_11.lineno == 1
    assert var_11.offset == 0
    assert var_11.json_ld_blocks == []
    assert var_11.next_data_blocks == []
    assert var_11.html_records == []
    var_12 = "duplex"
    assert var_12 == "duplex"
    var_13 = var_11.handle_data(data=var_12)
    data_collection_.get_reliable_sources(manager=[], source_type=var_13)
    var_15 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    data_collection_.seed_default_sources()
    var_20 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_21 = data_collection_.deduplicate_property_records(new_records=var_20)
    var_23 = var_21[1]
    assert var_23 == 0
    var_24 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_25 = data_collection_.deduplicate_property_records(new_records=var_24)
    var_27 = var_25[1]
    assert var_27 == 0
    var_28 = data_collection_.seed_default_sources()
    var_29 = "cX[tA\n"
    assert var_29 == "cX[tA\n"
    var_30 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_30
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name={"organization": "script", "status": 4279},
        source_type=var_30,
        status=False,
    )
    assert var_31 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_31.__eq__(other=var_28)
    var_33 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_34 = "&%HA`M"
    assert var_34 == "&%HA`M"
    var_35 = data_collection_.SourceCollectionStatus(
        source_id=var_34,
        source_name=var_33,
        source_type=var_34,
        status=(),
        error_message=var_34,
    )
    assert var_35 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_37 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_38 = data_collection_.deduplicate_property_records(new_records=var_37)
    var_40 = var_38[1]
    assert var_40 == 0
    data_collection_.seed_default_sources()
    var_42 = False
    assert var_42 is False
    var_43 = 1261.26
    assert var_43 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_44 = data_collection_.run_automated_collection(
        deduplicate=var_42, timeout=var_43
    )
    data_collection_.format_collection_report(result=var_44)
    var_46 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_47 = "&%HA`M"
    assert var_47 == "&%HA`M"
    var_48 = data_collection_.SourceCollectionStatus(
        source_id=var_47,
        source_name=var_46,
        source_type=var_47,
        status=(),
        error_message=var_47,
    )
    assert var_48 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_49 = data_collection_.extract_collected_property_prices
    var_50 = -1
    assert var_50 == -1
    var_51 = "6-;`M\nl+:hCpiv-5g6"
    assert var_51 == "6-;`M\nl+:hCpiv-5g6"
    var_52 = data_collection_.CollectionResult(
        sources_evaluated=var_49,
        sources_processed=var_49,
        sources_succeeded=var_48,
        sources_failed=var_46,
        total_extracted=var_49,
        duplicates_skipped=var_49,
        new_records_collected=var_47,
        records_persisted=var_50,
        target_csv_path=None,
        collected_at=var_51,
    )
    assert isinstance(var_52, data_collection_.CollectionResult)
    assert var_52.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_52.sources_failed == []
    assert var_52.new_records_collected == "&%HA`M"
    assert var_52.records_persisted == -1
    assert var_52.target_csv_path is None
    assert var_52.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_52.source_statuses == []
    assert var_52.collected_records == []
    var_52.__eq__(other=var_51)
    var_54 = 12
    assert var_54 == 12
    var_55 = 3194
    assert var_55 == 3194
    var_56 = data_collection_.CollectionResult(
        sources_evaluated=var_23,
        sources_processed=var_54,
        sources_succeeded=var_49,
        sources_failed=var_55,
        total_extracted=var_50,
        duplicates_skipped=var_54,
        new_records_collected=var_18,
        records_persisted=True,
        target_csv_path=var_9,
        collected_at=1,
    )
    assert isinstance(var_56, data_collection_.CollectionResult)
    assert var_56.sources_evaluated == 0
    assert var_56.sources_processed == 12
    assert var_56.sources_failed == 3194
    assert var_56.total_extracted == -1
    assert var_56.duplicates_skipped == 12
    assert var_56.new_records_collected == 0
    assert var_56.records_persisted is True
    assert var_56.target_csv_path == "&%HA`M"
    assert var_56.collected_at == 1
    assert var_56.source_statuses == []
    assert var_56.collected_records == []


def test_35():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.fetch_raw_collected_data(
        csv_path=var_9, include_registered_csv_sources=("ensuite\nEH",)
    )


def test_36():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_4, data_collection_._PropertyHtmlParser)
    assert var_4.convert_charrefs is True
    assert var_4.scripting is False
    assert var_4.rawdata == ""
    assert var_4.lasttag == "???"
    assert var_4.interesting == re.compile("[&<]")
    assert var_4.cdata_elem is None
    assert var_4.lineno == 1
    assert var_4.offset == 0
    assert var_4.json_ld_blocks == []
    assert var_4.next_data_blocks == []
    assert var_4.html_records == []
    var_5 = "duplex"
    assert var_5 == "duplex"
    var_4.handle_data(data=var_5)
    var_7 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_8 = "&%HA`M"
    assert var_8 == "&%HA`M"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=var_7,
        source_type=var_8,
        status=(),
        error_message=var_8,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_10 = data_collection_.extract_collected_property_prices
    var_11 = -1
    assert var_11 == -1
    var_12 = "6-;`M\nl+:hCpiv-5g6"
    assert var_12 == "6-;`M\nl+:hCpiv-5g6"
    var_13 = data_collection_.CollectionResult(
        sources_evaluated=var_10,
        sources_processed=var_10,
        sources_succeeded=var_9,
        sources_failed=var_7,
        total_extracted=var_10,
        duplicates_skipped=var_10,
        new_records_collected=var_8,
        records_persisted=var_11,
        target_csv_path=None,
        collected_at=var_12,
    )
    assert isinstance(var_13, data_collection_.CollectionResult)
    assert var_13.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_13.sources_failed == []
    assert var_13.new_records_collected == "&%HA`M"
    assert var_13.records_persisted == -1
    assert var_13.target_csv_path is None
    assert var_13.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_13.source_statuses == []
    assert var_13.collected_records == []
    var_13.__eq__(other=var_12)
    var_15 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_16 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_17 = "&%HA`M"
    assert var_17 == "&%HA`M"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_16,
        source_type=var_17,
        status=(),
        error_message=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_19 = True
    assert var_19 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_19)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_22 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_23 = "&%HA`M"
    assert var_23 == "&%HA`M"
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=var_22,
        source_type=var_23,
        status=(),
        error_message=var_23,
    )
    assert var_24 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_25 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_26 = data_collection_.deduplicate_property_records(new_records=var_25)
    var_28 = var_26[1]
    assert var_28 == 0
    data_collection_.seed_default_sources()
    var_30 = False
    assert var_30 is False
    var_31 = 1261.26
    assert var_31 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_32 = data_collection_.run_automated_collection(
        deduplicate=var_30, timeout=var_31
    )
    data_collection_.format_collection_report(result=var_32)
    var_34 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_35 = "&%HA`M"
    assert var_35 == "&%HA`M"
    var_36 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=var_34,
        source_type=var_35,
        status=(),
        error_message=var_35,
    )
    assert var_36 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_37 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_37, data_collection_._PropertyHtmlParser)
    assert var_37.convert_charrefs is True
    assert var_37.scripting is False
    assert var_37.rawdata == ""
    assert var_37.lasttag == "???"
    assert var_37.interesting == re.compile("[&<]")
    assert var_37.cdata_elem is None
    assert var_37.lineno == 1
    assert var_37.offset == 0
    assert var_37.json_ld_blocks == []
    assert var_37.next_data_blocks == []
    assert var_37.html_records == []
    var_38 = "duplex"
    assert var_38 == "duplex"
    var_39 = var_37.handle_data(data=var_38)
    data_collection_.get_reliable_sources(manager=[], source_type=var_39)
    var_41 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_42 = data_collection_.deduplicate_property_records(new_records=var_41)
    var_44 = var_42[1]
    assert var_44 == 0
    data_collection_.seed_default_sources()
    var_46 = "'. Valid options: "
    assert var_46 == "'. Valid options: "
    var_47 = "<V"
    assert var_47 == "<V"
    var_48 = data_collection_.SourceCollectionStatus(
        source_id=var_46,
        source_name=None,
        source_type="R",
        status=var_47,
        new_count=var_44,
        error_message=-2602,
    )
    assert var_48 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_49 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_50 = data_collection_.deduplicate_property_records(new_records=var_49)
    var_52 = var_50[1]
    assert var_52 == 0
    var_53 = data_collection_.seed_default_sources()
    var_54 = "cX[tA\n"
    assert var_54 == "cX[tA\n"
    var_55 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_55
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_56 = data_collection_.SourceCollectionStatus(
        source_id=var_54,
        source_name={"organization": "script", "status": 4279},
        source_type=var_55,
        status=False,
    )
    assert var_56 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_56.__eq__(other=var_53)
    var_9.__eq__(other=var_15)


def test_37():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    data_collection_.seed_default_sources()
    var_13 = False
    assert var_13 is False
    var_14 = 1261.26
    assert var_14 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_15 = data_collection_.run_automated_collection(
        deduplicate=var_13, timeout=var_14
    )
    data_collection_.format_collection_report(result=var_15)
    var_17 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_18 = data_collection_.deduplicate_property_records(new_records=var_17)
    var_20 = var_18[1]
    assert var_20 == 0
    data_collection_.seed_default_sources()
    data_collection_.generate_mock_collected_properties()


def test_38():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_2 = var_1[0]
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = "&%HA`M"
    assert var_6 == "&%HA`M"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_5,
        source_type=var_6,
        status=(),
        error_message=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_8, data_collection_._PropertyHtmlParser)
    assert var_8.convert_charrefs is True
    assert var_8.scripting is False
    assert var_8.rawdata == ""
    assert var_8.lasttag == "???"
    assert var_8.interesting == re.compile("[&<]")
    assert var_8.cdata_elem is None
    assert var_8.lineno == 1
    assert var_8.offset == 0
    assert var_8.json_ld_blocks == []
    assert var_8.next_data_blocks == []
    assert var_8.html_records == []
    var_8.handle_starttag(tag=var_6, attrs=var_2)


def test_39():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_6 = data_collection_.deduplicate_property_records(new_records=var_5)
    var_8 = var_6[1]
    assert var_8 == 0
    var_9 = data_collection_.seed_default_sources()
    var_10 = "cX[tA\n"
    assert var_10 == "cX[tA\n"
    var_11 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_11
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name={"organization": "script", "status": 4279},
        source_type=var_11,
        status=False,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_12.__eq__(other=var_9)
    var_14 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_15 = data_collection_.deduplicate_property_records(new_records=var_14)
    var_17 = var_15[1]
    assert var_17 == 0
    data_collection_.collect_from_csv_source(source=var_12)


def test_40():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_6 = data_collection_.deduplicate_property_records(new_records=var_5)
    var_8 = var_6[1]
    assert var_8 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = "&%HA`M"
    assert var_11 == "&%HA`M"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=var_10,
        source_type=var_11,
        status=(),
        error_message=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_13 = data_collection_.extract_collected_property_prices
    var_14 = -1
    assert var_14 == -1
    var_15 = "6-;`M\nl+:hCpiv-5g6"
    assert var_15 == "6-;`M\nl+:hCpiv-5g6"
    var_16 = data_collection_.CollectionResult(
        sources_evaluated=var_13,
        sources_processed=var_13,
        sources_succeeded=var_12,
        sources_failed=var_10,
        total_extracted=var_13,
        duplicates_skipped=var_13,
        new_records_collected=var_11,
        records_persisted=var_14,
        target_csv_path=None,
        collected_at=var_15,
    )
    assert isinstance(var_16, data_collection_.CollectionResult)
    assert var_16.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_16.sources_failed == []
    assert var_16.new_records_collected == "&%HA`M"
    assert var_16.records_persisted == -1
    assert var_16.target_csv_path is None
    assert var_16.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_16.source_statuses == []
    assert var_16.collected_records == []
    var_17 = var_16.__eq__(other=var_15)
    data_collection_.generate_mock_collected_properties(include_area_fields=var_17)


def test_41():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = "&%HA`M"
    assert var_11 == "&%HA`M"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=var_10,
        source_type=var_11,
        status=(),
        error_message=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_13 = True
    assert var_13 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_13)
    var_15 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    data_collection_.seed_default_sources()
    var_20 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_21 = "&%HA`M"
    assert var_21 == "&%HA`M"
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_21,
        source_name=var_20,
        source_type=var_21,
        status=(),
        error_message=var_21,
    )
    assert var_22 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_23 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_24 = "&%HA`M"
    assert var_24 == "&%HA`M"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=var_23,
        source_type=var_24,
        status=(),
        error_message=var_24,
    )
    assert var_25 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_26 = data_collection_.extract_collected_property_prices
    var_27 = -1
    assert var_27 == -1
    var_28 = "6-;`M\nl+:hCpiv-5g6"
    assert var_28 == "6-;`M\nl+:hCpiv-5g6"
    var_29 = data_collection_.CollectionResult(
        sources_evaluated=var_26,
        sources_processed=var_26,
        sources_succeeded=var_25,
        sources_failed=var_23,
        total_extracted=var_26,
        duplicates_skipped=var_26,
        new_records_collected=var_24,
        records_persisted=var_27,
        target_csv_path=None,
        collected_at=var_28,
    )
    assert isinstance(var_29, data_collection_.CollectionResult)
    assert var_29.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_29.sources_failed == []
    assert var_29.new_records_collected == "&%HA`M"
    assert var_29.records_persisted == -1
    assert var_29.target_csv_path is None
    assert var_29.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_29.source_statuses == []
    assert var_29.collected_records == []
    var_29.__eq__(other=var_28)
    var_31 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_32 = "&%HA`M"
    assert var_32 == "&%HA`M"
    var_33 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=var_31,
        source_type=var_32,
        status=(),
        error_message=var_32,
    )
    assert var_33 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_34 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_34, data_collection_._PropertyHtmlParser)
    assert var_34.convert_charrefs is True
    assert var_34.scripting is False
    assert var_34.rawdata == ""
    assert var_34.lasttag == "???"
    assert var_34.interesting == re.compile("[&<]")
    assert var_34.cdata_elem is None
    assert var_34.lineno == 1
    assert var_34.offset == 0
    assert var_34.json_ld_blocks == []
    assert var_34.next_data_blocks == []
    assert var_34.html_records == []
    var_35 = "duplex"
    assert var_35 == "duplex"
    var_36 = var_34.handle_data(data=var_35)
    data_collection_.get_reliable_sources(manager=[], source_type=var_36)
    var_38 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_39 = data_collection_.deduplicate_property_records(new_records=var_38)
    var_41 = var_39[1]
    assert var_41 == 0
    data_collection_.seed_default_sources()
    var_43 = "'. Valid options: "
    assert var_43 == "'. Valid options: "
    var_44 = "<V"
    assert var_44 == "<V"
    var_45 = data_collection_.SourceCollectionStatus(
        source_id=var_43,
        source_name=None,
        source_type="R",
        status=var_44,
        new_count=var_41,
        error_message=-2602,
    )
    assert var_45 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_46 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_47 = data_collection_.deduplicate_property_records(new_records=var_46)
    var_49 = var_47[1]
    assert var_49 == 0
    var_50 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_50, data_collection_._PropertyHtmlParser)
    assert var_50.convert_charrefs is True
    assert var_50.scripting is False
    assert var_50.rawdata == ""
    assert var_50.lasttag == "???"
    assert var_50.interesting == re.compile("[&<]")
    assert var_50.cdata_elem is None
    assert var_50.lineno == 1
    assert var_50.offset == 0
    assert var_50.json_ld_blocks == []
    assert var_50.next_data_blocks == []
    assert var_50.html_records == []


def test_42():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = data_collection_.extract_collected_property_prices
    var_5 = -1
    assert var_5 == -1
    var_6 = "6-;`M\nl+:hCpiv-5g6"
    assert var_6 == "6-;`M\nl+:hCpiv-5g6"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_4,
        sources_succeeded=var_3,
        sources_failed=var_1,
        total_extracted=var_4,
        duplicates_skipped=var_4,
        new_records_collected=var_2,
        records_persisted=var_5,
        target_csv_path=None,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_7.sources_failed == []
    assert var_7.new_records_collected == "&%HA`M"
    assert var_7.records_persisted == -1
    assert var_7.target_csv_path is None
    assert var_7.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_7.__eq__(other=var_6)
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_12 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_12, data_collection_._PropertyHtmlParser)
    assert var_12.convert_charrefs is True
    assert var_12.scripting is False
    assert var_12.rawdata == ""
    assert var_12.lasttag == "???"
    assert var_12.interesting == re.compile("[&<]")
    assert var_12.cdata_elem is None
    assert var_12.lineno == 1
    assert var_12.offset == 0
    assert var_12.json_ld_blocks == []
    assert var_12.next_data_blocks == []
    assert var_12.html_records == []
    var_13 = "duplex"
    assert var_13 == "duplex"
    var_14 = var_12.handle_data(data=var_13)
    data_collection_.get_reliable_sources(manager=[], source_type=var_14)
    var_16 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_17 = data_collection_.deduplicate_property_records(new_records=var_16)
    var_19 = var_17[1]
    assert var_19 == 0
    var_20 = data_collection_.seed_default_sources()
    var_21 = "cX[tA\n"
    assert var_21 == "cX[tA\n"
    var_22 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_22
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_21,
        source_name={"organization": "script", "status": 4279},
        source_type=var_22,
        status=False,
    )
    assert var_23 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_23.__eq__(other=var_20)
    data_collection_.generate_mock_collected_properties()


def test_43():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_14 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_15 = data_collection_.deduplicate_property_records(new_records=var_14)
    var_17 = var_15[1]
    assert var_17 == 0
    data_collection_.seed_default_sources()
    var_19 = "'. Valid options: "
    assert var_19 == "'. Valid options: "
    var_20 = "<V"
    assert var_20 == "<V"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=None,
        source_type="R",
        status=var_20,
        new_count=var_17,
        error_message=-2602,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    data_collection_.seed_default_sources()


def test_44():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    var_7 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_8 = "&%HA`M"
    assert var_8 == "&%HA`M"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=var_7,
        source_type=var_8,
        status=(),
        error_message=var_8,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_10 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_10, data_collection_._PropertyHtmlParser)
    assert var_10.convert_charrefs is True
    assert var_10.scripting is False
    assert var_10.rawdata == ""
    assert var_10.lasttag == "???"
    assert var_10.interesting == re.compile("[&<]")
    assert var_10.cdata_elem is None
    assert var_10.lineno == 1
    assert var_10.offset == 0
    assert var_10.json_ld_blocks == []
    assert var_10.next_data_blocks == []
    assert var_10.html_records == []
    var_11 = "duplex"
    assert var_11 == "duplex"
    var_12 = var_10.handle_data(data=var_11)
    data_collection_.get_reliable_sources(manager=[], source_type=var_12)
    var_14 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_14, data_collection_._PropertyHtmlParser)
    assert var_14.convert_charrefs is True
    assert var_14.scripting is False
    assert var_14.rawdata == ""
    assert var_14.lasttag == "???"
    assert var_14.interesting == re.compile("[&<]")
    assert var_14.cdata_elem is None
    assert var_14.lineno == 1
    assert var_14.offset == 0
    assert var_14.json_ld_blocks == []
    assert var_14.next_data_blocks == []
    assert var_14.html_records == []
    var_15 = "duplex"
    assert var_15 == "duplex"
    var_14.handle_data(data=var_15)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_18 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_19 = data_collection_.deduplicate_property_records(new_records=var_18)
    var_21 = var_19[1]
    assert var_21 == 0
    data_collection_.seed_default_sources()
    var_23 = False
    assert var_23 is False
    var_24 = 1261.26
    assert var_24 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_25 = data_collection_.run_automated_collection(
        deduplicate=var_23, timeout=var_24
    )
    data_collection_.format_collection_report(result=var_25)
    data_collection_.run_automated_collection()


def test_45():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    data_collection_.fetch_raw_collected_data()


def test_46():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_3, data_collection_._PropertyHtmlParser)
    assert var_3.convert_charrefs is True
    assert var_3.scripting is False
    assert var_3.rawdata == ""
    assert var_3.lasttag == "???"
    assert var_3.interesting == re.compile("[&<]")
    assert var_3.cdata_elem is None
    assert var_3.lineno == 1
    assert var_3.offset == 0
    assert var_3.json_ld_blocks == []
    assert var_3.next_data_blocks == []
    assert var_3.html_records == []
    var_4 = "duplex"
    assert var_4 == "duplex"
    var_3.handle_data(data=var_4)
    var_6 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    data_collection_.seed_default_sources()
    var_11 = False
    assert var_11 is False
    var_12 = 1261.26
    assert var_12 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_13 = data_collection_.run_automated_collection(
        deduplicate=var_11, timeout=var_12
    )
    data_collection_.format_collection_report(result=var_13)
    var_15 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_16 = "&%HA`M"
    assert var_16 == "&%HA`M"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_15,
        source_type=var_16,
        status=(),
        error_message=var_16,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_18 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_18, data_collection_._PropertyHtmlParser)
    assert var_18.convert_charrefs is True
    assert var_18.scripting is False
    assert var_18.rawdata == ""
    assert var_18.lasttag == "???"
    assert var_18.interesting == re.compile("[&<]")
    assert var_18.cdata_elem is None
    assert var_18.lineno == 1
    assert var_18.offset == 0
    assert var_18.json_ld_blocks == []
    assert var_18.next_data_blocks == []
    assert var_18.html_records == []
    var_19 = "duplex"
    assert var_19 == "duplex"
    var_20 = var_18.handle_data(data=var_19)
    data_collection_.get_reliable_sources(manager=[], source_type=var_20)
    var_22 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_22, data_collection_._PropertyHtmlParser)
    assert var_22.convert_charrefs is True
    assert var_22.scripting is False
    assert var_22.rawdata == ""
    assert var_22.lasttag == "???"
    assert var_22.interesting == re.compile("[&<]")
    assert var_22.cdata_elem is None
    assert var_22.lineno == 1
    assert var_22.offset == 0
    assert var_22.json_ld_blocks == []
    assert var_22.next_data_blocks == []
    assert var_22.html_records == []
    var_23 = "duplex"
    assert var_23 == "duplex"
    var_22.handle_data(data=var_23)
    var_25 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_26 = data_collection_.deduplicate_property_records(new_records=var_25)
    var_28 = var_26[1]
    assert var_28 == 0
    data_collection_.fetch_raw_collected_data()
    var_30 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_31 = "&%HA`M"
    assert var_31 == "&%HA`M"
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_31,
        source_name=var_30,
        source_type=var_31,
        status=(),
        error_message=var_31,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_33 = data_collection_.extract_collected_property_prices
    var_34 = -1
    assert var_34 == -1
    var_35 = "6-;`M\nl+:hCpiv-5g6"
    assert var_35 == "6-;`M\nl+:hCpiv-5g6"
    var_36 = data_collection_.CollectionResult(
        sources_evaluated=var_33,
        sources_processed=var_33,
        sources_succeeded=var_32,
        sources_failed=var_30,
        total_extracted=var_33,
        duplicates_skipped=var_33,
        new_records_collected=var_31,
        records_persisted=var_34,
        target_csv_path=None,
        collected_at=var_35,
    )
    assert isinstance(var_36, data_collection_.CollectionResult)
    assert var_36.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_36.sources_failed == []
    assert var_36.new_records_collected == "&%HA`M"
    assert var_36.records_persisted == -1
    assert var_36.target_csv_path is None
    assert var_36.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_36.source_statuses == []
    assert var_36.collected_records == []
    var_36.__eq__(other=var_35)
    var_38 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_39 = data_collection_.deduplicate_property_records(new_records=var_38)
    var_41 = var_39[1]
    assert var_41 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_44 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_45 = "&%HA`M"
    assert var_45 == "&%HA`M"
    var_46 = data_collection_.SourceCollectionStatus(
        source_id=var_45,
        source_name=var_44,
        source_type=var_45,
        status=(),
        error_message=var_45,
    )
    assert var_46 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_47 = True
    assert var_47 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_47)
    var_49 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_50 = data_collection_.deduplicate_property_records(new_records=var_49)
    var_52 = var_50[1]
    assert var_52 == 0
    var_53 = data_collection_.seed_default_sources()
    var_54 = "cX[tA\n"
    assert var_54 == "cX[tA\n"
    var_55 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_55
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_56 = data_collection_.SourceCollectionStatus(
        source_id=var_54,
        source_name={"organization": "script", "status": 4279},
        source_type=var_55,
        status=False,
    )
    assert var_56 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_56.__eq__(other=var_53)
    var_58 = -108
    assert var_58 == -108
    var_59 = -546
    assert var_59 == -546
    var_60 = data_collection_.CollectionResult(
        sources_evaluated=set(),
        sources_processed=var_58,
        sources_succeeded=var_33,
        sources_failed={True, True},
        total_extracted=var_59,
        duplicates_skipped=var_7,
        new_records_collected={"zero": -717.34, "0": 360.09},
        records_persisted=var_52,
        target_csv_path=var_33,
        collected_at=var_23,
    )
    assert isinstance(var_60, data_collection_.CollectionResult)
    assert var_60.sources_evaluated == set()
    assert var_60.sources_processed == -108
    assert var_60.sources_failed == {True}
    assert var_60.total_extracted == -546
    assert var_60.duplicates_skipped == ([], 0)
    assert var_60.new_records_collected == {"zero": -717.34, "0": 360.09}
    assert var_60.records_persisted == 0
    assert var_60.collected_at == "duplex"
    assert var_60.source_statuses == []
    assert var_60.collected_records == []


def test_47():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = "&%HA`M"
    assert var_6 == "&%HA`M"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_5,
        source_type=var_6,
        status=(),
        error_message=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    data_collection_.seed_default_sources()
    var_13 = "'. Valid options: "
    assert var_13 == "'. Valid options: "
    var_14 = "<V"
    assert var_14 == "<V"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name=None,
        source_type="R",
        status=var_14,
        new_count=var_11,
        error_message=-2602,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_16 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_17 = "&%HA`M"
    assert var_17 == "&%HA`M"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_16,
        source_type=var_17,
        status=(),
        error_message=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_19 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_19, data_collection_._PropertyHtmlParser)
    assert var_19.convert_charrefs is True
    assert var_19.scripting is False
    assert var_19.rawdata == ""
    assert var_19.lasttag == "???"
    assert var_19.interesting == re.compile("[&<]")
    assert var_19.cdata_elem is None
    assert var_19.lineno == 1
    assert var_19.offset == 0
    assert var_19.json_ld_blocks == []
    assert var_19.next_data_blocks == []
    assert var_19.html_records == []
    var_20 = "duplex"
    assert var_20 == "duplex"
    var_21 = var_19.handle_data(data=var_20)
    data_collection_.get_reliable_sources(manager=[], source_type=var_21)
    var_23 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_24 = data_collection_.deduplicate_property_records(new_records=var_23)
    var_26 = var_24[1]
    assert var_26 == 0
    data_collection_.seed_default_sources()
    var_28 = False
    assert var_28 is False
    var_29 = 1261.26
    assert var_29 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_30 = data_collection_.run_automated_collection(
        deduplicate=var_28, timeout=var_29
    )
    data_collection_.format_collection_report(result=var_30)
    var_19.handle_data(data=var_28)


def test_48():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = "'. Valid options: "
    assert var_5 == "'. Valid options: "
    var_6 = "<V"
    assert var_6 == "<V"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=None,
        source_type="R",
        status=var_6,
        new_count=var_3,
        error_message=-2602,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_12 = True
    assert var_12 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_12)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_15 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_15, data_collection_._PropertyHtmlParser)
    assert var_15.convert_charrefs is True
    assert var_15.scripting is False
    assert var_15.rawdata == ""
    assert var_15.lasttag == "???"
    assert var_15.interesting == re.compile("[&<]")
    assert var_15.cdata_elem is None
    assert var_15.lineno == 1
    assert var_15.offset == 0
    assert var_15.json_ld_blocks == []
    assert var_15.next_data_blocks == []
    assert var_15.html_records == []
    var_16 = "duplex"
    assert var_16 == "duplex"
    var_15.handle_data(data=var_16)
    var_18 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_19 = data_collection_.deduplicate_property_records(new_records=var_18)
    var_21 = var_19[1]
    assert var_21 == 0
    data_collection_.seed_default_sources()
    var_23 = False
    assert var_23 is False
    var_24 = 1261.26
    assert var_24 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_25 = data_collection_.run_automated_collection(
        deduplicate=var_23, timeout=var_24
    )
    data_collection_.format_collection_report(result=var_25)
    var_27 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_28 = "&%HA`M"
    assert var_28 == "&%HA`M"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name=var_27,
        source_type=var_28,
        status=(),
        error_message=var_28,
    )
    assert var_29 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_30 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_30, data_collection_._PropertyHtmlParser)
    assert var_30.convert_charrefs is True
    assert var_30.scripting is False
    assert var_30.rawdata == ""
    assert var_30.lasttag == "???"
    assert var_30.interesting == re.compile("[&<]")
    assert var_30.cdata_elem is None
    assert var_30.lineno == 1
    assert var_30.offset == 0
    assert var_30.json_ld_blocks == []
    assert var_30.next_data_blocks == []
    assert var_30.html_records == []
    var_31 = "duplex"
    assert var_31 == "duplex"
    var_32 = var_30.handle_data(data=var_31)
    data_collection_.get_reliable_sources(manager=[], source_type=var_32)
    var_34 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_35 = data_collection_.deduplicate_property_records(new_records=var_34)
    var_37 = var_35[1]
    assert var_37 == 0
    data_collection_.seed_default_sources()
    data_collection_.generate_mock_collected_properties()


def test_49():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_5 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = "&%HA`M"
    assert var_6 == "&%HA`M"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_5,
        source_type=var_6,
        status=(),
        error_message=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = True
    assert var_8 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_8)
    var_10 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_11 = data_collection_.deduplicate_property_records(new_records=var_10)
    var_13 = var_11[1]
    assert var_13 == 0
    data_collection_.seed_default_sources()
    var_15 = data_collection_.collect_from_registered_sources
    var_7.__eq__(other=var_15)


def test_50():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_5 = data_collection_.deduplicate_property_records(new_records=var_4)
    var_7 = var_5[1]
    assert var_7 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_registered_sources(deduplicate={})
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = "&%HA`M"
    assert var_12 == "&%HA`M"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_11,
        source_type=var_12,
        status=(),
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_14 = True
    assert var_14 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_14)
    var_16 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_17 = "&%HA`M"
    assert var_17 == "&%HA`M"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_16,
        source_type=var_17,
        status=(),
        error_message=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_19 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_19, data_collection_._PropertyHtmlParser)
    assert var_19.convert_charrefs is True
    assert var_19.scripting is False
    assert var_19.rawdata == ""
    assert var_19.lasttag == "???"
    assert var_19.interesting == re.compile("[&<]")
    assert var_19.cdata_elem is None
    assert var_19.lineno == 1
    assert var_19.offset == 0
    assert var_19.json_ld_blocks == []
    assert var_19.next_data_blocks == []
    assert var_19.html_records == []
    var_20 = "duplex"
    assert var_20 == "duplex"
    var_21 = var_19.handle_data(data=var_20)
    data_collection_.get_reliable_sources(manager=[], source_type=var_21)
    var_23 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_24 = data_collection_.deduplicate_property_records(new_records=var_23)
    var_26 = var_24[1]
    assert var_26 == 0
    var_27 = data_collection_.seed_default_sources()
    var_28 = "cX[tA\n"
    assert var_28 == "cX[tA\n"
    var_29 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_29
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name={"organization": "script", "status": 4279},
        source_type=var_29,
        status=False,
    )
    assert var_30 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_30.__eq__(other=var_27)
    var_32 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_33 = "&%HA`M"
    assert var_33 == "&%HA`M"
    var_34 = data_collection_.SourceCollectionStatus(
        source_id=var_33,
        source_name=var_32,
        source_type=var_33,
        status=(),
        error_message=var_33,
    )
    assert var_34 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_35 = data_collection_.extract_collected_property_prices
    var_36 = -1
    assert var_36 == -1
    var_37 = "6-;`M\nl+:hCpiv-5g6"
    assert var_37 == "6-;`M\nl+:hCpiv-5g6"
    var_38 = data_collection_.CollectionResult(
        sources_evaluated=var_35,
        sources_processed=var_35,
        sources_succeeded=var_34,
        sources_failed=var_32,
        total_extracted=var_35,
        duplicates_skipped=var_35,
        new_records_collected=var_33,
        records_persisted=var_36,
        target_csv_path=None,
        collected_at=var_37,
    )
    assert isinstance(var_38, data_collection_.CollectionResult)
    assert var_38.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_38.sources_failed == []
    assert var_38.new_records_collected == "&%HA`M"
    assert var_38.records_persisted == -1
    assert var_38.target_csv_path is None
    assert var_38.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_38.source_statuses == []
    assert var_38.collected_records == []
    var_38.__eq__(other=var_37)
    var_40 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_41 = "&%HA`M"
    assert var_41 == "&%HA`M"
    var_42 = data_collection_.SourceCollectionStatus(
        source_id=var_41,
        source_name=var_40,
        source_type=var_41,
        status=(),
        error_message=var_41,
    )
    assert var_42 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_43 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_44 = data_collection_.deduplicate_property_records(new_records=var_43)
    var_46 = var_44[1]
    assert var_46 == 0
    data_collection_.seed_default_sources()
    var_48 = False
    assert var_48 is False
    var_49 = 1261.26
    assert var_49 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_50 = data_collection_.run_automated_collection(
        deduplicate=var_48, timeout=var_49
    )
    data_collection_.format_collection_report(result=var_50)
    var_52 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_52, data_collection_._PropertyHtmlParser)
    assert var_52.convert_charrefs is True
    assert var_52.scripting is False
    assert var_52.rawdata == ""
    assert var_52.lasttag == "???"
    assert var_52.interesting == re.compile("[&<]")
    assert var_52.cdata_elem is None
    assert var_52.lineno == 1
    assert var_52.offset == 0
    assert var_52.json_ld_blocks == []
    assert var_52.next_data_blocks == []
    assert var_52.html_records == []
    var_53 = "duplex"
    assert var_53 == "duplex"
    var_52.handle_data(data=var_53)
    var_13.__eq__(other=var_12)


def test_51():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = False
    assert var_5 is False
    var_6 = 1261.26
    assert var_6 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_7 = data_collection_.run_automated_collection(deduplicate=var_5, timeout=var_6)
    data_collection_.format_collection_report(result=var_7)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    var_13 = data_collection_.seed_default_sources()
    var_14 = "cX[tA\n"
    assert var_14 == "cX[tA\n"
    var_15 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_15
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name={"organization": "script", "status": 4279},
        source_type=var_15,
        status=False,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_16.__eq__(other=var_13)
    var_18 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_19 = data_collection_.deduplicate_property_records(new_records=var_18)
    var_21 = var_19[1]
    assert var_21 == 0
    data_collection_.seed_default_sources()
    var_23 = "'. Valid options: "
    assert var_23 == "'. Valid options: "
    var_24 = "<V"
    assert var_24 == "<V"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=None,
        source_type="R",
        status=var_24,
        new_count=var_21,
        error_message=-2602,
    )
    assert var_25 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_26 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_26, data_collection_._PropertyHtmlParser)
    assert var_26.convert_charrefs is True
    assert var_26.scripting is False
    assert var_26.rawdata == ""
    assert var_26.lasttag == "???"
    assert var_26.interesting == re.compile("[&<]")
    assert var_26.cdata_elem is None
    assert var_26.lineno == 1
    assert var_26.offset == 0
    assert var_26.json_ld_blocks == []
    assert var_26.next_data_blocks == []
    assert var_26.html_records == []
    var_27 = "duplex"
    assert var_27 == "duplex"
    var_26.handle_data(data=var_27)
    var_29 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_30 = data_collection_.deduplicate_property_records(new_records=var_29)
    var_32 = var_30[1]
    assert var_32 == 0
    data_collection_.fetch_raw_collected_data()
    var_34 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_35 = "&%HA`M"
    assert var_35 == "&%HA`M"
    var_36 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=var_34,
        source_type=var_35,
        status=(),
        error_message=var_35,
    )
    assert var_36 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_37 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_37, data_collection_._PropertyHtmlParser)
    assert var_37.convert_charrefs is True
    assert var_37.scripting is False
    assert var_37.rawdata == ""
    assert var_37.lasttag == "???"
    assert var_37.interesting == re.compile("[&<]")
    assert var_37.cdata_elem is None
    assert var_37.lineno == 1
    assert var_37.offset == 0
    assert var_37.json_ld_blocks == []
    assert var_37.next_data_blocks == []
    assert var_37.html_records == []
    var_38 = "duplex"
    assert var_38 == "duplex"
    var_39 = var_37.handle_data(data=var_38)
    data_collection_.get_reliable_sources(manager=[], source_type=var_39)
    var_41 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_42 = "&%HA`M"
    assert var_42 == "&%HA`M"
    var_43 = data_collection_.SourceCollectionStatus(
        source_id=var_42,
        source_name=var_41,
        source_type=var_42,
        status=(),
        error_message=var_42,
    )
    assert var_43 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_44 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_45 = data_collection_.deduplicate_property_records(new_records=var_44)
    var_47 = var_45[1]
    assert var_47 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_50 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_51 = "&%HA`M"
    assert var_51 == "&%HA`M"
    var_52 = data_collection_.SourceCollectionStatus(
        source_id=var_51,
        source_name=var_50,
        source_type=var_51,
        status=(),
        error_message=var_51,
    )
    assert var_52 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_53 = data_collection_.extract_collected_property_prices
    var_54 = -1
    assert var_54 == -1
    var_55 = "6-;`M\nl+:hCpiv-5g6"
    assert var_55 == "6-;`M\nl+:hCpiv-5g6"
    var_56 = data_collection_.CollectionResult(
        sources_evaluated=var_53,
        sources_processed=var_53,
        sources_succeeded=var_52,
        sources_failed=var_50,
        total_extracted=var_53,
        duplicates_skipped=var_53,
        new_records_collected=var_51,
        records_persisted=var_54,
        target_csv_path=None,
        collected_at=var_55,
    )
    assert isinstance(var_56, data_collection_.CollectionResult)
    assert var_56.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_56.sources_failed == []
    assert var_56.new_records_collected == "&%HA`M"
    assert var_56.records_persisted == -1
    assert var_56.target_csv_path is None
    assert var_56.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_56.source_statuses == []
    assert var_56.collected_records == []
    var_56.__eq__(other=var_55)
    var_58 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_58, data_collection_._PropertyHtmlParser)
    assert var_58.convert_charrefs is True
    assert var_58.scripting is False
    assert var_58.rawdata == ""
    assert var_58.lasttag == "???"
    assert var_58.interesting == re.compile("[&<]")
    assert var_58.cdata_elem is None
    assert var_58.lineno == 1
    assert var_58.offset == 0
    assert var_58.json_ld_blocks == []
    assert var_58.next_data_blocks == []
    assert var_58.html_records == []
    var_59 = "duplex"
    assert var_59 == "duplex"
    var_58.handle_data(data=var_59)
    var_61 = 1
    assert var_61 == 1
    var_62 = 3
    assert var_62 == 3
    var_63 = data_collection_.CollectionResult(
        sources_evaluated=var_61,
        sources_processed=var_53,
        sources_succeeded=var_54,
        sources_failed=var_12,
        total_extracted=var_61,
        duplicates_skipped=var_62,
        new_records_collected=var_62,
        records_persisted=None,
        target_csv_path=var_21,
        collected_at=var_53,
    )
    assert isinstance(var_63, data_collection_.CollectionResult)
    assert var_63.sources_evaluated == 1
    assert var_63.sources_succeeded == -1
    assert var_63.sources_failed == 0
    assert var_63.total_extracted == 1
    assert var_63.duplicates_skipped == 3
    assert var_63.new_records_collected == 3
    assert var_63.records_persisted is None
    assert var_63.target_csv_path == 0
    assert var_63.source_statuses == []
    assert var_63.collected_records == []


def test_52():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    data_collection_.fetch_raw_collected_data()
    data_collection_.seed_default_sources()


def test_53():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_4 = "&%HA`M"
    assert var_4 == "&%HA`M"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_3,
        source_type=var_4,
        status=(),
        error_message=var_4,
    )
    assert var_5 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6 = data_collection_.extract_collected_property_prices
    var_7 = -1
    assert var_7 == -1
    var_8 = "6-;`M\nl+:hCpiv-5g6"
    assert var_8 == "6-;`M\nl+:hCpiv-5g6"
    var_9 = data_collection_.CollectionResult(
        sources_evaluated=var_6,
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=var_3,
        total_extracted=var_6,
        duplicates_skipped=var_6,
        new_records_collected=var_4,
        records_persisted=var_7,
        target_csv_path=None,
        collected_at=var_8,
    )
    assert isinstance(var_9, data_collection_.CollectionResult)
    assert var_9.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_9.sources_failed == []
    assert var_9.new_records_collected == "&%HA`M"
    assert var_9.records_persisted == -1
    assert var_9.target_csv_path is None
    assert var_9.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_9.source_statuses == []
    assert var_9.collected_records == []
    var_9.__eq__(other=var_8)
    var_11 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = "&%HA`M"
    assert var_12 == "&%HA`M"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_11,
        source_type=var_12,
        status=(),
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_14 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_14, data_collection_._PropertyHtmlParser)
    assert var_14.convert_charrefs is True
    assert var_14.scripting is False
    assert var_14.rawdata == ""
    assert var_14.lasttag == "???"
    assert var_14.interesting == re.compile("[&<]")
    assert var_14.cdata_elem is None
    assert var_14.lineno == 1
    assert var_14.offset == 0
    assert var_14.json_ld_blocks == []
    assert var_14.next_data_blocks == []
    assert var_14.html_records == []
    var_15 = "duplex"
    assert var_15 == "duplex"
    var_16 = var_14.handle_data(data=var_15)
    data_collection_.get_reliable_sources(manager=[], source_type=var_16)
    var_18 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_18, data_collection_._PropertyHtmlParser)
    assert var_18.convert_charrefs is True
    assert var_18.scripting is False
    assert var_18.rawdata == ""
    assert var_18.lasttag == "???"
    assert var_18.interesting == re.compile("[&<]")
    assert var_18.cdata_elem is None
    assert var_18.lineno == 1
    assert var_18.offset == 0
    assert var_18.json_ld_blocks == []
    assert var_18.next_data_blocks == []
    assert var_18.html_records == []
    var_19 = "duplex"
    assert var_19 == "duplex"
    var_18.handle_data(data=var_19)
    var_21 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    data_collection_.fetch_raw_collected_data()
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_27 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_28 = "&%HA`M"
    assert var_28 == "&%HA`M"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name=var_27,
        source_type=var_28,
        status=(),
        error_message=var_28,
    )
    assert var_29 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_30 = True
    assert var_30 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_30)
    var_32 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_33 = data_collection_.deduplicate_property_records(new_records=var_32)
    var_35 = var_33[1]
    assert var_35 == 0
    data_collection_.seed_default_sources()
    var_37 = False
    assert var_37 is False
    var_38 = 1261.26
    assert var_38 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_39 = data_collection_.run_automated_collection(
        deduplicate=var_37, timeout=var_38
    )
    data_collection_.format_collection_report(result=var_39)
    data_collection_.generate_mock_collected_properties()


def test_54():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = "'. Valid options: "
    assert var_5 == "'. Valid options: "
    var_6 = "<V"
    assert var_6 == "<V"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=None,
        source_type="R",
        status=var_6,
        new_count=var_3,
        error_message=-2602,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = "&%HA`M"
    assert var_9 == "&%HA`M"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_8,
        source_type=var_9,
        status=(),
        error_message=var_9,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_11 = data_collection_.extract_collected_property_prices
    var_12 = -1
    assert var_12 == -1
    var_13 = "6-;`M\nl+:hCpiv-5g6"
    assert var_13 == "6-;`M\nl+:hCpiv-5g6"
    var_14 = data_collection_.CollectionResult(
        sources_evaluated=var_11,
        sources_processed=var_11,
        sources_succeeded=var_10,
        sources_failed=var_8,
        total_extracted=var_11,
        duplicates_skipped=var_11,
        new_records_collected=var_9,
        records_persisted=var_12,
        target_csv_path=None,
        collected_at=var_13,
    )
    assert isinstance(var_14, data_collection_.CollectionResult)
    assert var_14.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_14.sources_failed == []
    assert var_14.new_records_collected == "&%HA`M"
    assert var_14.records_persisted == -1
    assert var_14.target_csv_path is None
    assert var_14.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_14.source_statuses == []
    assert var_14.collected_records == []
    var_14.__eq__(other=var_13)
    data_collection_.seed_default_sources(data_dir=None)


def test_55():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "store_const &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past. &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_1
        == "store_const &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past. &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_0.handle_data(data=var_1)


def test_56():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_3, data_collection_._PropertyHtmlParser)
    assert var_3.convert_charrefs is True
    assert var_3.scripting is False
    assert var_3.rawdata == ""
    assert var_3.lasttag == "???"
    assert var_3.interesting == re.compile("[&<]")
    assert var_3.cdata_elem is None
    assert var_3.lineno == 1
    assert var_3.offset == 0
    assert var_3.json_ld_blocks == []
    assert var_3.next_data_blocks == []
    assert var_3.html_records == []
    var_4 = "duplex"
    assert var_4 == "duplex"
    var_3.handle_data(data=var_4)
    var_6 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    data_collection_.fetch_raw_collected_data()
    var_11 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_12 = data_collection_.deduplicate_property_records(new_records=var_11)
    var_14 = var_12[1]
    assert var_14 == 0
    var_15 = data_collection_.seed_default_sources()
    var_16 = "cX[tA\n"
    assert var_16 == "cX[tA\n"
    var_17 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_17
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name={"organization": "script", "status": 4279},
        source_type=var_17,
        status=False,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_18.__eq__(other=var_15)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_21 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_21, data_collection_._PropertyHtmlParser)
    assert var_21.convert_charrefs is True
    assert var_21.scripting is False
    assert var_21.rawdata == ""
    assert var_21.lasttag == "???"
    assert var_21.interesting == re.compile("[&<]")
    assert var_21.cdata_elem is None
    assert var_21.lineno == 1
    assert var_21.offset == 0
    assert var_21.json_ld_blocks == []
    assert var_21.next_data_blocks == []
    assert var_21.html_records == []
    var_22 = "duplex"
    assert var_22 == "duplex"
    var_21.handle_data(data=var_22)
    var_24 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_25 = data_collection_.deduplicate_property_records(new_records=var_24)
    var_27 = var_25[1]
    assert var_27 == 0
    data_collection_.fetch_raw_collected_data()
    data_collection_.seed_default_sources()
    var_30 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_31 = data_collection_.deduplicate_property_records(new_records=var_30)
    var_33 = var_31[1]
    assert var_33 == 0
    data_collection_.seed_default_sources()
    var_35 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_35, data_collection_._PropertyHtmlParser)
    assert var_35.convert_charrefs is True
    assert var_35.scripting is False
    assert var_35.rawdata == ""
    assert var_35.lasttag == "???"
    assert var_35.interesting == re.compile("[&<]")
    assert var_35.cdata_elem is None
    assert var_35.lineno == 1
    assert var_35.offset == 0
    assert var_35.json_ld_blocks == []
    assert var_35.next_data_blocks == []
    assert var_35.html_records == []


def test_57():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = "'. Valid options: "
    assert var_5 == "'. Valid options: "
    var_6 = "<V"
    assert var_6 == "<V"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=None,
        source_type="R",
        status=var_6,
        new_count=var_3,
        error_message=-2602,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = "&%HA`M"
    assert var_9 == "&%HA`M"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_8,
        source_type=var_9,
        status=(),
        error_message=var_9,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_11 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_11, data_collection_._PropertyHtmlParser)
    assert var_11.convert_charrefs is True
    assert var_11.scripting is False
    assert var_11.rawdata == ""
    assert var_11.lasttag == "???"
    assert var_11.interesting == re.compile("[&<]")
    assert var_11.cdata_elem is None
    assert var_11.lineno == 1
    assert var_11.offset == 0
    assert var_11.json_ld_blocks == []
    assert var_11.next_data_blocks == []
    assert var_11.html_records == []
    var_12 = "store_const &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past. &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_12
        == "store_const &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past. &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_11.handle_data(data=var_12)
    var_14 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_15 = data_collection_.deduplicate_property_records(new_records=var_14)
    var_17 = var_15[1]
    assert var_17 == 0
    var_18 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_18, data_collection_._PropertyHtmlParser)
    assert var_18.convert_charrefs is True
    assert var_18.scripting is False
    assert var_18.rawdata == ""
    assert var_18.lasttag == "???"
    assert var_18.interesting == re.compile("[&<]")
    assert var_18.cdata_elem is None
    assert var_18.lineno == 1
    assert var_18.offset == 0
    assert var_18.json_ld_blocks == []
    assert var_18.next_data_blocks == []
    assert var_18.html_records == []
    var_19 = "duplex"
    assert var_19 == "duplex"
    var_18.handle_data(data=var_19)
    var_21 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    data_collection_.fetch_raw_collected_data()
    var_26 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_27 = "&%HA`M"
    assert var_27 == "&%HA`M"
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_27,
        source_name=var_26,
        source_type=var_27,
        status=(),
        error_message=var_27,
    )
    assert var_28 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_29 = data_collection_.extract_collected_property_prices
    var_30 = -1
    assert var_30 == -1
    var_31 = "6-;`M\nl+:hCpiv-5g6"
    assert var_31 == "6-;`M\nl+:hCpiv-5g6"
    var_32 = data_collection_.CollectionResult(
        sources_evaluated=var_29,
        sources_processed=var_29,
        sources_succeeded=var_28,
        sources_failed=var_26,
        total_extracted=var_29,
        duplicates_skipped=var_29,
        new_records_collected=var_27,
        records_persisted=var_30,
        target_csv_path=None,
        collected_at=var_31,
    )
    assert isinstance(var_32, data_collection_.CollectionResult)
    assert var_32.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_32.sources_failed == []
    assert var_32.new_records_collected == "&%HA`M"
    assert var_32.records_persisted == -1
    assert var_32.target_csv_path is None
    assert var_32.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_32.source_statuses == []
    assert var_32.collected_records == []
    var_32.__eq__(other=var_31)
    var_34 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_35 = data_collection_.deduplicate_property_records(new_records=var_34)
    var_37 = var_35[1]
    assert var_37 == 0
    data_collection_.seed_default_sources()
    var_39 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_39, data_collection_._PropertyHtmlParser)
    assert var_39.convert_charrefs is True
    assert var_39.scripting is False
    assert var_39.rawdata == ""
    assert var_39.lasttag == "???"
    assert var_39.interesting == re.compile("[&<]")
    assert var_39.cdata_elem is None
    assert var_39.lineno == 1
    assert var_39.offset == 0
    assert var_39.json_ld_blocks == []
    assert var_39.next_data_blocks == []
    assert var_39.html_records == []
    var_40 = "duplex"
    assert var_40 == "duplex"
    var_39.handle_data(data=var_40)
    var_42 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_43 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_44 = "&%HA`M"
    assert var_44 == "&%HA`M"
    var_45 = data_collection_.SourceCollectionStatus(
        source_id=var_44,
        source_name=var_43,
        source_type=var_44,
        status=(),
        error_message=var_44,
    )
    assert var_45 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_46 = True
    assert var_46 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_46)
    var_48 = data_collection_.deduplicate_property_records(new_records=var_42)
    var_50 = var_48[1]
    assert var_50 == 0


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = True
    assert var_4 is True
    var_5 = lambda *args, **kwargs: -1
    data_collection_.run_automated_collection(
        source_type=complex(-1984.595027, -465.18832),
        persist_to_properties_csv=var_4,
        target_csv_path=False,
        fetch_fn=var_5,
    )


@pytest.mark.xfail(strict=True)
def test_59():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_2 = var_0.handle_data(data=var_1)
    data_collection_.collect_from_csv_source(source=var_2)


@pytest.mark.xfail(strict=True)
def test_60():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = True
    assert var_3 is True
    data_collection_.extract_collected_property_prices(persist=var_3)


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    var_7 = data_collection_.extract_collected_property_locations
    data_collection_.collect_records_from_source(source=var_7)


@pytest.mark.xfail(strict=True)
def test_62():
    data_collection_.deduplicate_property_records(
        new_records={
            "sources_evaluated": -444,
            "Failure ID or source identifier cannot be blank.": False,
            "\n    Identify and extract property prices across a list of collected property dictionaries,\n    storing extracted prices on each matching record and recording missing/invalid prices.\n    ": 561.68,
        },
        existing_records=5,
    )


@pytest.mark.xfail(strict=True)
def test_63():
    var_0 = bool
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.format_collection_report(result=var_0)


@pytest.mark.xfail(strict=True)
def test_64():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.extract_collected_property_locations()


@pytest.mark.xfail(strict=True)
def test_65():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_registered_sources(deduplicate={})
    data_collection_.deduplicate_property_records(
        new_records="sN*S)5WtZfWL]N42",
        existing_records="Unique source name.,' was not found.",
    )


def test_66():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = "WC"
    assert var_4 == "WC"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name={True},
        source_type=True,
        status=var_4,
        extracted_count=(),
        new_count=var_3,
    )
    assert var_5 == SourceCollectionStatus(
        source_id=0,
        source_name={True},
        source_type=True,
        status="WC",
        extracted_count=(),
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5.__eq__(other=set())


def test_67():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_6, data_collection_._PropertyHtmlParser)
    assert var_6.convert_charrefs is True
    assert var_6.scripting is False
    assert var_6.rawdata == ""
    assert var_6.lasttag == "???"
    assert var_6.interesting == re.compile("[&<]")
    assert var_6.cdata_elem is None
    assert var_6.lineno == 1
    assert var_6.offset == 0
    assert var_6.json_ld_blocks == []
    assert var_6.next_data_blocks == []
    assert var_6.html_records == []
    var_7 = "duplex"
    assert var_7 == "duplex"
    var_6.handle_data(data=var_7)
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6.handle_starttag(tag=var_10, attrs=var_9)


@pytest.mark.xfail(strict=True)
def test_68():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_7 = "&%HA`M"
    assert var_7 == "&%HA`M"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=var_6,
        source_type=var_7,
        status=(),
        error_message=var_7,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    var_13 = "@}V<&%\x0ce_HlZC5K:J)C"
    assert var_13 == "@}V<&%\x0ce_HlZC5K:J)C"
    data_collection_.DataSource(name=var_7, source_type=var_5, location=var_13)


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_4, data_collection_._PropertyHtmlParser)
    assert var_4.convert_charrefs is True
    assert var_4.scripting is False
    assert var_4.rawdata == ""
    assert var_4.lasttag == "???"
    assert var_4.interesting == re.compile("[&<]")
    assert var_4.cdata_elem is None
    assert var_4.lineno == 1
    assert var_4.offset == 0
    assert var_4.json_ld_blocks == []
    assert var_4.next_data_blocks == []
    assert var_4.html_records == []
    var_5 = "ZW"
    assert var_5 == "ZW"
    var_4.handle_starttag(tag=var_5, attrs=complex(472.07, -956.4))


@pytest.mark.xfail(strict=True)
def test_70():
    data_collection_.extract_collected_property_locations(
        include_component_columns=None
    )


@pytest.mark.xfail(strict=True)
def test_71():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_13 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_14 = "&%HA`M"
    assert var_14 == "&%HA`M"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_13,
        source_type=var_14,
        status=(),
        error_message=var_14,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_16 = True
    assert var_16 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_16)
    var_18 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_19 = data_collection_.deduplicate_property_records(new_records=var_18)
    var_21 = var_19[1]
    assert var_21 == 0
    data_collection_.seed_default_sources()
    var_23 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_23, data_collection_._PropertyHtmlParser)
    assert var_23.convert_charrefs is True
    assert var_23.scripting is False
    assert var_23.rawdata == ""
    assert var_23.lasttag == "???"
    assert var_23.interesting == re.compile("[&<]")
    assert var_23.cdata_elem is None
    assert var_23.lineno == 1
    assert var_23.offset == 0
    assert var_23.json_ld_blocks == []
    assert var_23.next_data_blocks == []
    assert var_23.html_records == []
    var_24 = "duplex"
    assert var_24 == "duplex"
    var_23.handle_data(data=var_24)
    var_26 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_27 = data_collection_.deduplicate_property_records(new_records=var_26)
    var_29 = var_27[1]
    assert var_29 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_31 = data_collection_.extract_collected_property_locations
    data_collection_.import_csv_properties(file_path=b"\xa8\xe5\x8ar", persist=var_31)


@pytest.mark.xfail(strict=True)
def test_72():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_7 = "&%HA`M"
    assert var_7 == "&%HA`M"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=var_6,
        source_type=var_7,
        status=(),
        error_message=var_7,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_9 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_9, data_collection_._PropertyHtmlParser)
    assert var_9.convert_charrefs is True
    assert var_9.scripting is False
    assert var_9.rawdata == ""
    assert var_9.lasttag == "???"
    assert var_9.interesting == re.compile("[&<]")
    assert var_9.cdata_elem is None
    assert var_9.lineno == 1
    assert var_9.offset == 0
    assert var_9.json_ld_blocks == []
    assert var_9.next_data_blocks == []
    assert var_9.html_records == []
    var_10 = "duplex"
    assert var_10 == "duplex"
    var_9.handle_data(data=var_10)
    var_12 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    var_16 = data_collection_.seed_default_sources()
    var_17 = "cX[tA\n"
    assert var_17 == "cX[tA\n"
    var_18 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_18
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name={"organization": "script", "status": 4279},
        source_type=var_18,
        status=False,
    )
    assert var_19 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_19.__eq__(other=var_16)
    var_21 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    var_25 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_26 = data_collection_.deduplicate_property_records(new_records=var_25)
    var_28 = var_26[1]
    assert var_28 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_registered_sources(deduplicate={})
    data_collection_.extract_collected_property_prices(target_csv_path=None)


@pytest.mark.xfail(strict=True)
def test_73():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_8 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = "&%HA`M"
    assert var_9 == "&%HA`M"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_8,
        source_type=var_9,
        status=(),
        error_message=var_9,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_11 = True
    assert var_11 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_11)
    var_13 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_14 = data_collection_.deduplicate_property_records(new_records=var_13)
    var_16 = var_14[1]
    assert var_16 == 0
    var_17 = data_collection_.seed_default_sources()
    var_18 = "cX[tA\n"
    assert var_18 == "cX[tA\n"
    var_19 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_19
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name={"organization": "script", "status": 4279},
        source_type=var_19,
        status=False,
    )
    assert var_20 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_20.__eq__(other=var_17)
    data_collection_.format_collection_report(result=var_19)


@pytest.mark.xfail(strict=True)
def test_74():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_2 = var_1[0]
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = "&%HA`M"
    assert var_6 == "&%HA`M"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_5,
        source_type=var_6,
        status=(),
        error_message=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_13 = data_collection_.extract_collected_property_prices
    data_collection_.import_csv_properties(
        file_path=var_2, target_csv_path=var_13, persist=var_1
    )


def test_75():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_5, data_collection_._PropertyHtmlParser)
    assert var_5.convert_charrefs is True
    assert var_5.scripting is False
    assert var_5.rawdata == ""
    assert var_5.lasttag == "???"
    assert var_5.interesting == re.compile("[&<]")
    assert var_5.cdata_elem is None
    assert var_5.lineno == 1
    assert var_5.offset == 0
    assert var_5.json_ld_blocks == []
    assert var_5.next_data_blocks == []
    assert var_5.html_records == []
    var_6 = "(qvr&%ha`m&%ha`mFilter history by activity type (default: all)."
    assert var_6 == "(qvr&%ha`m&%ha`mFilter history by activity type (default: all)."
    var_5.handle_data(data=var_6)


def test_76():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_6, data_collection_._PropertyHtmlParser)
    assert var_6.convert_charrefs is True
    assert var_6.scripting is False
    assert var_6.rawdata == ""
    assert var_6.lasttag == "???"
    assert var_6.interesting == re.compile("[&<]")
    assert var_6.cdata_elem is None
    assert var_6.lineno == 1
    assert var_6.offset == 0
    assert var_6.json_ld_blocks == []
    assert var_6.next_data_blocks == []
    assert var_6.html_records == []
    var_7 = "duplex"
    assert var_7 == "duplex"
    var_6.handle_data(data=var_7)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0


@pytest.mark.xfail(strict=True)
def test_77():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    data_collection_.seed_default_sources()
    var_11 = True
    assert var_11 is True
    data_collection_.import_csv_properties(
        file_path=48.06, target_csv_path=var_2, persist=var_11
    )


@pytest.mark.xfail(strict=True)
def test_78():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    data_collection_.collect_from_csv_source(source=b"g~N\x0e\xc2\xd5")


@pytest.mark.xfail(strict=True)
def test_79():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    var_12 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_13 = "&%HA`M"
    assert var_13 == "&%HA`M"
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name=var_12,
        source_type=var_13,
        status=(),
        error_message=var_13,
    )
    assert var_14 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_15 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_15, data_collection_._PropertyHtmlParser)
    assert var_15.convert_charrefs is True
    assert var_15.scripting is False
    assert var_15.rawdata == ""
    assert var_15.lasttag == "???"
    assert var_15.interesting == re.compile("[&<]")
    assert var_15.cdata_elem is None
    assert var_15.lineno == 1
    assert var_15.offset == 0
    assert var_15.json_ld_blocks == []
    assert var_15.next_data_blocks == []
    assert var_15.html_records == []
    var_16 = "(qvr.script"
    assert var_16 == "(qvr.script"
    var_15.handle_starttag(tag=var_16, attrs="csv_feed")


@pytest.mark.xfail(strict=True)
def test_80():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_5 = data_collection_.deduplicate_property_records(new_records=var_4)
    var_7 = var_5[1]
    assert var_7 == 0
    var_8 = data_collection_.seed_default_sources()
    var_9 = "cX[tA\n"
    assert var_9 == "cX[tA\n"
    var_10 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_10
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name={"organization": "script", "status": 4279},
        source_type=var_10,
        status=False,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11.__eq__(other=var_8)
    var_13 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_14 = "&%HA`M"
    assert var_14 == "&%HA`M"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_13,
        source_type=var_14,
        status=(),
        error_message=var_14,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_16 = data_collection_.extract_collected_property_prices
    var_17 = -1
    assert var_17 == -1
    var_18 = "6-;`M\nl+:hCpiv-5g6"
    assert var_18 == "6-;`M\nl+:hCpiv-5g6"
    var_19 = data_collection_.CollectionResult(
        sources_evaluated=var_16,
        sources_processed=var_16,
        sources_succeeded=var_15,
        sources_failed=var_13,
        total_extracted=var_16,
        duplicates_skipped=var_16,
        new_records_collected=var_14,
        records_persisted=var_17,
        target_csv_path=None,
        collected_at=var_18,
    )
    assert isinstance(var_19, data_collection_.CollectionResult)
    assert var_19.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_19.sources_failed == []
    assert var_19.new_records_collected == "&%HA`M"
    assert var_19.records_persisted == -1
    assert var_19.target_csv_path is None
    assert var_19.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_19.source_statuses == []
    assert var_19.collected_records == []
    var_19.__eq__(other=var_18)
    var_21 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_21, data_collection_._PropertyHtmlParser)
    assert var_21.convert_charrefs is True
    assert var_21.scripting is False
    assert var_21.rawdata == ""
    assert var_21.lasttag == "???"
    assert var_21.interesting == re.compile("[&<]")
    assert var_21.cdata_elem is None
    assert var_21.lineno == 1
    assert var_21.offset == 0
    assert var_21.json_ld_blocks == []
    assert var_21.next_data_blocks == []
    assert var_21.html_records == []
    var_22 = "duplex"
    assert var_22 == "duplex"
    var_21.handle_data(data=var_22)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_25 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_26 = "&%HA`M"
    assert var_26 == "&%HA`M"
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_26,
        source_name=var_25,
        source_type=var_26,
        status=(),
        error_message=var_26,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_28 = True
    assert var_28 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_28)
    data_collection_.extract_collected_property_locations(
        target_csv_path={}, persist=5786, include_component_columns=2
    )


@pytest.mark.xfail(strict=True)
def test_81():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_4 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_5 = "&%HA`M"
    assert var_5 == "&%HA`M"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=var_4,
        source_type=var_5,
        status=(),
        error_message=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_7 = True
    assert var_7 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_7)
    var_9 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_9, data_collection_._PropertyHtmlParser)
    assert var_9.convert_charrefs is True
    assert var_9.scripting is False
    assert var_9.rawdata == ""
    assert var_9.lasttag == "???"
    assert var_9.interesting == re.compile("[&<]")
    assert var_9.cdata_elem is None
    assert var_9.lineno == 1
    assert var_9.offset == 0
    assert var_9.json_ld_blocks == []
    assert var_9.next_data_blocks == []
    assert var_9.html_records == []
    var_10 = "duplex"
    assert var_10 == "duplex"
    var_9.handle_data(data=var_10)
    var_12 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    var_16 = data_collection_.seed_default_sources()
    var_17 = "cX[tA\n"
    assert var_17 == "cX[tA\n"
    var_18 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_18
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name={"organization": "script", "status": 4279},
        source_type=var_18,
        status=False,
    )
    assert var_19 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_19.__eq__(other=var_16)
    data_collection_.import_csv_properties(file_path=())


@pytest.mark.xfail(strict=True)
def test_82():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    var_5 = data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_6, data_collection_._PropertyHtmlParser)
    assert var_6.convert_charrefs is True
    assert var_6.scripting is False
    assert var_6.rawdata == ""
    assert var_6.lasttag == "???"
    assert var_6.interesting == re.compile("[&<]")
    assert var_6.cdata_elem is None
    assert var_6.lineno == 1
    assert var_6.offset == 0
    assert var_6.json_ld_blocks == []
    assert var_6.next_data_blocks == []
    assert var_6.html_records == []
    var_6.handle_endtag(tag=var_5)


@pytest.mark.xfail(strict=True)
def test_83():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_1, data_collection_._PropertyHtmlParser)
    assert var_1.convert_charrefs is True
    assert var_1.scripting is False
    assert var_1.rawdata == ""
    assert var_1.lasttag == "???"
    assert var_1.interesting == re.compile("[&<]")
    assert var_1.cdata_elem is None
    assert var_1.lineno == 1
    assert var_1.offset == 0
    assert var_1.json_ld_blocks == []
    assert var_1.next_data_blocks == []
    assert var_1.html_records == []
    var_2 = "duplex"
    assert var_2 == "duplex"
    var_1.handle_data(data=var_2)
    var_4 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_5 = data_collection_.deduplicate_property_records(new_records=var_4)
    var_7 = var_5[1]
    assert var_7 == 0
    var_8 = data_collection_.seed_default_sources()
    var_9 = "cX[tA\n"
    assert var_9 == "cX[tA\n"
    var_10 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_10
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name={"organization": "script", "status": 4279},
        source_type=var_10,
        status=False,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11.__eq__(other=var_8)
    var_13 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_14 = "&%HA`M"
    assert var_14 == "&%HA`M"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_13,
        source_type=var_14,
        status=(),
        error_message=var_14,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_16 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_17 = data_collection_.deduplicate_property_records(new_records=var_16)
    var_19 = var_17[1]
    assert var_19 == 0
    var_20 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_21 = data_collection_.deduplicate_property_records(new_records=var_20)
    var_23 = var_21[1]
    assert var_23 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_csv_source(source=var_4)


@pytest.mark.xfail(strict=True)
def test_84():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_6 = data_collection_.deduplicate_property_records(new_records=var_5)
    var_8 = var_6[1]
    assert var_8 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = "&%HA`M"
    assert var_12 == "&%HA`M"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_11,
        source_type=var_12,
        status=(),
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_14 = True
    assert var_14 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_14)
    data_collection_.collect_from_csv_source(source=var_5)


@pytest.mark.xfail(strict=True)
def test_85():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_7 = "&%HA`M"
    assert var_7 == "&%HA`M"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=var_6,
        source_type=var_7,
        status=(),
        error_message=var_7,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_9 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_9, data_collection_._PropertyHtmlParser)
    assert var_9.convert_charrefs is True
    assert var_9.scripting is False
    assert var_9.rawdata == ""
    assert var_9.lasttag == "???"
    assert var_9.interesting == re.compile("[&<]")
    assert var_9.cdata_elem is None
    assert var_9.lineno == 1
    assert var_9.offset == 0
    assert var_9.json_ld_blocks == []
    assert var_9.next_data_blocks == []
    assert var_9.html_records == []
    var_10 = "duplex"
    assert var_10 == "duplex"
    var_9.handle_data(data=var_10)
    var_12 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    data_collection_.seed_default_sources()
    var_17 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_18 = "&%HA`M"
    assert var_18 == "&%HA`M"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=var_17,
        source_type=var_18,
        status=(),
        error_message=var_18,
    )
    assert var_19 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_20 = data_collection_.extract_collected_property_prices
    var_21 = -1
    assert var_21 == -1
    var_22 = "6-;`M\nl+:hCpiv-5g6"
    assert var_22 == "6-;`M\nl+:hCpiv-5g6"
    var_23 = data_collection_.CollectionResult(
        sources_evaluated=var_20,
        sources_processed=var_20,
        sources_succeeded=var_19,
        sources_failed=var_17,
        total_extracted=var_20,
        duplicates_skipped=var_20,
        new_records_collected=var_18,
        records_persisted=var_21,
        target_csv_path=None,
        collected_at=var_22,
    )
    assert isinstance(var_23, data_collection_.CollectionResult)
    assert var_23.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_23.sources_failed == []
    assert var_23.new_records_collected == "&%HA`M"
    assert var_23.records_persisted == -1
    assert var_23.target_csv_path is None
    assert var_23.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_23.source_statuses == []
    assert var_23.collected_records == []
    var_23.__eq__(other=var_22)
    var_25 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_26 = data_collection_.deduplicate_property_records(new_records=var_25)
    var_28 = var_26[1]
    assert var_28 == 0
    var_29 = data_collection_.seed_default_sources()
    var_30 = "cX[tA\n"
    assert var_30 == "cX[tA\n"
    var_31 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_31
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_30,
        source_name={"organization": "script", "status": 4279},
        source_type=var_31,
        status=False,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_32.__eq__(other=var_29)
    data_collection_.extract_collected_property_prices()


@pytest.mark.xfail(strict=True)
def test_86():
    var_0 = -2675.15
    assert var_0 == pytest.approx(-2675.15, abs=0.01, rel=0.01)
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.get_reliable_sources(min_reliability=var_0)


@pytest.mark.xfail(strict=True)
def test_87():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_5, data_collection_._PropertyHtmlParser)
    assert var_5.convert_charrefs is True
    assert var_5.scripting is False
    assert var_5.rawdata == ""
    assert var_5.lasttag == "???"
    assert var_5.interesting == re.compile("[&<]")
    assert var_5.cdata_elem is None
    assert var_5.lineno == 1
    assert var_5.offset == 0
    assert var_5.json_ld_blocks == []
    assert var_5.next_data_blocks == []
    assert var_5.html_records == []
    var_6 = "duplex"
    assert var_6 == "duplex"
    var_5.handle_data(data=var_6)
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    data_collection_.extract_collected_property_specifications(
        source_csv_path=complex(-649.5, 3142.74194)
    )


@pytest.mark.xfail(strict=True)
def test_88():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    var_8 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = "&%HA`M"
    assert var_9 == "&%HA`M"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_8,
        source_type=var_9,
        status=(),
        error_message=var_9,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_11 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_11, data_collection_._PropertyHtmlParser)
    assert var_11.convert_charrefs is True
    assert var_11.scripting is False
    assert var_11.rawdata == ""
    assert var_11.lasttag == "???"
    assert var_11.interesting == re.compile("[&<]")
    assert var_11.cdata_elem is None
    assert var_11.lineno == 1
    assert var_11.offset == 0
    assert var_11.json_ld_blocks == []
    assert var_11.next_data_blocks == []
    assert var_11.html_records == []
    var_12 = "duplex"
    assert var_12 == "duplex"
    var_11.handle_data(data=var_12)
    data_collection_.run_automated_collection(
        source_type=var_6, target_csv_path=var_3, timeout=var_3
    )


def test_89():
    var_0 = "&%ha`m"
    assert var_0 == "&%ha`m"
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 0
    assert var_1 == 0
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=True,
        source_name=complex(1204.6877749, -401.0619994),
        source_type=108,
        status=var_0,
        extracted_count=None,
        new_count=var_1,
        duplicates_skipped=True,
    )
    assert var_2 == SourceCollectionStatus(
        source_id=True,
        source_name=(1204.6877749 - 401.0619994j),
        source_type=108,
        status="&%ha`m",
        extracted_count=None,
        new_count=0,
        duplicates_skipped=True,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = var_2.__eq__(other=var_2)
    assert var_3 is True


@pytest.mark.xfail(strict=True)
def test_90():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    data_collection_.seed_default_sources()
    var_6 = "'. Valid options: "
    assert var_6 == "'. Valid options: "
    var_7 = "<V"
    assert var_7 == "<V"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=None,
        source_type="R",
        status=var_7,
        new_count=var_4,
        error_message=-2602,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_12 = data_collection_.extract_collected_property_prices
    var_13 = -1
    assert var_13 == -1
    var_14 = "6-;`M\nl+:hCpiv-5g6"
    assert var_14 == "6-;`M\nl+:hCpiv-5g6"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_12,
        sources_succeeded=var_11,
        sources_failed=var_9,
        total_extracted=var_12,
        duplicates_skipped=var_12,
        new_records_collected=var_10,
        records_persisted=var_13,
        target_csv_path=None,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_15.sources_failed == []
    assert var_15.new_records_collected == "&%HA`M"
    assert var_15.records_persisted == -1
    assert var_15.target_csv_path is None
    assert var_15.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_15.__eq__(other=var_14)
    var_17 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_18 = data_collection_.deduplicate_property_records(new_records=var_17)
    var_20 = var_18[1]
    assert var_20 == 0
    var_21 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    var_25 = data_collection_.seed_default_sources()
    var_26 = "cX[tA\n"
    assert var_26 == "cX[tA\n"
    var_27 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_27
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_26,
        source_name={"organization": "script", "status": 4279},
        source_type=var_27,
        status=False,
    )
    assert var_28 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_28.__eq__(other=var_25)
    var_30 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_31 = "&%HA`M"
    assert var_31 == "&%HA`M"
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_31,
        source_name=var_30,
        source_type=var_31,
        status=(),
        error_message=var_31,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_33 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_33, data_collection_._PropertyHtmlParser)
    assert var_33.convert_charrefs is True
    assert var_33.scripting is False
    assert var_33.rawdata == ""
    assert var_33.lasttag == "???"
    assert var_33.interesting == re.compile("[&<]")
    assert var_33.cdata_elem is None
    assert var_33.lineno == 1
    assert var_33.offset == 0
    assert var_33.json_ld_blocks == []
    assert var_33.next_data_blocks == []
    assert var_33.html_records == []
    var_34 = "duplex"
    assert var_34 == "duplex"
    var_33.handle_data(data=var_34)
    data_collection_.fetch_raw_collected_data(
        csv_path=(True, "g!65@D/{Ps", True), manager=None
    )


@pytest.mark.xfail(strict=True)
def test_91():
    var_0 = 822.75
    assert var_0 == pytest.approx(822.75, abs=0.01, rel=0.01)
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.run_automated_collection(
        min_reliability=var_0,
        source_type=complex(3486.79, 628.573058),
        timeout="nP<<8[\x0b=*(",
    )


def test_92():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_3, data_collection_._PropertyHtmlParser)
    assert var_3.convert_charrefs is True
    assert var_3.scripting is False
    assert var_3.rawdata == ""
    assert var_3.lasttag == "???"
    assert var_3.interesting == re.compile("[&<]")
    assert var_3.cdata_elem is None
    assert var_3.lineno == 1
    assert var_3.offset == 0
    assert var_3.json_ld_blocks == []
    assert var_3.next_data_blocks == []
    assert var_3.html_records == []
    var_3.handle_data(data=var_1)


@pytest.mark.xfail(strict=True)
def test_93():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_5 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = "&%HA`M"
    assert var_6 == "&%HA`M"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_5,
        source_type=var_6,
        status=(),
        error_message=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = True
    assert var_8 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_8)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = "&%HA`M"
    assert var_12 == "&%HA`M"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_11,
        source_type=var_12,
        status=(),
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_14 = data_collection_.extract_collected_property_prices
    var_15 = -1
    assert var_15 == -1
    var_16 = "6-;`M\nl+:hCpiv-5g6"
    assert var_16 == "6-;`M\nl+:hCpiv-5g6"
    var_17 = data_collection_.CollectionResult(
        sources_evaluated=var_14,
        sources_processed=var_14,
        sources_succeeded=var_13,
        sources_failed=var_11,
        total_extracted=var_14,
        duplicates_skipped=var_14,
        new_records_collected=var_12,
        records_persisted=var_15,
        target_csv_path=None,
        collected_at=var_16,
    )
    assert isinstance(var_17, data_collection_.CollectionResult)
    assert var_17.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_17.sources_failed == []
    assert var_17.new_records_collected == "&%HA`M"
    assert var_17.records_persisted == -1
    assert var_17.target_csv_path is None
    assert var_17.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_17.source_statuses == []
    assert var_17.collected_records == []
    var_17.__eq__(other=var_16)
    data_collection_.extract_collected_property_specifications(source_csv_path=var_17)


@pytest.mark.xfail(strict=True)
def test_94():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    data_collection_.seed_default_sources()
    var_14 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_15 = "&%HA`M"
    assert var_15 == "&%HA`M"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=var_14,
        source_type=var_15,
        status=(),
        error_message=var_15,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_17 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_17, data_collection_._PropertyHtmlParser)
    assert var_17.convert_charrefs is True
    assert var_17.scripting is False
    assert var_17.rawdata == ""
    assert var_17.lasttag == "???"
    assert var_17.interesting == re.compile("[&<]")
    assert var_17.cdata_elem is None
    assert var_17.lineno == 1
    assert var_17.offset == 0
    assert var_17.json_ld_blocks == []
    assert var_17.next_data_blocks == []
    assert var_17.html_records == []
    var_18 = "duplex"
    assert var_18 == "duplex"
    var_19 = var_17.handle_data(data=var_18)
    data_collection_.get_reliable_sources(manager=[], source_type=var_19)
    var_21 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    data_collection_.seed_default_sources()
    var_26 = False
    assert var_26 is False
    var_27 = 1261.26
    assert var_27 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_28 = data_collection_.run_automated_collection(
        deduplicate=var_26, timeout=var_27
    )
    data_collection_.format_collection_report(result=var_28)
    var_30 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_30, data_collection_._PropertyHtmlParser)
    assert var_30.convert_charrefs is True
    assert var_30.scripting is False
    assert var_30.rawdata == ""
    assert var_30.lasttag == "???"
    assert var_30.interesting == re.compile("[&<]")
    assert var_30.cdata_elem is None
    assert var_30.lineno == 1
    assert var_30.offset == 0
    assert var_30.json_ld_blocks == []
    assert var_30.next_data_blocks == []
    assert var_30.html_records == []
    var_31 = "duplex"
    assert var_31 == "duplex"
    var_30.handle_data(data=var_31)
    var_33 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_34 = data_collection_.deduplicate_property_records(new_records=var_33)
    var_36 = var_34[1]
    assert var_36 == 0
    var_37 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_38 = data_collection_.deduplicate_property_records(new_records=var_37)
    var_40 = var_38[1]
    assert var_40 == 0
    data_collection_.seed_default_sources()
    var_42 = "'. Valid options: "
    assert var_42 == "'. Valid options: "
    var_43 = "<V"
    assert var_43 == "<V"
    var_44 = data_collection_.SourceCollectionStatus(
        source_id=var_42,
        source_name=None,
        source_type="R",
        status=var_43,
        new_count=var_40,
        error_message=-2602,
    )
    assert var_44 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_45 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_46 = "&%HA`M"
    assert var_46 == "&%HA`M"
    var_47 = data_collection_.SourceCollectionStatus(
        source_id=var_46,
        source_name=var_45,
        source_type=var_46,
        status=(),
        error_message=var_46,
    )
    assert var_47 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.run_automated_collection(manager=None, target_csv_path=var_30)


def test_95():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    var_10 = data_collection_.seed_default_sources()
    var_11 = False
    assert var_11 is False
    var_12 = 1261.26
    assert var_12 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_13 = data_collection_.run_automated_collection(
        deduplicate=var_11, timeout=var_12
    )
    data_collection_.format_collection_report(result=var_13)
    var_15 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_16 = "&%HA`M"
    assert var_16 == "&%HA`M"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_15,
        source_type=var_16,
        status=(),
        error_message=var_16,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_18 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_18, data_collection_._PropertyHtmlParser)
    assert var_18.convert_charrefs is True
    assert var_18.scripting is False
    assert var_18.rawdata == ""
    assert var_18.lasttag == "???"
    assert var_18.interesting == re.compile("[&<]")
    assert var_18.cdata_elem is None
    assert var_18.lineno == 1
    assert var_18.offset == 0
    assert var_18.json_ld_blocks == []
    assert var_18.next_data_blocks == []
    assert var_18.html_records == []
    var_19 = "duplex"
    assert var_19 == "duplex"
    var_20 = var_18.handle_data(data=var_19)
    data_collection_.get_reliable_sources(manager=[], source_type=var_20)
    var_22 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_23 = data_collection_.deduplicate_property_records(new_records=var_22)
    var_25 = var_23[1]
    assert var_25 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    with pytest.raises(InvalidCsvFileError):
        data_collection_.check_required_columns(fieldnames=var_10)


@pytest.mark.xfail(strict=True)
def test_96():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "day_of_month-' was not found.-(qvr"
    assert var_1 == "day_of_month-' was not found.-(qvr"
    data_collection_.urlopen(url=var_0)


def test_97():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    data_collection_.seed_default_sources()
    var_14 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_15 = "&%HA`M"
    assert var_15 == "&%HA`M"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=var_14,
        source_type=var_15,
        status=(),
        error_message=var_15,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_17 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_18 = data_collection_.deduplicate_property_records(new_records=var_17)
    var_20 = var_18[1]
    assert var_20 == 0
    var_21 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_22 = "&%HA`M"
    assert var_22 == "&%HA`M"
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_22,
        source_name=var_21,
        source_type=var_22,
        status=(),
        error_message=var_22,
    )
    assert var_23 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_24 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_24, data_collection_._PropertyHtmlParser)
    assert var_24.convert_charrefs is True
    assert var_24.scripting is False
    assert var_24.rawdata == ""
    assert var_24.lasttag == "???"
    assert var_24.interesting == re.compile("[&<]")
    assert var_24.cdata_elem is None
    assert var_24.lineno == 1
    assert var_24.offset == 0
    assert var_24.json_ld_blocks == []
    assert var_24.next_data_blocks == []
    assert var_24.html_records == []
    var_25 = "duplex"
    assert var_25 == "duplex"
    var_26 = var_24.handle_data(data=var_25)
    data_collection_.get_reliable_sources(manager=[], source_type=var_26)
    with pytest.raises(InvalidSourceDataError):
        data_collection_.DataSource.from_dict(data=True)


def test_98():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_1, data_collection_._PropertyHtmlParser)
    assert var_1.convert_charrefs is True
    assert var_1.scripting is False
    assert var_1.rawdata == ""
    assert var_1.lasttag == "???"
    assert var_1.interesting == re.compile("[&<]")
    assert var_1.cdata_elem is None
    assert var_1.lineno == 1
    assert var_1.offset == 0
    assert var_1.json_ld_blocks == []
    assert var_1.next_data_blocks == []
    assert var_1.html_records == []
    var_2 = "duplex"
    assert var_2 == "duplex"
    var_1.handle_data(data=var_2)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_5 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = "&%HA`M"
    assert var_6 == "&%HA`M"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_5,
        source_type=var_6,
        status=(),
        error_message=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = True
    assert var_8 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_8)
    var_10 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = "&%HA`M"
    assert var_11 == "&%HA`M"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=var_10,
        source_type=var_11,
        status=(),
        error_message=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_13 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_13, data_collection_._PropertyHtmlParser)
    assert var_13.convert_charrefs is True
    assert var_13.scripting is False
    assert var_13.rawdata == ""
    assert var_13.lasttag == "???"
    assert var_13.interesting == re.compile("[&<]")
    assert var_13.cdata_elem is None
    assert var_13.lineno == 1
    assert var_13.offset == 0
    assert var_13.json_ld_blocks == []
    assert var_13.next_data_blocks == []
    assert var_13.html_records == []
    var_14 = "duplex"
    assert var_14 == "duplex"
    var_15 = var_13.handle_data(data=var_14)
    data_collection_.get_reliable_sources(manager=[], source_type=var_15)
    var_17 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_18 = data_collection_.deduplicate_property_records(new_records=var_17)
    var_20 = var_18[1]
    assert var_20 == 0
    data_collection_.seed_default_sources()
    var_22 = "'. Valid options: "
    assert var_22 == "'. Valid options: "
    var_23 = "<V"
    assert var_23 == "<V"
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_22,
        source_name=None,
        source_type="R",
        status=var_23,
        new_count=var_20,
        error_message=-2602,
    )
    assert var_24 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )


@pytest.mark.xfail(strict=True)
def test_99():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = "&%HA`M"
    assert var_11 == "&%HA`M"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=var_10,
        source_type=var_11,
        status=(),
        error_message=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_13 = True
    assert var_13 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_13)
    var_15 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    data_collection_.seed_default_sources()
    var_20 = "'. Valid options: "
    assert var_20 == "'. Valid options: "
    var_21 = "<V"
    assert var_21 == "<V"
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=None,
        source_type="R",
        status=var_21,
        new_count=var_18,
        error_message=-2602,
    )
    assert var_22 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_23 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_23, data_collection_._PropertyHtmlParser)
    assert var_23.convert_charrefs is True
    assert var_23.scripting is False
    assert var_23.rawdata == ""
    assert var_23.lasttag == "???"
    assert var_23.interesting == re.compile("[&<]")
    assert var_23.cdata_elem is None
    assert var_23.lineno == 1
    assert var_23.offset == 0
    assert var_23.json_ld_blocks == []
    assert var_23.next_data_blocks == []
    assert var_23.html_records == []
    var_23.handle_starttag(tag=var_3, attrs=var_10)


@pytest.mark.xfail(strict=True)
def test_100():
    var_0 = data_collection_.DataSourceManager()
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "src.data_sources.DataSourceManager"
    )
    assert (
        f"{type(var_0.repository).__module__}.{type(var_0.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_0.get_source(identifier=var_0)


@pytest.mark.xfail(strict=True)
def test_101():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    data_collection_.seed_default_sources()
    var_14 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_15 = "&%HA`M"
    assert var_15 == "&%HA`M"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=var_14,
        source_type=var_15,
        status=(),
        error_message=var_15,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_17 = data_collection_.extract_collected_property_prices
    var_18 = -1
    assert var_18 == -1
    var_19 = "6-;`M\nl+:hCpiv-5g6"
    assert var_19 == "6-;`M\nl+:hCpiv-5g6"
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=var_17,
        sources_processed=var_17,
        sources_succeeded=var_16,
        sources_failed=var_14,
        total_extracted=var_17,
        duplicates_skipped=var_17,
        new_records_collected=var_15,
        records_persisted=var_18,
        target_csv_path=None,
        collected_at=var_19,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_20.sources_failed == []
    assert var_20.new_records_collected == "&%HA`M"
    assert var_20.records_persisted == -1
    assert var_20.target_csv_path is None
    assert var_20.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_20.source_statuses == []
    assert var_20.collected_records == []
    var_20.__eq__(other=var_19)
    var_22 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_23 = "&%HA`M"
    assert var_23 == "&%HA`M"
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=var_22,
        source_type=var_23,
        status=(),
        error_message=var_23,
    )
    assert var_24 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_25 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_26 = data_collection_.deduplicate_property_records(new_records=var_25)
    var_28 = var_26[1]
    assert var_28 == 0
    var_29 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_30 = "&%HA`M"
    assert var_30 == "&%HA`M"
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_30,
        source_name=var_29,
        source_type=var_30,
        status=(),
        error_message=var_30,
    )
    assert var_31 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_32 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_32, data_collection_._PropertyHtmlParser)
    assert var_32.convert_charrefs is True
    assert var_32.scripting is False
    assert var_32.rawdata == ""
    assert var_32.lasttag == "???"
    assert var_32.interesting == re.compile("[&<]")
    assert var_32.cdata_elem is None
    assert var_32.lineno == 1
    assert var_32.offset == 0
    assert var_32.json_ld_blocks == []
    assert var_32.next_data_blocks == []
    assert var_32.html_records == []
    var_33 = "duplex"
    assert var_33 == "duplex"
    var_34 = var_32.handle_data(data=var_33)
    data_collection_.get_reliable_sources(manager=[], source_type=var_34)
    var_32.handle_starttag(tag=var_5, attrs=-393)


@pytest.mark.xfail(strict=True)
def test_102():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_5 = data_collection_.deduplicate_property_records(new_records=var_4)
    var_7 = var_5[1]
    assert var_7 == 0
    data_collection_.seed_default_sources()
    var_9 = "'. Valid options: "
    assert var_9 == "'. Valid options: "
    var_10 = "<V"
    assert var_10 == "<V"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=None,
        source_type="R",
        status=var_10,
        new_count=var_7,
        error_message=-2602,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_13 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_14 = "&%HA`M"
    assert var_14 == "&%HA`M"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_13,
        source_type=var_14,
        status=(),
        error_message=var_14,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_16 = True
    assert var_16 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_16)
    data_collection_.collect_from_registered_sources(deduplicate={})
    data_collection_.extract_collected_property_specifications()


@pytest.mark.xfail(strict=True)
def test_103():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    var_7 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_8 = "&%HA`M"
    assert var_8 == "&%HA`M"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=var_7,
        source_type=var_8,
        status=(),
        error_message=var_8,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_10 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = "&%HA`M"
    assert var_11 == "&%HA`M"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=var_10,
        source_type=var_11,
        status=(),
        error_message=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_13 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_13, data_collection_._PropertyHtmlParser)
    assert var_13.convert_charrefs is True
    assert var_13.scripting is False
    assert var_13.rawdata == ""
    assert var_13.lasttag == "???"
    assert var_13.interesting == re.compile("[&<]")
    assert var_13.cdata_elem is None
    assert var_13.lineno == 1
    assert var_13.offset == 0
    assert var_13.json_ld_blocks == []
    assert var_13.next_data_blocks == []
    assert var_13.html_records == []
    var_14 = "duplex"
    assert var_14 == "duplex"
    var_15 = var_13.handle_data(data=var_14)
    data_collection_.get_reliable_sources(manager=[], source_type=var_15)
    data_collection_.collect_from_registered_sources(deduplicate={})
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_19 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_20 = "&%HA`M"
    assert var_20 == "&%HA`M"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=var_19,
        source_type=var_20,
        status=(),
        error_message=var_20,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_22 = True
    assert var_22 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_22)
    var_24 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_25 = data_collection_.deduplicate_property_records(new_records=var_24)
    var_27 = var_25[1]
    assert var_27 == 0
    var_28 = data_collection_.seed_default_sources()
    var_29 = "cX[tA\n"
    assert var_29 == "cX[tA\n"
    var_30 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_30
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name={"organization": "script", "status": 4279},
        source_type=var_30,
        status=False,
    )
    assert var_31 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_31.__eq__(other=var_28)
    var_33 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_34 = data_collection_.deduplicate_property_records(new_records=var_33)
    var_36 = var_34[1]
    assert var_36 == 0
    data_collection_.seed_default_sources()
    var_38 = "'. Valid options: "
    assert var_38 == "'. Valid options: "
    var_39 = "<V"
    assert var_39 == "<V"
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=var_38,
        source_name=None,
        source_type="R",
        status=var_39,
        new_count=var_36,
        error_message=-2602,
    )
    assert var_40 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_41 = lambda *args, **kwargs: "&5d\\&v]DM"
    data_collection_.run_automated_collection(
        manager=b"\xb2}\x17\x98", persist_to_properties_csv=var_22, deduplicate=var_41
    )


@pytest.mark.xfail(strict=True)
def test_104():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    data_collection_.seed_default_sources()
    var_14 = False
    assert var_14 is False
    var_15 = 1261.26
    assert var_15 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_16 = data_collection_.run_automated_collection(
        deduplicate=var_14, timeout=var_15
    )
    var_17 = data_collection_.format_collection_report(result=var_16)
    data_collection_.collect_from_csv_source(source=var_17)


@pytest.mark.xfail(strict=True)
def test_105():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_5 = "&%HA`M"
    assert var_5 == "&%HA`M"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=var_4,
        source_type=var_5,
        status=(),
        error_message=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    data_collection_.seed_default_sources()
    var_13 = "'. Valid options: "
    assert var_13 == "'. Valid options: "
    var_14 = "<V"
    assert var_14 == "<V"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name=None,
        source_type="R",
        status=var_14,
        new_count=var_11,
        error_message=-2602,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_16 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_17 = data_collection_.deduplicate_property_records(new_records=var_16)
    var_19 = var_17[1]
    assert var_19 == 0
    data_collection_.seed_default_sources()
    var_21 = False
    assert var_21 is False
    var_22 = 1261.26
    assert var_22 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_23 = data_collection_.run_automated_collection(
        deduplicate=var_21, timeout=var_22
    )
    data_collection_.format_collection_report(result=var_23)
    var_25 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_26 = "&%HA`M"
    assert var_26 == "&%HA`M"
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_26,
        source_name=var_25,
        source_type=var_26,
        status=(),
        error_message=var_26,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_28 = data_collection_.extract_collected_property_prices
    var_29 = -1
    assert var_29 == -1
    var_30 = "6-;`M\nl+:hCpiv-5g6"
    assert var_30 == "6-;`M\nl+:hCpiv-5g6"
    var_31 = data_collection_.CollectionResult(
        sources_evaluated=var_28,
        sources_processed=var_28,
        sources_succeeded=var_27,
        sources_failed=var_25,
        total_extracted=var_28,
        duplicates_skipped=var_28,
        new_records_collected=var_26,
        records_persisted=var_29,
        target_csv_path=None,
        collected_at=var_30,
    )
    assert isinstance(var_31, data_collection_.CollectionResult)
    assert var_31.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_31.sources_failed == []
    assert var_31.new_records_collected == "&%HA`M"
    assert var_31.records_persisted == -1
    assert var_31.target_csv_path is None
    assert var_31.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_31.source_statuses == []
    assert var_31.collected_records == []
    var_31.__eq__(other=var_30)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_34 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_35 = "&%HA`M"
    assert var_35 == "&%HA`M"
    var_36 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=var_34,
        source_type=var_35,
        status=(),
        error_message=var_35,
    )
    assert var_36 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_37 = True
    assert var_37 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_37)
    data_collection_.generate_mock_collected_properties(manager=var_7)


@pytest.mark.xfail(strict=True)
def test_106():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_4, data_collection_._PropertyHtmlParser)
    assert var_4.convert_charrefs is True
    assert var_4.scripting is False
    assert var_4.rawdata == ""
    assert var_4.lasttag == "???"
    assert var_4.interesting == re.compile("[&<]")
    assert var_4.cdata_elem is None
    assert var_4.lineno == 1
    assert var_4.offset == 0
    assert var_4.json_ld_blocks == []
    assert var_4.next_data_blocks == []
    assert var_4.html_records == []
    var_5 = "duplex"
    assert var_5 == "duplex"
    var_6 = var_4.handle_data(data=var_5)
    data_collection_.get_reliable_sources(manager=[], source_type=var_6)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_12 = True
    assert var_12 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_12)
    var_14 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_15 = "&%HA`M"
    assert var_15 == "&%HA`M"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=var_14,
        source_type=var_15,
        status=(),
        error_message=var_15,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_17 = False
    assert var_17 is False
    data_collection_.extract_collected_property_prices(
        source_csv_path="parse_error", persist=var_17
    )


@pytest.mark.xfail(strict=True)
def test_107():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_6 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_7 = "&%HA`M"
    assert var_7 == "&%HA`M"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=var_6,
        source_type=var_7,
        status=(),
        error_message=var_7,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_9 = True
    assert var_9 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_9)
    var_11 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = "&%HA`M"
    assert var_12 == "&%HA`M"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_11,
        source_type=var_12,
        status=(),
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.deduplicate_property_records(new_records=var_2)


@pytest.mark.xfail(strict=True)
def test_108():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    data_collection_.seed_default_sources()
    var_13 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_13, data_collection_._PropertyHtmlParser)
    assert var_13.convert_charrefs is True
    assert var_13.scripting is False
    assert var_13.rawdata == ""
    assert var_13.lasttag == "???"
    assert var_13.interesting == re.compile("[&<]")
    assert var_13.cdata_elem is None
    assert var_13.lineno == 1
    assert var_13.offset == 0
    assert var_13.json_ld_blocks == []
    assert var_13.next_data_blocks == []
    assert var_13.html_records == []
    var_14 = "duplex"
    assert var_14 == "duplex"
    var_13.handle_data(data=var_14)
    var_16 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_17 = "&%HA`M"
    assert var_17 == "&%HA`M"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_16,
        source_type=var_17,
        status=(),
        error_message=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_19 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_19, data_collection_._PropertyHtmlParser)
    assert var_19.convert_charrefs is True
    assert var_19.scripting is False
    assert var_19.rawdata == ""
    assert var_19.lasttag == "???"
    assert var_19.interesting == re.compile("[&<]")
    assert var_19.cdata_elem is None
    assert var_19.lineno == 1
    assert var_19.offset == 0
    assert var_19.json_ld_blocks == []
    assert var_19.next_data_blocks == []
    assert var_19.html_records == []
    var_20 = "duplex"
    assert var_20 == "duplex"
    var_21 = var_19.handle_data(data=var_20)
    data_collection_.get_reliable_sources(manager=[], source_type=var_21)
    var_23 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_24 = data_collection_.deduplicate_property_records(new_records=var_23)
    var_26 = var_24[1]
    assert var_26 == 0
    var_27 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_28 = data_collection_.deduplicate_property_records(new_records=var_27)
    var_30 = var_28[1]
    assert var_30 == 0
    data_collection_.seed_default_sources()
    var_32 = "'. Valid options: "
    assert var_32 == "'. Valid options: "
    var_33 = "<V"
    assert var_33 == "<V"
    var_34 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=None,
        source_type="R",
        status=var_33,
        new_count=var_30,
        error_message=-2602,
    )
    assert var_34 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_35 = data_collection_.DataSourceManager()
    assert (
        f"{type(var_35).__module__}.{type(var_35).__qualname__}"
        == "src.data_sources.DataSourceManager"
    )
    assert (
        f"{type(var_35.repository).__module__}.{type(var_35.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_35.get_source(identifier=var_9)


@pytest.mark.xfail(strict=True)
def test_109():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_3, data_collection_._PropertyHtmlParser)
    assert var_3.convert_charrefs is True
    assert var_3.scripting is False
    assert var_3.rawdata == ""
    assert var_3.lasttag == "???"
    assert var_3.interesting == re.compile("[&<]")
    assert var_3.cdata_elem is None
    assert var_3.lineno == 1
    assert var_3.offset == 0
    assert var_3.json_ld_blocks == []
    assert var_3.next_data_blocks == []
    assert var_3.html_records == []
    var_4 = "duplex"
    assert var_4 == "duplex"
    var_5 = var_3.handle_data(data=var_4)
    data_collection_.get_reliable_sources(manager=[], source_type=var_5)
    var_7 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_8 = data_collection_.deduplicate_property_records(new_records=var_7)
    var_10 = var_8[1]
    assert var_10 == 0
    var_11 = data_collection_.seed_default_sources()
    var_12 = "'. Valid options: "
    assert var_12 == "'. Valid options: "
    var_13 = "<V"
    assert var_13 == "<V"
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=None,
        source_type="R",
        status=var_13,
        new_count=var_10,
        error_message=-2602,
    )
    assert var_14 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_15 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    var_19 = data_collection_.seed_default_sources()
    var_20 = "cX[tA\n"
    assert var_20 == "cX[tA\n"
    var_21 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_21
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name={"organization": "script", "status": 4279},
        source_type=var_21,
        status=False,
    )
    assert var_22 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_22.__eq__(other=var_19)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_25 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_26 = "&%HA`M"
    assert var_26 == "&%HA`M"
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_26,
        source_name=var_25,
        source_type=var_26,
        status=(),
        error_message=var_26,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_28 = data_collection_.extract_collected_property_prices
    var_29 = -1
    assert var_29 == -1
    var_30 = "6-;`M\nl+:hCpiv-5g6"
    assert var_30 == "6-;`M\nl+:hCpiv-5g6"
    var_31 = data_collection_.CollectionResult(
        sources_evaluated=var_28,
        sources_processed=var_28,
        sources_succeeded=var_27,
        sources_failed=var_25,
        total_extracted=var_28,
        duplicates_skipped=var_28,
        new_records_collected=var_26,
        records_persisted=var_29,
        target_csv_path=None,
        collected_at=var_30,
    )
    assert isinstance(var_31, data_collection_.CollectionResult)
    assert var_31.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_31.sources_failed == []
    assert var_31.new_records_collected == "&%HA`M"
    assert var_31.records_persisted == -1
    assert var_31.target_csv_path is None
    assert var_31.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_31.source_statuses == []
    assert var_31.collected_records == []
    var_31.__eq__(other=var_30)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_34 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_35 = "&%HA`M"
    assert var_35 == "&%HA`M"
    var_36 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=var_34,
        source_type=var_35,
        status=(),
        error_message=var_35,
    )
    assert var_36 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_37 = True
    assert var_37 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_37)
    var_39 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_39, data_collection_._PropertyHtmlParser)
    assert var_39.convert_charrefs is True
    assert var_39.scripting is False
    assert var_39.rawdata == ""
    assert var_39.lasttag == "???"
    assert var_39.interesting == re.compile("[&<]")
    assert var_39.cdata_elem is None
    assert var_39.lineno == 1
    assert var_39.offset == 0
    assert var_39.json_ld_blocks == []
    assert var_39.next_data_blocks == []
    assert var_39.html_records == []
    var_40 = "duplex"
    assert var_40 == "duplex"
    var_39.handle_data(data=var_40)
    var_42 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_43 = data_collection_.deduplicate_property_records(new_records=var_42)
    var_45 = var_43[1]
    assert var_45 == 0
    data_collection_.seed_default_sources()
    var_47 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_48 = data_collection_.deduplicate_property_records(new_records=var_47)
    var_50 = var_48[1]
    assert var_50 == 0
    data_collection_.seed_default_sources()
    var_52 = False
    assert var_52 is False
    var_53 = 1261.26
    assert var_53 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_54 = data_collection_.run_automated_collection(
        deduplicate=var_52, timeout=var_53
    )
    data_collection_.format_collection_report(result=var_54)
    var_56 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_57 = "&%HA`M"
    assert var_57 == "&%HA`M"
    var_58 = data_collection_.SourceCollectionStatus(
        source_id=var_57,
        source_name=var_56,
        source_type=var_57,
        status=(),
        error_message=var_57,
    )
    assert var_58 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.run_automated_collection(
        manager=(), source_type=var_28, deduplicate=False, fetch_fn=var_11
    )


@pytest.mark.xfail(strict=True)
def test_110():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_7 = "&%HA`M"
    assert var_7 == "&%HA`M"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=var_6,
        source_type=var_7,
        status=(),
        error_message=var_7,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_9 = data_collection_.extract_collected_property_prices
    var_10 = -1
    assert var_10 == -1
    var_11 = "6-;`M\nl+:hCpiv-5g6"
    assert var_11 == "6-;`M\nl+:hCpiv-5g6"
    var_12 = data_collection_.CollectionResult(
        sources_evaluated=var_9,
        sources_processed=var_9,
        sources_succeeded=var_8,
        sources_failed=var_6,
        total_extracted=var_9,
        duplicates_skipped=var_9,
        new_records_collected=var_7,
        records_persisted=var_10,
        target_csv_path=None,
        collected_at=var_11,
    )
    assert isinstance(var_12, data_collection_.CollectionResult)
    assert var_12.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_12.sources_failed == []
    assert var_12.new_records_collected == "&%HA`M"
    assert var_12.records_persisted == -1
    assert var_12.target_csv_path is None
    assert var_12.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_12.source_statuses == []
    assert var_12.collected_records == []
    var_12.__eq__(other=var_11)
    var_14 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_14, data_collection_._PropertyHtmlParser)
    assert var_14.convert_charrefs is True
    assert var_14.scripting is False
    assert var_14.rawdata == ""
    assert var_14.lasttag == "???"
    assert var_14.interesting == re.compile("[&<]")
    assert var_14.cdata_elem is None
    assert var_14.lineno == 1
    assert var_14.offset == 0
    assert var_14.json_ld_blocks == []
    assert var_14.next_data_blocks == []
    assert var_14.html_records == []
    var_15 = "duplex"
    assert var_15 == "duplex"
    var_14.handle_data(data=var_15)
    var_17 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_18 = data_collection_.deduplicate_property_records(new_records=var_17)
    var_20 = var_18[1]
    assert var_20 == 0
    data_collection_.seed_default_sources()
    var_22 = False
    assert var_22 is False
    var_23 = 1261.26
    assert var_23 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_24 = data_collection_.run_automated_collection(
        deduplicate=var_22, timeout=var_23
    )
    data_collection_.format_collection_report(result=var_24)
    data_collection_.extract_collected_property_locations()


@pytest.mark.xfail(strict=True)
def test_111():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    data_collection_.seed_default_sources()
    var_14 = False
    assert var_14 is False
    var_15 = 1261.26
    assert var_15 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_16 = data_collection_.run_automated_collection(
        deduplicate=var_14, timeout=var_15
    )
    data_collection_.format_collection_report(result=var_16)
    var_18 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_19 = data_collection_.deduplicate_property_records(new_records=var_18)
    var_21 = var_19[1]
    assert var_21 == 0
    data_collection_.seed_default_sources()
    var_23 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_24 = data_collection_.deduplicate_property_records(new_records=var_23)
    var_26 = var_24[1]
    assert var_26 == 0
    var_27 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_28 = "&%HA`M"
    assert var_28 == "&%HA`M"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name=var_27,
        source_type=var_28,
        status=(),
        error_message=var_28,
    )
    assert var_29 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_30 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_30, data_collection_._PropertyHtmlParser)
    assert var_30.convert_charrefs is True
    assert var_30.scripting is False
    assert var_30.rawdata == ""
    assert var_30.lasttag == "???"
    assert var_30.interesting == re.compile("[&<]")
    assert var_30.cdata_elem is None
    assert var_30.lineno == 1
    assert var_30.offset == 0
    assert var_30.json_ld_blocks == []
    assert var_30.next_data_blocks == []
    assert var_30.html_records == []
    var_31 = "duplex"
    assert var_31 == "duplex"
    var_32 = var_30.handle_data(data=var_31)
    data_collection_.get_reliable_sources(manager=[], source_type=var_32)
    var_34 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_34, data_collection_._PropertyHtmlParser)
    assert var_34.convert_charrefs is True
    assert var_34.scripting is False
    assert var_34.rawdata == ""
    assert var_34.lasttag == "???"
    assert var_34.interesting == re.compile("[&<]")
    assert var_34.cdata_elem is None
    assert var_34.lineno == 1
    assert var_34.offset == 0
    assert var_34.json_ld_blocks == []
    assert var_34.next_data_blocks == []
    assert var_34.html_records == []
    var_35 = "duplex"
    assert var_35 == "duplex"
    var_34.handle_data(data=var_35)
    var_37 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_38 = data_collection_.deduplicate_property_records(new_records=var_37)
    var_40 = var_38[1]
    assert var_40 == 0
    data_collection_.seed_default_sources()
    var_42 = "'. Valid options: "
    assert var_42 == "'. Valid options: "
    var_43 = "<V"
    assert var_43 == "<V"
    var_44 = data_collection_.SourceCollectionStatus(
        source_id=var_42,
        source_name=None,
        source_type="R",
        status=var_43,
        new_count=var_40,
        error_message=-2602,
    )
    assert var_44 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_46 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_47 = "&%HA`M"
    assert var_47 == "&%HA`M"
    var_48 = data_collection_.SourceCollectionStatus(
        source_id=var_47,
        source_name=var_46,
        source_type=var_47,
        status=(),
        error_message=var_47,
    )
    assert var_48 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_49 = True
    assert var_49 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_49)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_52 = bool
    data_collection_.collect_records_from_source(source=var_46, fetch_fn=var_52)


@pytest.mark.xfail(strict=True)
def test_112():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_5, data_collection_._PropertyHtmlParser)
    assert var_5.convert_charrefs is True
    assert var_5.scripting is False
    assert var_5.rawdata == ""
    assert var_5.lasttag == "???"
    assert var_5.interesting == re.compile("[&<]")
    assert var_5.cdata_elem is None
    assert var_5.lineno == 1
    assert var_5.offset == 0
    assert var_5.json_ld_blocks == []
    assert var_5.next_data_blocks == []
    assert var_5.html_records == []
    var_6 = "duplex"
    assert var_6 == "duplex"
    var_5.handle_data(data=var_6)
    var_8 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = "&%HA`M"
    assert var_9 == "&%HA`M"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_8,
        source_type=var_9,
        status=(),
        error_message=var_9,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11 = data_collection_.extract_collected_property_prices
    var_12 = -1
    assert var_12 == -1
    var_13 = "6-;`M\nl+:hCpiv-5g6"
    assert var_13 == "6-;`M\nl+:hCpiv-5g6"
    var_14 = data_collection_.CollectionResult(
        sources_evaluated=var_11,
        sources_processed=var_11,
        sources_succeeded=var_10,
        sources_failed=var_8,
        total_extracted=var_11,
        duplicates_skipped=var_11,
        new_records_collected=var_9,
        records_persisted=var_12,
        target_csv_path=None,
        collected_at=var_13,
    )
    assert isinstance(var_14, data_collection_.CollectionResult)
    assert var_14.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_14.sources_failed == []
    assert var_14.new_records_collected == "&%HA`M"
    assert var_14.records_persisted == -1
    assert var_14.target_csv_path is None
    assert var_14.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_14.source_statuses == []
    assert var_14.collected_records == []
    var_14.__eq__(other=var_13)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_17 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_18 = "&%HA`M"
    assert var_18 == "&%HA`M"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=var_17,
        source_type=var_18,
        status=(),
        error_message=var_18,
    )
    assert var_19 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_20 = True
    assert var_20 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_20)
    var_22 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_23 = data_collection_.deduplicate_property_records(new_records=var_22)
    var_25 = var_23[1]
    assert var_25 == 0
    data_collection_.seed_default_sources()
    var_27 = False
    assert var_27 is False
    var_28 = 1261.26
    assert var_28 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_29 = data_collection_.run_automated_collection(
        deduplicate=var_27, timeout=var_28
    )
    data_collection_.format_collection_report(result=var_29)
    var_31 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_32 = data_collection_.deduplicate_property_records(new_records=var_31)
    var_34 = var_32[1]
    assert var_34 == 0
    var_35 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_36 = "&%HA`M"
    assert var_36 == "&%HA`M"
    var_37 = data_collection_.SourceCollectionStatus(
        source_id=var_36,
        source_name=var_35,
        source_type=var_36,
        status=(),
        error_message=var_36,
    )
    assert var_37 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_38 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_38, data_collection_._PropertyHtmlParser)
    assert var_38.convert_charrefs is True
    assert var_38.scripting is False
    assert var_38.rawdata == ""
    assert var_38.lasttag == "???"
    assert var_38.interesting == re.compile("[&<]")
    assert var_38.cdata_elem is None
    assert var_38.lineno == 1
    assert var_38.offset == 0
    assert var_38.json_ld_blocks == []
    assert var_38.next_data_blocks == []
    assert var_38.html_records == []
    var_39 = "duplex"
    assert var_39 == "duplex"
    var_40 = var_38.handle_data(data=var_39)
    data_collection_.get_reliable_sources(manager=[], source_type=var_40)
    data_collection_.extract_property_records(
        raw_payload={-2115.83, "~Ve$HM$q+xvfP"}, source=var_11
    )


@pytest.mark.xfail(strict=True)
def test_113():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_13 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_14 = "&%HA`M"
    assert var_14 == "&%HA`M"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_13,
        source_type=var_14,
        status=(),
        error_message=var_14,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_16 = True
    assert var_16 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_16)
    var_18 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_18, data_collection_._PropertyHtmlParser)
    assert var_18.convert_charrefs is True
    assert var_18.scripting is False
    assert var_18.rawdata == ""
    assert var_18.lasttag == "???"
    assert var_18.interesting == re.compile("[&<]")
    assert var_18.cdata_elem is None
    assert var_18.lineno == 1
    assert var_18.offset == 0
    assert var_18.json_ld_blocks == []
    assert var_18.next_data_blocks == []
    assert var_18.html_records == []
    var_19 = "duplex"
    assert var_19 == "duplex"
    var_18.handle_data(data=var_19)
    var_21 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    data_collection_.seed_default_sources()
    var_26 = "'. Valid options: "
    assert var_26 == "'. Valid options: "
    var_27 = "<V"
    assert var_27 == "<V"
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_26,
        source_name=None,
        source_type="R",
        status=var_27,
        new_count=var_24,
        error_message=-2602,
    )
    assert var_28 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_29 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_30 = data_collection_.deduplicate_property_records(new_records=var_29)
    var_32 = var_30[1]
    assert var_32 == 0
    data_collection_.seed_default_sources()
    var_34 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_35 = data_collection_.deduplicate_property_records(new_records=var_34)
    var_37 = var_35[1]
    assert var_37 == 0
    var_38 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_39 = data_collection_.deduplicate_property_records(new_records=var_38)
    var_41 = var_39[1]
    assert var_41 == 0
    data_collection_.seed_default_sources()
    var_43 = False
    assert var_43 is False
    var_44 = 1261.26
    assert var_44 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_45 = data_collection_.run_automated_collection(
        deduplicate=var_43, timeout=var_44
    )
    data_collection_.format_collection_report(result=var_45)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_48 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_49 = "&%HA`M"
    assert var_49 == "&%HA`M"
    var_50 = data_collection_.SourceCollectionStatus(
        source_id=var_49,
        source_name=var_48,
        source_type=var_49,
        status=(),
        error_message=var_49,
    )
    assert var_50 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_51 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_51, data_collection_._PropertyHtmlParser)
    assert var_51.convert_charrefs is True
    assert var_51.scripting is False
    assert var_51.rawdata == ""
    assert var_51.lasttag == "???"
    assert var_51.interesting == re.compile("[&<]")
    assert var_51.cdata_elem is None
    assert var_51.lineno == 1
    assert var_51.offset == 0
    assert var_51.json_ld_blocks == []
    assert var_51.next_data_blocks == []
    assert var_51.html_records == []
    var_52 = "duplex"
    assert var_52 == "duplex"
    var_53 = var_51.handle_data(data=var_52)
    data_collection_.get_reliable_sources(manager=[], source_type=var_53)
    var_55 = bytes
    var_56 = -2082.78
    assert var_56 == pytest.approx(-2082.78, abs=0.01, rel=0.01)
    data_collection_.run_automated_collection(
        source_type=var_32,
        persist_to_properties_csv=var_43,
        deduplicate=var_16,
        fetch_fn=var_55,
        timeout=var_56,
    )


@pytest.mark.xfail(strict=True)
def test_114():
    var_0 = lambda *args, **kwargs: True
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_collected_property_specifications(
        records=set(), persist=var_0
    )


@pytest.mark.xfail(strict=True)
def test_115():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_2 = var_1[0]
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.format_collection_report(result=var_2)


@pytest.mark.xfail(strict=True)
def test_116():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = False
    assert var_5 is False
    var_6 = 1261.26
    assert var_6 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_7 = data_collection_.run_automated_collection(deduplicate=var_5, timeout=var_6)
    data_collection_.format_collection_report(result=var_7)
    data_collection_.collect_from_registered_sources(deduplicate={})
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = "&%HA`M"
    assert var_12 == "&%HA`M"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_11,
        source_type=var_12,
        status=(),
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_14 = True
    assert var_14 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_14)
    var_16 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_17 = "&%HA`M"
    assert var_17 == "&%HA`M"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_16,
        source_type=var_17,
        status=(),
        error_message=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_19 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_19, data_collection_._PropertyHtmlParser)
    assert var_19.convert_charrefs is True
    assert var_19.scripting is False
    assert var_19.rawdata == ""
    assert var_19.lasttag == "???"
    assert var_19.interesting == re.compile("[&<]")
    assert var_19.cdata_elem is None
    assert var_19.lineno == 1
    assert var_19.offset == 0
    assert var_19.json_ld_blocks == []
    assert var_19.next_data_blocks == []
    assert var_19.html_records == []
    var_20 = "duplex"
    assert var_20 == "duplex"
    var_21 = var_19.handle_data(data=var_20)
    data_collection_.get_reliable_sources(manager=[], source_type=var_21)
    var_23 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_24 = "&%HA`M"
    assert var_24 == "&%HA`M"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=var_23,
        source_type=var_24,
        status=(),
        error_message=var_24,
    )
    assert var_25 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_26 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_27 = "&%HA`M"
    assert var_27 == "&%HA`M"
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_27,
        source_name=var_26,
        source_type=var_27,
        status=(),
        error_message=var_27,
    )
    assert var_28 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_29 = data_collection_.extract_collected_property_prices
    var_30 = -1
    assert var_30 == -1
    var_31 = "6-;`M\nl+:hCpiv-5g6"
    assert var_31 == "6-;`M\nl+:hCpiv-5g6"
    var_32 = data_collection_.CollectionResult(
        sources_evaluated=var_29,
        sources_processed=var_29,
        sources_succeeded=var_28,
        sources_failed=var_26,
        total_extracted=var_29,
        duplicates_skipped=var_29,
        new_records_collected=var_27,
        records_persisted=var_30,
        target_csv_path=None,
        collected_at=var_31,
    )
    assert isinstance(var_32, data_collection_.CollectionResult)
    assert var_32.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_32.sources_failed == []
    assert var_32.new_records_collected == "&%HA`M"
    assert var_32.records_persisted == -1
    assert var_32.target_csv_path is None
    assert var_32.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_32.source_statuses == []
    assert var_32.collected_records == []
    var_32.__eq__(other=var_31)
    var_34 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_35 = data_collection_.deduplicate_property_records(new_records=var_34)
    var_37 = var_35[1]
    assert var_37 == 0
    data_collection_.seed_default_sources()
    var_39 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_40 = data_collection_.deduplicate_property_records(new_records=var_39)
    var_42 = var_40[1]
    assert var_42 == 0
    var_43 = "&%ha`m"
    assert var_43 == "&%ha`m"
    var_19.handle_starttag(tag=var_43, attrs=None)


@pytest.mark.xfail(strict=True)
def test_117():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_4 = "&%HA`M"
    assert var_4 == "&%HA`M"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_3,
        source_type=var_4,
        status=(),
        error_message=var_4,
    )
    assert var_5 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6 = data_collection_.extract_collected_property_prices
    var_7 = -1
    assert var_7 == -1
    var_8 = "6-;`M\nl+:hCpiv-5g6"
    assert var_8 == "6-;`M\nl+:hCpiv-5g6"
    var_9 = data_collection_.CollectionResult(
        sources_evaluated=var_6,
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=var_3,
        total_extracted=var_6,
        duplicates_skipped=var_6,
        new_records_collected=var_4,
        records_persisted=var_7,
        target_csv_path=None,
        collected_at=var_8,
    )
    assert isinstance(var_9, data_collection_.CollectionResult)
    assert var_9.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_9.sources_failed == []
    assert var_9.new_records_collected == "&%HA`M"
    assert var_9.records_persisted == -1
    assert var_9.target_csv_path is None
    assert var_9.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_9.source_statuses == []
    assert var_9.collected_records == []
    var_9.__eq__(other=var_8)
    var_11 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = "&%HA`M"
    assert var_12 == "&%HA`M"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_11,
        source_type=var_12,
        status=(),
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    data_collection_.format_collection_report(result=var_12)


@pytest.mark.xfail(strict=True)
def test_118():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    data_collection_.seed_default_sources()
    var_8 = False
    assert var_8 is False
    var_9 = 1261.26
    assert var_9 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_10 = data_collection_.run_automated_collection(deduplicate=var_8, timeout=var_9)
    data_collection_.format_collection_report(result=var_10)
    var_12 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    var_16 = data_collection_.seed_default_sources()
    var_17 = "cX[tA\n"
    assert var_17 == "cX[tA\n"
    var_18 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_18
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name={"organization": "script", "status": 4279},
        source_type=var_18,
        status=False,
    )
    assert var_19 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_19.__eq__(other=var_16)
    data_collection_.collect_from_registered_sources(deduplicate={})
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_23 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_24 = "&%HA`M"
    assert var_24 == "&%HA`M"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=var_23,
        source_type=var_24,
        status=(),
        error_message=var_24,
    )
    assert var_25 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_26 = True
    assert var_26 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_26)
    var_28 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_29 = data_collection_.deduplicate_property_records(new_records=var_28)
    var_31 = var_29[1]
    assert var_31 == 0
    data_collection_.seed_default_sources()
    var_33 = "'. Valid options: "
    assert var_33 == "'. Valid options: "
    var_34 = "<V"
    assert var_34 == "<V"
    var_35 = data_collection_.SourceCollectionStatus(
        source_id=var_33,
        source_name=None,
        source_type="R",
        status=var_34,
        new_count=var_31,
        error_message=-2602,
    )
    assert var_35 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_36 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_37 = data_collection_.deduplicate_property_records(new_records=var_36)
    var_39 = var_37[1]
    assert var_39 == 0
    data_collection_.seed_default_sources()
    var_41 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_42 = "&%HA`M"
    assert var_42 == "&%HA`M"
    var_43 = data_collection_.SourceCollectionStatus(
        source_id=var_42,
        source_name=var_41,
        source_type=var_42,
        status=(),
        error_message=var_42,
    )
    assert var_43 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_44 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_45 = data_collection_.deduplicate_property_records(new_records=var_44)
    var_47 = var_45[1]
    assert var_47 == 0
    var_48 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_49 = "&%HA`M"
    assert var_49 == "&%HA`M"
    var_50 = data_collection_.SourceCollectionStatus(
        source_id=var_49,
        source_name=var_48,
        source_type=var_49,
        status=(),
        error_message=var_49,
    )
    assert var_50 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_51 = data_collection_.extract_collected_property_prices
    var_52 = -1
    assert var_52 == -1
    var_53 = "6-;`M\nl+:hCpiv-5g6"
    assert var_53 == "6-;`M\nl+:hCpiv-5g6"
    var_54 = data_collection_.CollectionResult(
        sources_evaluated=var_51,
        sources_processed=var_51,
        sources_succeeded=var_50,
        sources_failed=var_48,
        total_extracted=var_51,
        duplicates_skipped=var_51,
        new_records_collected=var_49,
        records_persisted=var_52,
        target_csv_path=None,
        collected_at=var_53,
    )
    assert isinstance(var_54, data_collection_.CollectionResult)
    assert var_54.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_54.sources_failed == []
    assert var_54.new_records_collected == "&%HA`M"
    assert var_54.records_persisted == -1
    assert var_54.target_csv_path is None
    assert var_54.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_54.source_statuses == []
    assert var_54.collected_records == []
    var_54.__eq__(other=var_53)
    var_0.handle_endtag(tag=set())


@pytest.mark.xfail(strict=True)
def test_119():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_4 = "&%HA`M"
    assert var_4 == "&%HA`M"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_3,
        source_type=var_4,
        status=(),
        error_message=var_4,
    )
    assert var_5 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_7 = "&%HA`M"
    assert var_7 == "&%HA`M"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=var_6,
        source_type=var_7,
        status=(),
        error_message=var_7,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_9 = data_collection_.extract_collected_property_prices
    var_10 = -1
    assert var_10 == -1
    var_11 = "6-;`M\nl+:hCpiv-5g6"
    assert var_11 == "6-;`M\nl+:hCpiv-5g6"
    var_12 = data_collection_.CollectionResult(
        sources_evaluated=var_9,
        sources_processed=var_9,
        sources_succeeded=var_8,
        sources_failed=var_6,
        total_extracted=var_9,
        duplicates_skipped=var_9,
        new_records_collected=var_7,
        records_persisted=var_10,
        target_csv_path=None,
        collected_at=var_11,
    )
    assert isinstance(var_12, data_collection_.CollectionResult)
    assert var_12.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_12.sources_failed == []
    assert var_12.new_records_collected == "&%HA`M"
    assert var_12.records_persisted == -1
    assert var_12.target_csv_path is None
    assert var_12.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_12.source_statuses == []
    assert var_12.collected_records == []
    var_12.__eq__(other=var_11)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_15 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_16 = "&%HA`M"
    assert var_16 == "&%HA`M"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_15,
        source_type=var_16,
        status=(),
        error_message=var_16,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_18 = True
    assert var_18 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_18)
    var_20 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_21 = data_collection_.deduplicate_property_records(new_records=var_20)
    var_23 = var_21[1]
    assert var_23 == 0
    var_24 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_25 = data_collection_.deduplicate_property_records(new_records=var_24)
    var_27 = var_25[1]
    assert var_27 == 0
    data_collection_.seed_default_sources()
    var_29 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_30 = data_collection_.deduplicate_property_records(new_records=var_29)
    var_32 = var_30[1]
    assert var_32 == 0
    var_33 = data_collection_.seed_default_sources()
    var_34 = "cX[tA\n"
    assert var_34 == "cX[tA\n"
    var_35 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_35
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_36 = data_collection_.SourceCollectionStatus(
        source_id=var_34,
        source_name={"organization": "script", "status": 4279},
        source_type=var_35,
        status=False,
    )
    assert var_36 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_36.__eq__(other=var_33)
    data_collection_.extract_collected_property_specifications(
        source_csv_path=var_18, persist=var_18
    )


@pytest.mark.xfail(strict=True)
def test_120():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "}Y6>3f=o&U*2\x0b"
    assert var_1 == "}Y6>3f=o&U*2\x0b"
    data_collection_.PurePath()


@pytest.mark.xfail(strict=True)
def test_121():
    var_0 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_0, data_collection_._PropertyHtmlParser)
    assert var_0.convert_charrefs is True
    assert var_0.scripting is False
    assert var_0.rawdata == ""
    assert var_0.lasttag == "???"
    assert var_0.interesting == re.compile("[&<]")
    assert var_0.cdata_elem is None
    assert var_0.lineno == 1
    assert var_0.offset == 0
    assert var_0.json_ld_blocks == []
    assert var_0.next_data_blocks == []
    assert var_0.html_records == []
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "duplex"
    assert var_1 == "duplex"
    var_0.handle_data(data=var_1)
    var_3 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    var_7 = data_collection_.seed_default_sources()
    var_8 = "cX[tA\n"
    assert var_8 == "cX[tA\n"
    var_9 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_9
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name={"organization": "script", "status": 4279},
        source_type=var_9,
        status=False,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_10.__eq__(other=var_7)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_13 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_14 = data_collection_.deduplicate_property_records(new_records=var_13)
    var_16 = var_14[1]
    assert var_16 == 0
    data_collection_.collect_from_registered_sources(
        target_csv_path={}, deduplicate=var_3
    )


@pytest.mark.xfail(strict=True)
def test_122():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    data_collection_.seed_default_sources()
    var_11 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_12 = "&%HA`M"
    assert var_12 == "&%HA`M"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_11,
        source_type=var_12,
        status=(),
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_14 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_14, data_collection_._PropertyHtmlParser)
    assert var_14.convert_charrefs is True
    assert var_14.scripting is False
    assert var_14.rawdata == ""
    assert var_14.lasttag == "???"
    assert var_14.interesting == re.compile("[&<]")
    assert var_14.cdata_elem is None
    assert var_14.lineno == 1
    assert var_14.offset == 0
    assert var_14.json_ld_blocks == []
    assert var_14.next_data_blocks == []
    assert var_14.html_records == []
    var_15 = "duplex"
    assert var_15 == "duplex"
    var_14.handle_data(data=var_15)
    var_17 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_18 = data_collection_.deduplicate_property_records(new_records=var_17)
    var_20 = var_18[1]
    assert var_20 == 0
    data_collection_.fetch_raw_collected_data()
    var_22 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_23 = data_collection_.deduplicate_property_records(new_records=var_22)
    var_25 = var_23[1]
    assert var_25 == 0
    var_26 = data_collection_.seed_default_sources()
    var_27 = "cX[tA\n"
    assert var_27 == "cX[tA\n"
    var_28 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_28
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_27,
        source_name={"organization": "script", "status": 4279},
        source_type=var_28,
        status=False,
    )
    assert var_29 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_29.__eq__(other=var_26)
    var_31 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_32 = data_collection_.deduplicate_property_records(new_records=var_31)
    var_34 = var_32[1]
    assert var_34 == 0
    data_collection_.seed_default_sources()
    var_36 = "'. Valid options: "
    assert var_36 == "'. Valid options: "
    var_37 = "<V"
    assert var_37 == "<V"
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=var_36,
        source_name=None,
        source_type="R",
        status=var_37,
        new_count=var_34,
        error_message=-2602,
    )
    assert var_38 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_39 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_40 = "&%HA`M"
    assert var_40 == "&%HA`M"
    var_41 = data_collection_.SourceCollectionStatus(
        source_id=var_40,
        source_name=var_39,
        source_type=var_40,
        status=(),
        error_message=var_40,
    )
    assert var_41 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_42 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_42, data_collection_._PropertyHtmlParser)
    assert var_42.convert_charrefs is True
    assert var_42.scripting is False
    assert var_42.rawdata == ""
    assert var_42.lasttag == "???"
    assert var_42.interesting == re.compile("[&<]")
    assert var_42.cdata_elem is None
    assert var_42.lineno == 1
    assert var_42.offset == 0
    assert var_42.json_ld_blocks == []
    assert var_42.next_data_blocks == []
    assert var_42.html_records == []
    var_43 = "duplex"
    assert var_43 == "duplex"
    var_44 = var_42.handle_data(data=var_43)
    data_collection_.get_reliable_sources(manager=[], source_type=var_44)
    data_collection_.collect_from_csv_source(source=var_14)


@pytest.mark.xfail(strict=True)
def test_123():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_9 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = "&%HA`M"
    assert var_10 == "&%HA`M"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_9,
        source_type=var_10,
        status=(),
        error_message=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_12 = True
    assert var_12 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_12)
    var_14 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_15 = data_collection_.deduplicate_property_records(new_records=var_14)
    var_17 = var_15[1]
    assert var_17 == 0
    data_collection_.seed_default_sources()
    var_19 = "'. Valid options: "
    assert var_19 == "'. Valid options: "
    var_20 = "<V"
    assert var_20 == "<V"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=None,
        source_type="R",
        status=var_20,
        new_count=var_17,
        error_message=-2602,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    data_collection_.collect_from_registered_sources(deduplicate={})
    data_collection_.deduplicate_property_records(new_records=1401)


@pytest.mark.xfail(strict=True)
def test_124():
    var_0 = False
    assert var_0 is False
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.run_automated_collection(
        persist_to_properties_csv=var_0, target_csv_path=set()
    )


@pytest.mark.xfail(strict=True)
def test_125():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    data_collection_.seed_default_sources()
    var_6 = "'. Valid options: "
    assert var_6 == "'. Valid options: "
    var_7 = "<V"
    assert var_7 == "<V"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=None,
        source_type="R",
        status=var_7,
        new_count=var_4,
        error_message=-2602,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_10 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_11 = "&%HA`M"
    assert var_11 == "&%HA`M"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=var_10,
        source_type=var_11,
        status=(),
        error_message=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_13 = True
    assert var_13 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_13)
    var_15 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    data_collection_.seed_default_sources()
    var_20 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_21 = data_collection_.deduplicate_property_records(new_records=var_20)
    var_23 = var_21[1]
    assert var_23 == 0
    var_24 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_25 = "&%HA`M"
    assert var_25 == "&%HA`M"
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name=var_24,
        source_type=var_25,
        status=(),
        error_message=var_25,
    )
    assert var_26 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_27 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_27, data_collection_._PropertyHtmlParser)
    assert var_27.convert_charrefs is True
    assert var_27.scripting is False
    assert var_27.rawdata == ""
    assert var_27.lasttag == "???"
    assert var_27.interesting == re.compile("[&<]")
    assert var_27.cdata_elem is None
    assert var_27.lineno == 1
    assert var_27.offset == 0
    assert var_27.json_ld_blocks == []
    assert var_27.next_data_blocks == []
    assert var_27.html_records == []
    var_28 = "duplex"
    assert var_28 == "duplex"
    var_29 = var_27.handle_data(data=var_28)
    data_collection_.get_reliable_sources(manager=[], source_type=var_29)
    var_31 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_31, data_collection_._PropertyHtmlParser)
    assert var_31.convert_charrefs is True
    assert var_31.scripting is False
    assert var_31.rawdata == ""
    assert var_31.lasttag == "???"
    assert var_31.interesting == re.compile("[&<]")
    assert var_31.cdata_elem is None
    assert var_31.lineno == 1
    assert var_31.offset == 0
    assert var_31.json_ld_blocks == []
    assert var_31.next_data_blocks == []
    assert var_31.html_records == []
    var_32 = "duplex"
    assert var_32 == "duplex"
    var_31.handle_data(data=var_32)
    data_collection_.fetch_raw_collected_data(csv_path=b"\xaf\x91X\xf5")


@pytest.mark.xfail(strict=True)
def test_126():
    var_0 = data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "&%HA`M"
    assert var_1 == "&%HA`M"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_0,
        source_type=var_1,
        status=(),
        error_message=var_1,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.extract_collected_property_prices
    var_4 = -1
    assert var_4 == -1
    var_5 = "6-;`M\nl+:hCpiv-5g6"
    assert var_5 == "6-;`M\nl+:hCpiv-5g6"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_3,
        sources_succeeded=var_2,
        sources_failed=var_0,
        total_extracted=var_3,
        duplicates_skipped=var_3,
        new_records_collected=var_1,
        records_persisted=var_4,
        target_csv_path=None,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_6.sources_failed == []
    assert var_6.new_records_collected == "&%HA`M"
    assert var_6.records_persisted == -1
    assert var_6.target_csv_path is None
    assert var_6.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_6.__eq__(other=var_5)
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    var_12 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_12, data_collection_._PropertyHtmlParser)
    assert var_12.convert_charrefs is True
    assert var_12.scripting is False
    assert var_12.rawdata == ""
    assert var_12.lasttag == "???"
    assert var_12.interesting == re.compile("[&<]")
    assert var_12.cdata_elem is None
    assert var_12.lineno == 1
    assert var_12.offset == 0
    assert var_12.json_ld_blocks == []
    assert var_12.next_data_blocks == []
    assert var_12.html_records == []
    var_13 = "duplex"
    assert var_13 == "duplex"
    var_12.handle_data(data=var_13)
    var_15 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    data_collection_.fetch_raw_collected_data()
    var_20 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_20, data_collection_._PropertyHtmlParser)
    assert var_20.convert_charrefs is True
    assert var_20.scripting is False
    assert var_20.rawdata == ""
    assert var_20.lasttag == "???"
    assert var_20.interesting == re.compile("[&<]")
    assert var_20.cdata_elem is None
    assert var_20.lineno == 1
    assert var_20.offset == 0
    assert var_20.json_ld_blocks == []
    assert var_20.next_data_blocks == []
    assert var_20.html_records == []
    var_21 = "duplex"
    assert var_21 == "duplex"
    var_20.handle_data(data=var_21)
    var_23 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_24 = data_collection_.deduplicate_property_records(new_records=var_23)
    var_26 = var_24[1]
    assert var_26 == 0
    data_collection_.seed_default_sources()
    var_28 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_29 = "&%HA`M"
    assert var_29 == "&%HA`M"
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=var_28,
        source_type=var_29,
        status=(),
        error_message=var_29,
    )
    assert var_30 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_31 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_31, data_collection_._PropertyHtmlParser)
    assert var_31.convert_charrefs is True
    assert var_31.scripting is False
    assert var_31.rawdata == ""
    assert var_31.lasttag == "???"
    assert var_31.interesting == re.compile("[&<]")
    assert var_31.cdata_elem is None
    assert var_31.lineno == 1
    assert var_31.offset == 0
    assert var_31.json_ld_blocks == []
    assert var_31.next_data_blocks == []
    assert var_31.html_records == []
    var_32 = "duplex"
    assert var_32 == "duplex"
    var_33 = var_31.handle_data(data=var_32)
    data_collection_.get_reliable_sources(manager=[], source_type=var_33)
    var_35 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_36 = "&%HA`M"
    assert var_36 == "&%HA`M"
    var_37 = data_collection_.SourceCollectionStatus(
        source_id=var_36,
        source_name=var_35,
        source_type=var_36,
        status=(),
        error_message=var_36,
    )
    assert var_37 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_38 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_39 = data_collection_.deduplicate_property_records(new_records=var_38)
    var_41 = var_39[1]
    assert var_41 == 0
    data_collection_.seed_default_sources()
    var_43 = False
    assert var_43 is False
    var_44 = 1261.26
    assert var_44 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_45 = data_collection_.run_automated_collection(
        deduplicate=var_43, timeout=var_44
    )
    data_collection_.format_collection_report(result=var_45)
    data_collection_.run_automated_collection(
        manager="studiohbrighton",
        min_reliability=var_44,
        persist_to_properties_csv=var_43,
    )


@pytest.mark.xfail(strict=True)
def test_127():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_2 = "&%HA`M"
    assert var_2 == "&%HA`M"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_1,
        source_type=var_2,
        status=(),
        error_message=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = True
    assert var_4 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_4)
    var_6 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_6, data_collection_._PropertyHtmlParser)
    assert var_6.convert_charrefs is True
    assert var_6.scripting is False
    assert var_6.rawdata == ""
    assert var_6.lasttag == "???"
    assert var_6.interesting == re.compile("[&<]")
    assert var_6.cdata_elem is None
    assert var_6.lineno == 1
    assert var_6.offset == 0
    assert var_6.json_ld_blocks == []
    assert var_6.next_data_blocks == []
    assert var_6.html_records == []
    var_7 = "duplex"
    assert var_7 == "duplex"
    var_6.handle_data(data=var_7)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    data_collection_.seed_default_sources()
    var_14 = "'. Valid options: "
    assert var_14 == "'. Valid options: "
    var_15 = "<V"
    assert var_15 == "<V"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=None,
        source_type="R",
        status=var_15,
        new_count=var_12,
        error_message=-2602,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    var_17 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_18 = data_collection_.deduplicate_property_records(new_records=var_17)
    var_20 = var_18[1]
    assert var_20 == 0
    var_21 = data_collection_.seed_default_sources()
    var_22 = "cX[tA\n"
    assert var_22 == "cX[tA\n"
    var_23 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_23
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_22,
        source_name={"organization": "script", "status": 4279},
        source_type=var_23,
        status=False,
    )
    assert var_24 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_24.__eq__(other=var_21)
    var_26 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_27 = data_collection_.deduplicate_property_records(new_records=var_26)
    var_29 = var_27[1]
    assert var_29 == 0
    data_collection_.seed_default_sources()
    var_31 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_31, data_collection_._PropertyHtmlParser)
    assert var_31.convert_charrefs is True
    assert var_31.scripting is False
    assert var_31.rawdata == ""
    assert var_31.lasttag == "???"
    assert var_31.interesting == re.compile("[&<]")
    assert var_31.cdata_elem is None
    assert var_31.lineno == 1
    assert var_31.offset == 0
    assert var_31.json_ld_blocks == []
    assert var_31.next_data_blocks == []
    assert var_31.html_records == []
    var_32 = "duplex"
    assert var_32 == "duplex"
    var_31.handle_data(data=var_32)
    var_34 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_35 = data_collection_.deduplicate_property_records(new_records=var_34)
    var_37 = var_35[1]
    assert var_37 == 0
    data_collection_.fetch_raw_collected_data()
    var_39 = "(qvr"
    assert var_39 == "(qvr"
    var_40 = [var_1]
    data_collection_.DataSource(
        name=var_39,
        source_type=var_40,
        location=var_17,
        is_active=False,
        source_id=None,
        updated_at=var_15,
    )


@pytest.mark.xfail(strict=True)
def test_128():
    data_collection_.collect_from_registered_sources(deduplicate={})
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_3 = var_2[0]
    var_4 = var_2[1]
    assert var_4 == 0
    data_collection_.seed_default_sources()
    var_6 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_6, data_collection_._PropertyHtmlParser)
    assert var_6.convert_charrefs is True
    assert var_6.scripting is False
    assert var_6.rawdata == ""
    assert var_6.lasttag == "???"
    assert var_6.interesting == re.compile("[&<]")
    assert var_6.cdata_elem is None
    assert var_6.lineno == 1
    assert var_6.offset == 0
    assert var_6.json_ld_blocks == []
    assert var_6.next_data_blocks == []
    assert var_6.html_records == []
    var_7 = "duplex"
    assert var_7 == "duplex"
    var_6.handle_data(data=var_7)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    data_collection_.fetch_raw_collected_data()
    data_collection_.seed_default_sources()
    var_15 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    data_collection_.seed_default_sources()
    var_20 = "'. Valid options: "
    assert var_20 == "'. Valid options: "
    var_21 = "<V"
    assert var_21 == "<V"
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=None,
        source_type="R",
        status=var_21,
        new_count=var_18,
        error_message=-2602,
    )
    assert var_22 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_23 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_24 = data_collection_.deduplicate_property_records(new_records=var_23)
    var_26 = var_24[1]
    assert var_26 == 0
    var_27 = data_collection_.seed_default_sources()
    var_28 = "cX[tA\n"
    assert var_28 == "cX[tA\n"
    var_29 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_29
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name={"organization": "script", "status": 4279},
        source_type=var_29,
        status=False,
    )
    assert var_30 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_30.__eq__(other=var_27)
    var_32 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_33 = "&%HA`M"
    assert var_33 == "&%HA`M"
    var_34 = data_collection_.SourceCollectionStatus(
        source_id=var_33,
        source_name=var_32,
        source_type=var_33,
        status=(),
        error_message=var_33,
    )
    assert var_34 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_35 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_36 = data_collection_.deduplicate_property_records(new_records=var_35)
    var_38 = var_36[1]
    assert var_38 == 0
    data_collection_.extract_property_records(raw_payload=var_3, source=var_4)


@pytest.mark.xfail(strict=True)
def test_129():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    data_collection_.seed_default_sources()
    var_5 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_5, data_collection_._PropertyHtmlParser)
    assert var_5.convert_charrefs is True
    assert var_5.scripting is False
    assert var_5.rawdata == ""
    assert var_5.lasttag == "???"
    assert var_5.interesting == re.compile("[&<]")
    assert var_5.cdata_elem is None
    assert var_5.lineno == 1
    assert var_5.offset == 0
    assert var_5.json_ld_blocks == []
    assert var_5.next_data_blocks == []
    assert var_5.html_records == []
    var_6 = "duplex"
    assert var_6 == "duplex"
    var_5.handle_data(data=var_6)
    var_8 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0
    data_collection_.fetch_raw_collected_data()
    var_13 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_14 = data_collection_.deduplicate_property_records(new_records=var_13)
    var_16 = var_14[1]
    assert var_16 == 0
    data_collection_.seed_default_sources()
    var_18 = "'. Valid options: "
    assert var_18 == "'. Valid options: "
    var_19 = "<V"
    assert var_19 == "<V"
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=None,
        source_type="R",
        status=var_19,
        new_count=var_16,
        error_message=-2602,
    )
    assert var_20 == SourceCollectionStatus(
        source_id="'. Valid options: ",
        source_name=None,
        source_type="R",
        status="<V",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=-2602,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_21 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_21, data_collection_._PropertyHtmlParser)
    assert var_21.convert_charrefs is True
    assert var_21.scripting is False
    assert var_21.rawdata == ""
    assert var_21.lasttag == "???"
    assert var_21.interesting == re.compile("[&<]")
    assert var_21.cdata_elem is None
    assert var_21.lineno == 1
    assert var_21.offset == 0
    assert var_21.json_ld_blocks == []
    assert var_21.next_data_blocks == []
    assert var_21.html_records == []
    var_22 = "store_const &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past. &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_22
        == "store_const &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past. &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_21.handle_data(data=var_22)
    var_24 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_25 = data_collection_.deduplicate_property_records(new_records=var_24)
    var_27 = var_25[1]
    assert var_27 == 0
    var_28 = data_collection_.seed_default_sources()
    var_29 = "cX[tA\n"
    assert var_29 == "cX[tA\n"
    var_30 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_30
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name={"organization": "script", "status": 4279},
        source_type=var_30,
        status=False,
    )
    assert var_31 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    var_31.__eq__(other=var_28)
    var_33 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_33, data_collection_._PropertyHtmlParser)
    assert var_33.convert_charrefs is True
    assert var_33.scripting is False
    assert var_33.rawdata == ""
    assert var_33.lasttag == "???"
    assert var_33.interesting == re.compile("[&<]")
    assert var_33.cdata_elem is None
    assert var_33.lineno == 1
    assert var_33.offset == 0
    assert var_33.json_ld_blocks == []
    assert var_33.next_data_blocks == []
    assert var_33.html_records == []
    var_34 = "duplex"
    assert var_34 == "duplex"
    var_33.handle_data(data=var_34)
    var_36 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_37 = data_collection_.deduplicate_property_records(new_records=var_36)
    var_39 = var_37[1]
    assert var_39 == 0
    data_collection_.fetch_raw_collected_data()
    data_collection_.seed_default_sources()
    var_42 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_43 = data_collection_.deduplicate_property_records(new_records=var_42)
    var_45 = var_43[1]
    assert var_45 == 0
    data_collection_.seed_default_sources()
    var_47 = False
    assert var_47 is False
    var_48 = 1261.26
    assert var_48 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_49 = data_collection_.run_automated_collection(
        deduplicate=var_47, timeout=var_48
    )
    data_collection_.format_collection_report(result=var_49)
    var_51 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_52 = "&%HA`M"
    assert var_52 == "&%HA`M"
    var_53 = data_collection_.SourceCollectionStatus(
        source_id=var_52,
        source_name=var_51,
        source_type=var_52,
        status=(),
        error_message=var_52,
    )
    assert var_53 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_54 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_54, data_collection_._PropertyHtmlParser)
    assert var_54.convert_charrefs is True
    assert var_54.scripting is False
    assert var_54.rawdata == ""
    assert var_54.lasttag == "???"
    assert var_54.interesting == re.compile("[&<]")
    assert var_54.cdata_elem is None
    assert var_54.lineno == 1
    assert var_54.offset == 0
    assert var_54.json_ld_blocks == []
    assert var_54.next_data_blocks == []
    assert var_54.html_records == []
    var_55 = "duplex"
    assert var_55 == "duplex"
    var_56 = var_54.handle_data(data=var_55)
    data_collection_.get_reliable_sources(manager=[], source_type=var_56)
    var_58 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_59 = "&%HA`M"
    assert var_59 == "&%HA`M"
    var_60 = data_collection_.SourceCollectionStatus(
        source_id=var_59,
        source_name=var_58,
        source_type=var_59,
        status=(),
        error_message=var_59,
    )
    assert var_60 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_61 = lambda *args, **kwargs: "C-,GC]2Yq~.Z"
    var_62 = True
    assert var_62 is True
    data_collection_.extract_collected_property_prices(
        target_csv_path=var_61, persist=var_62
    )


@pytest.mark.xfail(strict=True)
def test_130():
    var_0 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    assert data_collection_.OPTIONAL_PROPERTY_CSV_FIELDS == ("area_sqm", "floor_area")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.deduplicate_property_records(new_records=var_0)
    var_3 = var_1[1]
    assert var_3 == 0
    var_4 = data_collection_.seed_default_sources()
    var_5 = "cX[tA\n"
    assert var_5 == "cX[tA\n"
    var_6 = "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_6
        == "&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name={"organization": "script", "status": 4279},
        source_type=var_6,
        status=False,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="cX[tA\n",
        source_name={"organization": "script", "status": 4279},
        source_type="&%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past.",
        status=False,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_14 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_14, data_collection_._PropertyHtmlParser)
    assert var_14.convert_charrefs is True
    assert var_14.scripting is False
    assert var_14.rawdata == ""
    assert var_14.lasttag == "???"
    assert var_14.interesting == re.compile("[&<]")
    assert var_14.cdata_elem is None
    assert var_14.lineno == 1
    assert var_14.offset == 0
    assert var_14.json_ld_blocks == []
    assert var_14.next_data_blocks == []
    assert var_14.html_records == []
    var_15 = "duplex"
    assert var_15 == "duplex"
    var_14.handle_data(data=var_15)
    var_17 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_18 = data_collection_.deduplicate_property_records(new_records=var_17)
    var_20 = var_18[1]
    assert var_20 == 0
    var_21 = data_collection_.fetch_raw_collected_data()
    var_22 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_23 = data_collection_.deduplicate_property_records(new_records=var_22)
    var_25 = var_23[1]
    assert var_25 == 0
    data_collection_.seed_default_sources()
    var_27 = False
    assert var_27 is False
    var_28 = 1261.26
    assert var_28 == pytest.approx(1261.26, abs=0.01, rel=0.01)
    var_29 = data_collection_.run_automated_collection(
        deduplicate=var_27, timeout=var_28
    )
    data_collection_.format_collection_report(result=var_29)
    var_31 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_32 = "&%HA`M"
    assert var_32 == "&%HA`M"
    var_33 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=var_31,
        source_type=var_32,
        status=(),
        error_message=var_32,
    )
    assert var_33 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_34 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_34, data_collection_._PropertyHtmlParser)
    assert var_34.convert_charrefs is True
    assert var_34.scripting is False
    assert var_34.rawdata == ""
    assert var_34.lasttag == "???"
    assert var_34.interesting == re.compile("[&<]")
    assert var_34.cdata_elem is None
    assert var_34.lineno == 1
    assert var_34.offset == 0
    assert var_34.json_ld_blocks == []
    assert var_34.next_data_blocks == []
    assert var_34.html_records == []
    var_35 = "store_const &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past. &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    assert (
        var_35
        == "store_const &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past. &%ha`mg&%ha`mgscriptgAll selected dates/times for a one-time schedule are already in the past."
    )
    var_34.handle_data(data=var_35)
    var_37 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_38 = "&%HA`M"
    assert var_38 == "&%HA`M"
    var_39 = data_collection_.SourceCollectionStatus(
        source_id=var_38,
        source_name=var_37,
        source_type=var_38,
        status=(),
        error_message=var_38,
    )
    assert var_39 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_40 = data_collection_.extract_collected_property_prices
    var_41 = -1
    assert var_41 == -1
    var_42 = "6-;`M\nl+:hCpiv-5g6"
    assert var_42 == "6-;`M\nl+:hCpiv-5g6"
    var_43 = data_collection_.CollectionResult(
        sources_evaluated=var_40,
        sources_processed=var_40,
        sources_succeeded=var_39,
        sources_failed=var_37,
        total_extracted=var_40,
        duplicates_skipped=var_40,
        new_records_collected=var_38,
        records_persisted=var_41,
        target_csv_path=None,
        collected_at=var_42,
    )
    assert isinstance(var_43, data_collection_.CollectionResult)
    assert var_43.sources_succeeded == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    assert var_43.sources_failed == []
    assert var_43.new_records_collected == "&%HA`M"
    assert var_43.records_persisted == -1
    assert var_43.target_csv_path is None
    assert var_43.collected_at == "6-;`M\nl+:hCpiv-5g6"
    assert var_43.source_statuses == []
    assert var_43.collected_records == []
    var_43.__eq__(other=var_42)
    var_45 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=None, deduplicate={-1173.99}
    )
    var_46 = data_collection_.deduplicate_property_records(new_records=var_45)
    var_47 = var_46[0]
    var_48 = var_46[1]
    assert var_48 == 0
    data_collection_.seed_default_sources()
    data_collection_.collect_from_registered_sources(deduplicate={})
    var_51 = data_collection_.collect_from_registered_sources(deduplicate={})
    var_52 = "&%HA`M"
    assert var_52 == "&%HA`M"
    var_53 = data_collection_.SourceCollectionStatus(
        source_id=var_52,
        source_name=var_51,
        source_type=var_52,
        status=(),
        error_message=var_52,
    )
    assert var_53 == SourceCollectionStatus(
        source_id="&%HA`M",
        source_name=[],
        source_type="&%HA`M",
        status=(),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="&%HA`M",
    )
    var_54 = True
    assert var_54 is True
    data_collection_.run_automated_collection(persist_to_properties_csv=var_54)
    data_collection_.extract_collected_property_specifications(
        source_csv_path=var_21, target_csv_path=var_47
    )
