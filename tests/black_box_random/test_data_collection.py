# ==============================================================================
# File: test/black_box/test_data_collection.py
# Purpose: Pynguin black-box random tests (--algorithm RANDOM) for src/data_collection.py.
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
        x = 99
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
import sys
import src.data_collection

data_collection_ = sys.modules["src.data_collection"]
import re
from src.data_collection import SourceCollectionStatus


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(99)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(99)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    data_collection_.extract_property_records(raw_payload=(-1012,))
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_2():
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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )


def test_3():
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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_0.handle_data(data=set())


def test_4():
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_1.html_records == []
    var_1.handle_starttag(
        tag="Upload and import property records from a CSV file.515--description5ID:          ",
        attrs=(),
    )


def test_5():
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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
    var_2 = data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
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
    assert var_3.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_5.html_records == []
    var_5.handle_starttag(
        tag="Upload and import property records from a CSV file.515--description5ID:          ",
        attrs=(),
    )
    var_7 = "show"
    assert var_7 == "show"
    var_8 = "l."
    assert var_8 == "l."
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_7, source_name=var_7, source_type=var_2, status=var_8
    )
    assert var_9 == SourceCollectionStatus(
        source_id="show",
        source_name="show",
        source_type=[],
        status="l.",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_9.__eq__(other=var_7)


def test_6():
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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_3 = "city.upload and import property records from a csv file.515--description5id:          "
    assert (
        var_3
        == "city.upload and import property records from a csv file.515--description5id:          "
    )
    var_0.handle_endtag(tag=var_3)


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
    assert var_0.html_records == []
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
    assert var_1.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_1.handle_data(data=set())
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_6.html_records == []
    var_6.handle_starttag(
        tag="Upload and import property records from a CSV file.515--description5ID:          ",
        attrs=(),
    )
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
    assert var_8.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_12.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_15 = "city.upload and import property records from a csv file.515--description5id:          "
    assert (
        var_15
        == "city.upload and import property records from a csv file.515--description5id:          "
    )
    var_12.handle_endtag(tag=var_15)
    var_17 = (
        lambda *args, **kwargs: "url8upload and import property records from a csv file.515--description5id:          8script8Records Extracted  : "
    )
    data_collection_.extract_property_records(raw_payload=var_17)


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
    assert var_0.html_records == []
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
    assert var_1.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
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
    assert var_4.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_7 = "city.upload and import property records from a csv file.515--description5id:          "
    assert (
        var_7
        == "city.upload and import property records from a csv file.515--description5id:          "
    )
    var_4.handle_endtag(tag=var_7)
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_11.html_records == []
    var_11.handle_starttag(
        tag="Upload and import property records from a CSV file.515--description5ID:          ",
        attrs=(),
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
    assert var_13.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_13.handle_data(data=set())
    var_17 = -262
    assert var_17 == -262
    var_18 = 1422
    assert var_18 == 1422
    var_19 = lambda *args, **kwargs: False
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=var_17,
        sources_processed=var_18,
        sources_succeeded=var_0,
        sources_failed=var_18,
        total_extracted=var_19,
        duplicates_skipped=var_17,
        new_records_collected=var_17,
        records_persisted=-2093,
        target_csv_path=var_1,
        collected_at=var_7,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_evaluated == -262
    assert var_20.sources_processed == 1422
    assert isinstance(var_20.sources_succeeded, data_collection_._PropertyHtmlParser)
    assert var_20.sources_failed == 1422
    assert var_20.duplicates_skipped == -262
    assert var_20.new_records_collected == -262
    assert var_20.records_persisted == -2093
    assert isinstance(var_20.target_csv_path, data_collection_._PropertyHtmlParser)
    assert (
        var_20.collected_at
        == "city.upload and import property records from a csv file.515--description5id:          "
    )
    assert var_20.source_statuses == []
    assert var_20.collected_records == []


def test_9():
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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    data_collection_.generate_mock_collected_properties()


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = set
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
def test_11():
    var_0 = 1066
    assert var_0 == 1066
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = -579
    assert var_1 == -579
    var_2 = data_collection_._PropertyHtmlParser
    var_3 = 3
    assert var_3 == 3
    var_4 = 1327
    assert var_4 == 1327
    var_5 = "PNRL'bn4L}"
    assert var_5 == "PNRL'bn4L}"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_0,
        sources_failed=var_2,
        total_extracted=var_3,
        duplicates_skipped=var_0,
        new_records_collected=var_4,
        records_persisted={"fiB"},
        target_csv_path={
            ", failed: ": "Select an option (1-8): ",
            "data_sources.json": -1,
        },
        collected_at=var_5,
        source_statuses=var_1,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == 1066
    assert var_6.sources_processed == -579
    assert var_6.sources_succeeded == 1066
    assert var_6.total_extracted == 3
    assert var_6.duplicates_skipped == 1066
    assert var_6.new_records_collected == 1327
    assert var_6.records_persisted == {"fiB"}
    assert var_6.target_csv_path == {
        ", failed: ": "Select an option (1-8): ",
        "data_sources.json": -1,
    }
    assert var_6.collected_at == "PNRL'bn4L}"
    assert var_6.source_statuses == -579
    assert var_6.collected_records == []
    data_collection_.format_collection_report(result=var_6)


@pytest.mark.xfail(strict=True)
def test_12():
    data_collection_.extract_property_records(raw_payload=481.5, source=0.5)


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = True
    assert var_0 is True
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.import_csv_properties(
        file_path=(0.0, True, False),
        target_csv_path=complex(-146.633, 2121.459748),
        persist=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_14():
    var_0 = data_collection_.run_automated_collection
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


def test_15():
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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_0.handle_data(data=var_0)


@pytest.mark.xfail(strict=True)
def test_16():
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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_0.handle_data(data=set())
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
    assert var_4.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_6.html_records == []
    var_6.handle_starttag(
        tag="Upload and import property records from a CSV file.515--description5ID:          ",
        attrs=(),
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_9.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    data_collection_.deduplicate_property_records(new_records=("LwE.5-O2Ckg1A*",))


@pytest.mark.xfail(strict=True)
def test_17():
    data_collection_.collect_from_csv_source(source=750)


@pytest.mark.xfail(strict=True)
def test_18():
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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
    var_2 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_2, data_collection_._PropertyHtmlParser)
    assert var_2.convert_charrefs is True
    assert var_2.scripting is False
    assert var_2.rawdata == ""
    assert var_2.lasttag == "???"
    assert var_2.interesting == re.compile("[&<]")
    assert var_2.cdata_elem is None
    assert var_2.lineno == 1
    assert var_2.offset == 0
    assert var_2.json_ld_blocks == []
    assert var_2.html_records == []
    var_2.handle_starttag(
        tag="Upload and import property records from a CSV file.515--description5ID:          ",
        attrs=(),
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_5.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_5.handle_data(data=set())
    var_9 = data_collection_.DataSourceManager()
    assert (
        f"{type(var_9).__module__}.{type(var_9).__qualname__}"
        == "src.data_sources.DataSourceManager"
    )
    assert (
        f"{type(var_9.repository).__module__}.{type(var_9.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_10 = "script/Source identifier must be a non-empty string."
    assert var_10 == "script/Source identifier must be a non-empty string."
    var_11 = "script:listing_id"
    assert var_11 == "script:listing_id"
    var_9.add_source(name=var_10, source_type=-1335, location=var_11)


@pytest.mark.xfail(strict=True)
def test_19():
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_1.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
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
    assert var_4.html_records == []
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
    assert var_5.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_8 = "city.upload and import property records from a csv file.515--description5id:          "
    assert (
        var_8
        == "city.upload and import property records from a csv file.515--description5id:          "
    )
    var_5.handle_endtag(tag=var_8)
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_11.html_records == []
    var_11.handle_starttag(
        tag="Upload and import property records from a CSV file.515--description5ID:          ",
        attrs=(),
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
    assert var_13.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_13.handle_data(data=set())
    data_collection_.run_automated_collection(min_reliability="O\x0cq8.zW\t!")


@pytest.mark.xfail(strict=True)
def test_20():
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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_0.handle_data(data=set())
    var_4 = data_collection_.DataSourceManager()
    assert (
        f"{type(var_4).__module__}.{type(var_4).__qualname__}"
        == "src.data_sources.DataSourceManager"
    )
    assert (
        f"{type(var_4.repository).__module__}.{type(var_4.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_5 = "nh\x0c_Am{Rd"
    assert var_5 == "nh\x0c_Am{Rd"
    var_4.get_source(identifier=var_5)


@pytest.mark.xfail(strict=True)
def test_21():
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
    assert var_0.html_records == []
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
    assert var_1.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_1.handle_data(data=set())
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
    assert var_5.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_10.html_records == []
    var_10.handle_starttag(
        tag="Upload and import property records from a CSV file.515--description5ID:          ",
        attrs=(),
    )
    data_collection_.get_reliable_sources(min_reliability=(1.0,))


@pytest.mark.xfail(strict=True)
def test_22():
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_1.html_records == []
    var_2 = var_1.handle_starttag(
        tag="Upload and import property records from a CSV file.515--description5ID:          ",
        attrs=(),
    )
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
    assert var_3.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_3.handle_data(data=set())
    data_collection_.format_collection_report(result=var_2)


@pytest.mark.xfail(strict=True)
def test_23():
    data_collection_.extract_property_records(raw_payload=(-1012,))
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
    assert var_1.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_4 = "city.upload and import property records from a csv file.515--description5id:          "
    assert (
        var_4
        == "city.upload and import property records from a csv file.515--description5id:          "
    )
    var_1.handle_endtag(tag=var_4)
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
    assert var_6.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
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
    assert var_9.html_records == []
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
    assert var_10.html_records == []
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_10.handle_data(data=set())
    data_collection_.get_reliable_sources(manager=complex(-1074.0, -3416.7077))


@pytest.mark.xfail(strict=True)
def test_24():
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
    assert var_0.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=(-1012,))
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv="Update an existing data source.)--storage)house"
    )
    var_0.handle_data(data=set())
    var_4 = lambda *args, **kwargs: []
    data_collection_.import_csv_properties(file_path=345, persist=var_4)
