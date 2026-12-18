# ==============================================================================
# File: test/white_box/test_data_collection.py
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
        x = 1797625925696592300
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
    _pynguin_random.seed(1797625925696592300)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797625925696592300)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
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
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_11.handle_data(data=[])


@pytest.mark.xfail(strict=True)
def test_1():
    var_0 = data_collection_.extract_property_records
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.collect_records_from_source(source=["Yb\nY"], fetch_fn=var_0)


def test_2():
    var_34 = dict
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_34)


@pytest.mark.xfail(strict=True)
def test_3():
    data_collection_.fetch_raw_collected_data(
        csv_path="3\x0c]A\r7JIse~4m$97R", min_reliability=3099.34
    )
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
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
    data_collection_.get_reliable_sources()
    data_collection_.fetch_raw_collected_data()
    data_collection_.collect_from_csv_source(source="Uo\\Jc]*T;[hGxi%")


def test_4():
    data_collection_.run_automated_collection(deduplicate=False, fetch_fn=None)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.generate_mock_collected_properties()
    var_14 = "h,BiV"
    assert var_14 == "h,BiV"
    var_15 = "!x,"
    assert var_15 == "!x,"
    var_16 = dict
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_14,
        source_type=var_14,
        status=var_15,
        extracted_count=var_16,
        new_count=var_15,
        duplicates_skipped={
            "Name": "s.J&U\x0bFNc|{/",
            "numberofbathroomstotal": True,
            "%d-%m-%Y": 981.55,
        },
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_id == "h,BiV"
    assert var_17.source_name == "h,BiV"
    assert var_17.source_type == "h,BiV"
    assert var_17.status == "!x,"
    assert var_17.new_count == "!x,"
    assert var_17.duplicates_skipped == {
        "Name": "s.J&U\x0bFNc|{/",
        "numberofbathroomstotal": True,
        "%d-%m-%Y": 981.55,
    }
    assert var_17.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_17.__eq__(other=["8m\\"])


def test_5():
    data_collection_.get_reliable_sources()
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


@pytest.mark.xfail(strict=True)
def test_6():
    var_12 = int
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.collect_records_from_source(source=var_12)


@pytest.mark.xfail(strict=True)
def test_7():
    data_collection_.extract_collected_property_locations(
        source_csv_path=b"\xf1b\xd8E\xd4/\xdd.u\x04\xd2\xb2\x12\x1a\xd7\xff|`",
        target_csv_path=None,
        include_component_columns=complex(2373.1, -1523.7076),
    )


@pytest.mark.xfail(strict=True)
def test_8():
    data_collection_.extract_collected_property_specifications(
        source_csv_path=50, target_csv_path=[]
    )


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
    var_1 = "(ED"
    assert var_1 == "(ED"
    var_0.handle_endtag(tag=var_1)
    var_30 = "m#n^#8^\\C\rsG\tjANl]"
    assert var_30 == "m#n^#8^\\C\rsG\tjANl]"
    var_28 = True
    assert var_28 is True


@pytest.mark.xfail(strict=True)
def test_10():
    data_collection_.import_csv_properties(file_path=None)


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = data_collection_.extract_property_records
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_10 = "^:Nkv T1a8r5V"
    assert var_10 == "^:Nkv T1a8r5V"
    data_collection_.generate_mock_collected_properties()
    var_11 = "\x0bt;,^JfcQh\x0bo4_"
    assert var_11 == "\x0bt;,^JfcQh\x0bo4_"
    var_12 = 1
    assert var_12 == 1
    var_13 = data_collection_.SourceCollectionStatus(
        source_id='2:XnAMYn"k|{\r{_x',
        source_name=var_10,
        source_type=var_11,
        status=[],
        extracted_count=var_12,
        error_message=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id='2:XnAMYn"k|{\r{_x',
        source_name="^:Nkv T1a8r5V",
        source_type="\x0bt;,^JfcQh\x0bo4_",
        status=[],
        extracted_count=1,
        new_count=0,
        duplicates_skipped=0,
        error_message=1,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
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
    assert var_15.html_records == []
    var_15.handle_data(data=var_0)
    data_collection_.extract_collected_property_prices()


@pytest.mark.xfail(strict=True)
def test_12():
    var_1 = -309
    assert var_1 == -309
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.deduplicate_property_records(
        new_records=[], existing_records=complex(244.92, 356.6441)
    )


def test_13():
    data_collection_.run_automated_collection(deduplicate=False, fetch_fn=None)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_14():
    data_collection_.run_automated_collection()
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=5)


