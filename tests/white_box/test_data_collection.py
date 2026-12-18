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
        x = 1797611885620424600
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
from src.data_collection import CollectionResult


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1797611885620424600)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797611885620424600)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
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


def test_1():
    data_collection_.run_automated_collection(
        manager=None, persist_to_properties_csv=False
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


def test_2():
    data_collection_.extract_property_records(raw_payload=["-wCWoxWD\t"])
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_3():
    data_collection_.extract_property_records(raw_payload=1316.13)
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
def test_4():
    var_4 = lambda *args, **kwargs: []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=var_4)
    var_6 = "\\u1%sA\rQ,*?t;,7#_"
    assert var_6 == "\\u1%sA\rQ,*?t;,7#_"
    var_7 = 'Iw"(moeCqvs1'
    assert var_7 == 'Iw"(moeCqvs1'
    data_collection_.collect_from_registered_sources()
    var_19 = -207.35
    assert var_19 == pytest.approx(-207.35, abs=0.01, rel=0.01)
    data_collection_.run_automated_collection(
        manager=[":8", '<N-3g;Q.vB"', -2558],
        min_reliability=var_19,
        target_csv_path=[1669.66],
        fetch_fn=2,
    )


def test_5():
    data_collection_.collect_from_registered_sources(manager=None)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_6():
    data_collection_.fetch_raw_collected_data(manager={"XH/o", "sig:rtownhouse"})
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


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


@pytest.mark.xfail(strict=True)
def test_8():
    data_collection_.import_csv_properties(file_path=b"l8\x98V\xd0")


@pytest.mark.xfail(strict=True)
def test_9():
    data_collection_.extract_property_records(raw_payload=["-wCWoxWD\t"])
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.get_reliable_sources()
    var_4 = data_collection_.fetch_raw_collected_data(
        manager=False, include_registered_csv_sources=True
    )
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
    var_5.handle_endtag(tag="S1")
    data_collection_.extract_property_records(raw_payload=lambda *args, **kwargs: 1000)
    var_8 = "18.;(?]>5w&P]8H"
    assert var_8 == "18.;(?]>5w&P]8H"
    var_9 = "\n    Read and validate property records from an uploaded CSV file.\n    Raises InvalidCsvFileError if the file is invalid, unreadable, or missing required columns.\n    MIdentify, extract, and store property prices from collected property data."
    assert (
        var_9
        == "\n    Read and validate property records from an uploaded CSV file.\n    Raises InvalidCsvFileError if the file is invalid, unreadable, or missing required columns.\n    MIdentify, extract, and store property prices from collected property data."
    )
    var_16 = lambda *args, **kwargs: [-43, 4678, -1499.87]
    data_collection_.extract_collected_property_prices(
        source_csv_path=var_4, target_csv_path=var_9, persist=var_16
    )


def test_10():
    var_24 = True
    assert var_24 is True
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_25 = False
    assert var_25 is False
    data_collection_.run_automated_collection(
        persist_to_properties_csv=var_24, deduplicate=var_25
    )


@pytest.mark.xfail(strict=True)
def test_11():
    data_collection_.extract_property_records(raw_payload=["-wCWoxWD\t"])
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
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
    var_5.handle_endtag(tag="S1")
    data_collection_.deduplicate_property_records(new_records=-133)


@pytest.mark.xfail(strict=True)
def test_12():
    var_3 = -3809
    assert var_3 == -3809
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_7 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_7, data_collection_._PropertyHtmlParser)
    assert var_7.convert_charrefs is True
    assert var_7.scripting is False
    assert var_7.rawdata == ""
    assert var_7.lasttag == "???"
    assert var_7.interesting == re.compile("[&<]")
    assert var_7.cdata_elem is None
    assert var_7.lineno == 1
    assert var_7.offset == 0
    assert var_7.json_ld_blocks == []
    assert var_7.html_records == []
    var_8 = "\t\x0c*\x0c+"
    assert var_8 == "\t\x0c*\x0c+"
    data_collection_.deduplicate_property_records(
        new_records=[-1502, var_7], existing_records=var_8
    )


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = ("n8S1))",)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=var_0)
    var_4 = lambda *args, **kwargs: []
    data_collection_.extract_property_records(raw_payload=var_4)
    var_7 = 'Iw"(moeCqvs1'
    assert var_7 == 'Iw"(moeCqvs1'
    var_8 = -1124
    assert var_8 == -1124
    var_37 = 2606
    assert var_37 == 2606
    var_38 = "o<9:M~lZr|:\r"
    assert var_38 == "o<9:M~lZr|:\r"
    data_collection_.get_reliable_sources()
    data_collection_.fetch_raw_collected_data(csv_path=complex(2003.161, -3828.8447106))


