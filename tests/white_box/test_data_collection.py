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
        x = 1797615097071636800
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
    _pynguin_random.seed(1797615097071636800)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797615097071636800)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    data_collection_.extract_property_records(raw_payload=[False])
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
    data_collection_.extract_property_records(
        raw_payload=b"\x85N\xd9\xbf\x8c\xd1\x15v\xc4\x86\xf1\x86\xe1\t"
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
    assert var_33.html_records == []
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
def test_3():
    data_collection_.extract_collected_property_locations()


@pytest.mark.xfail(strict=True)
def test_4():
    data_collection_.extract_property_records(raw_payload=lambda *args, **kwargs: True)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_19 = False
    assert var_19 is False
    var_28 = 'DUhfSi."9'
    assert var_28 == 'DUhfSi."9'
    data_collection_.extract_collected_property_specifications(persist=var_28)


@pytest.mark.xfail(strict=True)
def test_5():
    data_collection_.extract_property_records(
        raw_payload="+ uezi%mr<hr,f+h|7z< b6z\nu~kjiju)\\y\x0c"
    )


@pytest.mark.xfail(strict=True)
def test_6():
    data_collection_.extract_property_records(
        raw_payload="studio apartmentsemi-detached"
    )


@pytest.mark.xfail(strict=True)
def test_7():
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
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1.handle_starttag(tag="<", attrs=[1110.25])


@pytest.mark.xfail(strict=True)
def test_8():
    data_collection_.generate_mock_collected_properties(
        manager=complex(-466.0, 202.398046)
    )


@pytest.mark.xfail(strict=True)
def test_9():
    data_collection_.import_csv_properties(file_path=complex(82.6, -2146.45611))


@pytest.mark.xfail(strict=True)
def test_10():
    var_36 = -372
    assert var_36 == -372
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_collected_property_prices(source_csv_path=var_36)


@pytest.mark.xfail(strict=True)
def test_11():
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
    var_9 = True
    assert var_9 is True
    data_collection_.run_automated_collection(
        manager={False, -1148.64, -874}, deduplicate=var_9
    )


def test_12():
    data_collection_.generate_mock_collected_properties(count=3)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_13():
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


def test_14():
    data_collection_.run_automated_collection(fetch_fn={}, timeout=-239.94)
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
def test_15():
    data_collection_.extract_property_records(raw_payload=True, source=" ,;-,scripw")


def test_16():
    data_collection_.fetch_raw_collected_data(manager=None)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_17():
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
    assert var_34.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_34.handle_starttag(tag="aQ5H'(Z.I2|FZ", attrs=[])


@pytest.mark.xfail(strict=True)
def test_18():
    data_collection_.extract_property_records(raw_payload=complex)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=True)
    data_collection_.extract_collected_property_locations()


def test_19():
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
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_15.handle_data(data="+ uezi%mr<hr,f+h|")