@pytest.mark.xfail(strict=True)
def test_15():
    data_collection_.get_reliable_sources()
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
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
    data_collection_.fetch_raw_collected_data()
    data_collection_.generate_mock_collected_properties(
        manager={"Failure '": 'y_NrG9d"TA%0"0O(L', "Saved schedule '": True}
    )


def test_16():
    data_collection_.extract_property_records(raw_payload={})
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_11 = 0
    assert var_11 == 0
    var_12 = 5
    assert var_12 == 5
    var_13 = 902
    assert var_13 == 902
    var_14 = lambda *args, **kwargs: []
    var_15 = 1
    assert var_15 == 1
    var_16 = 1
    assert var_16 == 1
    var_17 = data_collection_.CollectionResult(
        sources_evaluated=var_11,
        sources_processed=var_12,
        sources_succeeded=var_13,
        sources_failed=var_12,
        total_extracted=var_14,
        duplicates_skipped=var_14,
        new_records_collected=var_15,
        records_persisted=var_16,
        target_csv_path=-3824.1,
        collected_at=var_12,
        collected_records=3696,
    )
    assert isinstance(var_17, data_collection_.CollectionResult)
    assert var_17.sources_evaluated == 0
    assert var_17.sources_processed == 5
    assert var_17.sources_succeeded == 902
    assert var_17.sources_failed == 5
    assert var_17.new_records_collected == 1
    assert var_17.records_persisted == 1
    assert var_17.target_csv_path == pytest.approx(-3824.1, abs=0.01, rel=0.01)
    assert var_17.collected_at == 5
    assert var_17.source_statuses == []
    assert var_17.collected_records == 3696


def test_17():
    var_12 = list
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=var_12)


@pytest.mark.xfail(strict=True)
def test_18():
    data_collection_.deduplicate_property_records(new_records=b"\xff7\x90\xf7")


def test_19():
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
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_14 = data_collection_.fetch_raw_collected_data
    var_15 = 270
    assert var_15 == 270
    var_16 = 221
    assert var_16 == 221
    var_17 = data_collection_.CollectionResult(
        sources_evaluated=var_14,
        sources_processed=var_8,
        sources_succeeded=var_15,
        sources_failed=var_15,
        total_extracted=var_15,
        duplicates_skipped=var_16,
        new_records_collected=var_15,
        records_persisted=True,
        target_csv_path=var_16,
        collected_at=var_15,
    )
    assert isinstance(var_17, data_collection_.CollectionResult)
    assert isinstance(var_17.sources_processed, data_collection_._PropertyHtmlParser)
    assert var_17.sources_succeeded == 270
    assert var_17.sources_failed == 270
    assert var_17.total_extracted == 270
    assert var_17.duplicates_skipped == 221
    assert var_17.new_records_collected == 270
    assert var_17.records_persisted is True
    assert var_17.target_csv_path == 221
    assert var_17.collected_at == 270
    assert var_17.source_statuses == []
    assert var_17.collected_records == []
    data_collection_.format_collection_report(result=var_17)


@pytest.mark.xfail(strict=True)
def test_20():
    data_collection_.run_automated_collection(
        persist_to_properties_csv=complex(2297.95546, -607.9),
        target_csv_path=complex(-1848.163, 120.177611),
        fetch_fn=[1729.72],
    )


@pytest.mark.xfail(strict=True)
def test_21():
    data_collection_.run_automated_collection(manager=1190.98, source_type=3)


@pytest.mark.xfail(strict=True)
def test_22():
    var_13 = object
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=var_13, target_csv_path=var_13
    )


@pytest.mark.xfail(strict=True)
def test_23():
    var_14 = "SCRIPt"
    assert var_14 == "SCRIPt"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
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
    assert var_20.html_records == []
    var_20.handle_endtag(tag=var_14)
    var_18 = data_collection_.run_automated_collection(manager=None)
    var_19 = var_18.__eq__(other=var_18)
    assert var_19 is True
    var_15 = True
    assert var_15 is True
    data_collection_.collect_from_registered_sources(
        manager=None, min_reliability=(2384.55,)
    )