def test_14():
    data_collection_.extract_property_records(raw_payload=complex(187.6, -2905.9049))
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_7 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_7, data_collection_._PropertyHtmlParser)
    assert var_7.convert_charrefs is True
    assert var_7.scripting is False
    assert var_7.rawdata == ""
    assert var_7.lasttag == "???"
    assert var_7.interesting == re.compile("[&<]")
    assert var_7.cdata_elem is None
    assert var_7.lineno == 1
    assert var_7.offset == 0
    assert var_7.json_ld_blocks == []
    assert var_7.html_records == []
    var_8 = '4!7"\\"'
    assert var_8 == '4!7"\\"'
    var_7.handle_data(data=var_8)


@pytest.mark.xfail(strict=True)
def test_15():
    data_collection_.extract_property_records(
        raw_payload=3756.69, source=b"\xb3\x15\xec\x13/\x15UY\x9b\x1ew"
    )


def test_16():
    var_18 = data_collection_.generate_mock_collected_properties()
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
        new_records=var_18, ignored_urls=var_18
    )
    var_28 = -1540
    assert var_28 == -1540


def test_17():
    data_collection_.generate_mock_collected_properties()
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
def test_18():
    var_7 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_7, data_collection_._PropertyHtmlParser)
    assert var_7.convert_charrefs is True
    assert var_7.scripting is False
    assert var_7.rawdata == ""
    assert var_7.lasttag == "???"
    assert var_7.interesting == re.compile("[&<]")
    assert var_7.cdata_elem is None
    assert var_7.lineno == 1
    assert var_7.offset == 0
    assert var_7.json_ld_blocks == []
    assert var_7.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_8 = "\t\x0c*\x0c+"
    assert var_8 == "\t\x0c*\x0c+"
    data_collection_.extract_collected_property_locations()


@pytest.mark.xfail(strict=True)
def test_19():
    data_collection_.generate_mock_collected_properties(count=-687, manager=3)


@pytest.mark.xfail(strict=True)
def test_20():
    data_collection_.extract_property_records(raw_payload=["-wCWoxWD\t"])
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.get_reliable_sources()
    data_collection_.fetch_raw_collected_data(
        manager=False, include_registered_csv_sources=True
    )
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
    var_5.handle_endtag(tag="S1")
    data_collection_.deduplicate_property_records(new_records=-133)


@pytest.mark.xfail(strict=True)
def test_21():
    data_collection_.generate_mock_collected_properties(count=2160, manager=None)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_26 = -2702.23
    assert var_26 == pytest.approx(-2702.23, abs=0.01, rel=0.01)
    data_collection_.run_automated_collection(deduplicate=True)
    var_28 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_28, data_collection_._PropertyHtmlParser)
    assert var_28.convert_charrefs is True
    assert var_28.scripting is False
    assert var_28.rawdata == ""
    assert var_28.lasttag == "???"
    assert var_28.interesting == re.compile("[&<]")
    assert var_28.cdata_elem is None
    assert var_28.lineno == 1
    assert var_28.offset == 0
    assert var_28.json_ld_blocks == []
    assert var_28.html_records == []
    var_29 = "Extract and report locations without writing changes to CSV."
    assert var_29 == "Extract and report locations without writing changes to CSV."
    var_28.handle_starttag(tag=var_29, attrs=var_26)


@pytest.mark.xfail(strict=True)
def test_22():
    var_7 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_7, data_collection_._PropertyHtmlParser)
    assert var_7.convert_charrefs is True
    assert var_7.scripting is False
    assert var_7.rawdata == ""
    assert var_7.lasttag == "???"
    assert var_7.interesting == re.compile("[&<]")
    assert var_7.cdata_elem is None
    assert var_7.lineno == 1
    assert var_7.offset == 0
    assert var_7.json_ld_blocks == []
    assert var_7.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_8 = "\t\x0c*\x0c+"
    assert var_8 == "\t\x0c*\x0c+"
    var_14 = 5074
    assert var_14 == 5074
    var_15 = 0
    assert var_15 == 0
    var_16 = data_collection_.CollectionResult(
        sources_evaluated=var_14,
        sources_processed=[-1919.68],
        sources_succeeded=var_14,
        sources_failed=var_14,
        total_extracted=var_14,
        duplicates_skipped=var_14,
        new_records_collected=var_8,
        records_persisted=var_15,
        target_csv_path=var_7,
        collected_at=var_8,
        source_statuses=5786.33,
    )
    assert isinstance(var_16, data_collection_.CollectionResult)
    assert var_16.sources_evaluated == 5074
    assert var_16.sources_processed == [-1919.68]
    assert var_16.sources_succeeded == 5074
    assert var_16.sources_failed == 5074
    assert var_16.total_extracted == 5074
    assert var_16.duplicates_skipped == 5074
    assert var_16.new_records_collected == "\t\x0c*\x0c+"
    assert var_16.records_persisted == 0
    assert isinstance(var_16.target_csv_path, data_collection_._PropertyHtmlParser)
    assert var_16.collected_at == "\t\x0c*\x0c+"
    assert var_16.source_statuses == pytest.approx(5786.33, abs=0.01, rel=0.01)
    assert var_16.collected_records == []
    data_collection_.format_collection_report(result=var_16)