def test_20():
    data_collection_.extract_property_records(
        raw_payload={
            "5": 'rl"RlQ746=xYsLH:Ac',
            ")\\s*[-\\s]*(?:bedrooms?|beds?|br)\\b": "/\x0c",
            "Collected At       : ": True,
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


@pytest.mark.xfail(strict=True)
def test_21():
    data_collection_.deduplicate_property_records(
        new_records=False, existing_records=[0.5]
    )


@pytest.mark.xfail(strict=True)
def test_22():
    data_collection_.fetch_raw_collected_data(
        csv_path=["CDb_3w2?FV^v\\rwD", True], manager=1468, min_reliability=987.44
    )


def test_23():
    var_16 = data_collection_.extract_property_records(
        raw_payload=("; expected one of: ", True)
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
    var_37 = -1045
    assert var_37 == -1045
    var_38 = data_collection_.extract_collected_property_locations
    var_39 = "g,(@cCl,2"
    assert var_39 == "g,(@cCl,2"
    var_40 = data_collection_.CollectionResult(
        sources_evaluated=var_37,
        sources_processed=complex(2364.7502, 538.0),
        sources_succeeded=var_37,
        sources_failed=var_37,
        total_extracted=var_38,
        duplicates_skipped=b"\xbcU\x8e",
        new_records_collected=var_16,
        records_persisted=var_37,
        target_csv_path="?rsVn,",
        collected_at=var_39,
    )
    assert isinstance(var_40, data_collection_.CollectionResult)
    assert var_40.sources_evaluated == -1045
    assert var_40.sources_processed == (2364.7502 + 538j)
    assert var_40.sources_succeeded == -1045
    assert var_40.sources_failed == -1045
    assert var_40.duplicates_skipped == b"\xbcU\x8e"
    assert var_40.new_records_collected == []
    assert var_40.records_persisted == -1045
    assert var_40.target_csv_path == "?rsVn,"
    assert var_40.collected_at == "g,(@cCl,2"
    assert var_40.source_statuses == []
    assert var_40.collected_records == []
    data_collection_.format_collection_report(result=var_40)


def test_24():
    data_collection_.generate_mock_collected_properties(manager=None)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.collect_from_registered_sources()


@pytest.mark.xfail(strict=True)
def test_25():
    float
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
    var_6 = "duplex,)2j8la9~x>ldy,SW,Status:      "
    assert var_6 == "duplex,)2j8la9~x>ldy,SW,Status:      "
    data_collection_.deduplicate_property_records(
        new_records=b"\xaa\xe4qgZ\xcd\xb0KW\xb2\xe6\x15\xaa\x8ez\x9e9\x1c4"
    )


def test_26():
    var_0 = 2
    assert var_0 == 2
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 3
    assert var_1 == 3
    var_2 = data_collection_.import_csv_properties
    var_3 = -2190
    assert var_3 == -2190
    var_4 = -1672
    assert var_4 == -1672
    var_5 = -1780
    assert var_5 == -1780
    var_6 = "$k>"
    assert var_6 == "$k>"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=2487.8,
        sources_failed=var_2,
        total_extracted=var_3,
        duplicates_skipped=var_4,
        new_records_collected=var_3,
        records_persisted=var_5,
        target_csv_path=var_6,
        collected_at=var_2,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == 2
    assert var_7.sources_processed == 3
    assert var_7.sources_succeeded == pytest.approx(2487.8, abs=0.01, rel=0.01)
    assert var_7.total_extracted == -2190
    assert var_7.duplicates_skipped == -1672
    assert var_7.new_records_collected == -2190
    assert var_7.records_persisted == -1780
    assert var_7.target_csv_path == "$k>"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = 0
    assert var_8 == 0
    var_9 = data_collection_.SourceCollectionStatus(
        source_id="_9)\n}[':o9",
        source_name="ycg#.|a%]S`p:\x0cC(",
        source_type=var_6,
        status=var_3,
        extracted_count=var_8,
        error_message=241.94,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="_9)\n}[':o9",
        source_name="ycg#.|a%]S`p:\x0cC(",
        source_type="$k>",
        status=-2190,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message=241.94,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources()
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
    var_11.handle_endtag(tag=var_6)


def test_27():
    data_collection_.extract_property_records(raw_payload="")
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_16 = data_collection_.extract_property_records(
        raw_payload=("; expected one of: ", True)
    )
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
    assert var_21.html_records == []
    var_28 = 'EDUhfSi."9{'
    assert var_28 == 'EDUhfSi."9{'
    var_21.handle_starttag(tag="a',rdp\rz@378-", attrs=var_16)


def test_28():
    var_1 = 3
    assert var_1 == 3
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_6 = "ScrIpt"
    assert var_6 == "ScrIpt"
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
    var_11.handle_endtag(tag=var_6)
    var_11.handle_starttag(tag="aQ5H'(Z.I2|FZ", attrs=[])
    var_31 = -1002.51
    assert var_31 == pytest.approx(-1002.51, abs=0.01, rel=0.01)
    data_collection_.extract_property_records(raw_payload=True)


def test_29():
    data_collection_.extract_property_records(
        raw_payload=complex(-2741.8386, 2521.1474649)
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
    data_collection_.run_automated_collection(persist_to_properties_csv=())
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
    assert var_33.html_records == []


@pytest.mark.xfail(strict=True)
def test_30():
    data_collection_.extract_property_records(
        raw_payload="{ )\x0bC:\nDnzP(h,EDCl?", source=None
    )


@pytest.mark.xfail(strict=True)
def test_31():
    var_3 = data_collection_.generate_mock_collected_properties(count=1064)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.import_csv_properties(file_path=var_3)


def test_32():
    var_56 = -1139.3593655259926
    assert var_56 == pytest.approx(-1139.3593655259926, abs=0.01, rel=0.01)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_57 = False
    assert var_57 is False
    data_collection_.run_automated_collection(deduplicate=var_57, timeout=var_56)