def test_23():
    var_7 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_7, data_collection_._PropertyHtmlParser)
    assert var_7.convert_charrefs is True
    assert var_7.scripting is False
    assert var_7.rawdata == ""
    assert var_7.lasttag == "???"
    assert var_7.interesting == re.compile("[&<]")
    assert var_7.cdata_elem is None
    assert var_7.lineno == 1
    assert var_7.offset == 0
    assert var_7.json_ld_blocks == []
    assert var_7.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_8 = "\t\x0c*\x0c+"
    assert var_8 == "\t\x0c*\x0c+"
    var_14 = 5074
    assert var_14 == 5074
    var_15 = 0
    assert var_15 == 0
    var_16 = data_collection_.CollectionResult(
        sources_evaluated=var_15,
        sources_processed=3,
        sources_succeeded=-2880,
        sources_failed=-1389,
        total_extracted=1,
        duplicates_skipped=1,
        new_records_collected=var_15,
        records_persisted=var_15,
        target_csv_path=" \x0cG\t8*9nwg`z_",
        collected_at=var_8,
    )
    assert var_16 == CollectionResult(
        sources_evaluated=0,
        sources_processed=3,
        sources_succeeded=-2880,
        sources_failed=-1389,
        total_extracted=1,
        duplicates_skipped=1,
        new_records_collected=0,
        records_persisted=0,
        target_csv_path=" \x0cG\t8*9nwg`z_",
        collected_at="\t\x0c*\x0c+",
        source_statuses=[],
        collected_records=[],
    )
    var_17 = data_collection_.format_collection_report(result=var_16)
    assert (
        var_17
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \t\x0c*\x0c+\nSources Evaluated  : 0\nSources Processed  : 3 (succeeded: -2880, failed: -1389)\nRecords Extracted  : 1\nDuplicates Skipped : 1\nNew Records Added  : 0\nRecords Persisted  : 0 ->  \x0cG\t8*9nwg`z_\n======================================================================"
    )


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
    var_1 = "T8.BW\x0bu\t\x0b\\-M$@*|Jre"
    assert var_1 == "T8.BW\x0bu\t\x0b\\-M$@*|Jre"
    var_0.handle_starttag(tag=var_1, attrs=var_1)


def test_25():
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


def test_26():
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
    var_0.handle_starttag(tag="ensuite4\t\x0c*\x0cy+4townhouse", attrs=[])


@pytest.mark.xfail(strict=True)
def test_27():
    data_collection_.extract_property_records(
        raw_payload={
            "reliability_score": -885.46,
            "ID:          ": "': file is not valid UTF-8 text.",
            "              AUTOMATED PROPERTY COLLECTION REPORT              ": -845.3,
        }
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
    data_collection_.fetch_raw_collected_data(
        manager=False, include_registered_csv_sources=True
    )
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
    var_27 = "\t\x0c*\x0c+"
    assert var_27 == "\t\x0c*\x0c+"
    data_collection_.get_reliable_sources(manager=False)
    var_32 = lambda *args, **kwargs: "*6H5?vG"
    var_5.handle_endtag(tag=var_32)


def test_28():
    data_collection_.collect_from_registered_sources(
        manager=0, min_reliability=0.0, persist_to_properties_csv=True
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
    var_38 = "\t\x0c*\x0c+"
    assert var_38 == "\t\x0c*\x0c+"
    data_collection_.get_reliable_sources(manager=False)


@pytest.mark.xfail(strict=True)
def test_29():
    var_0 = data_collection_.generate_mock_collected_properties(count=581)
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
    assert var_3 == 574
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
    var_4.handle_starttag(tag=set(), attrs=var_3)


@pytest.mark.xfail(strict=True)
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
    data_collection_.extract_property_records(raw_payload='|opo"^yl^@wq@e >house')
