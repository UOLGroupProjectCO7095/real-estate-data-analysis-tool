# ==============================================================================
# File: test/white_box/test_data_collection.py
# Purpose: Pynguin white-box branch-coverage tests (--algorithm DYNAMOSA) for src/data_collection.py.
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
        x = 42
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


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(42)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(42)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    data_collection_.run_automated_collection(persist_to_properties_csv=False)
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
def test_1():
    data_collection_.extract_property_records(
        raw_payload=lambda *args, **kwargs: "wo", source='Hr"8KJYve3Jn'
    )


def test_2():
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


def test_3():
    data_collection_.extract_property_records(raw_payload=abs)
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


def test_5():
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
    data_collection_.import_csv_properties(
        file_path=b"\x1b%<\nCc\xb2W\x819\xfa\xe1e\xce]\x9a"
    )


@pytest.mark.xfail(strict=True)
def test_7():
    data_collection_.extract_collected_property_prices()


def test_8():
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
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_3.handle_data(data="4h0K\x0cQ")


def test_9():
    data_collection_.collect_from_registered_sources(
        min_reliability=0.0, persist_to_properties_csv=True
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


def test_10():
    var_48 = data_collection_.generate_mock_collected_properties()
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.deduplicate_property_records(new_records=var_48)


def test_11():
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=False, deduplicate=False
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


def test_12():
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
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_12 = data_collection_.fetch_raw_collected_data(manager=var_3)
    var_14 = "sCRipt"
    assert var_14 == "sCRipt"
    var_3.handle_starttag(tag=var_14, attrs=var_12)


@pytest.mark.xfail(strict=True)
def test_13():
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
    var_1 = lambda *args, **kwargs: []
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_1)
    data_collection_.run_automated_collection(target_csv_path=var_1)


@pytest.mark.xfail(strict=True)
def test_14():
    data_collection_.generate_mock_collected_properties(manager=[])


@pytest.mark.xfail(strict=True)
def test_15():
    data_collection_.extract_property_records(raw_payload="scrid")


def test_16():
    data_collection_.collect_from_registered_sources()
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
    data_collection_.run_automated_collection(source_type=None)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_18():
    var_0 = data_collection_.generate_mock_collected_properties()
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


def test_19():
    var_8 = data_collection_.fetch_raw_collected_data()
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(
        raw_payload=[var_8, "3Bxu", "a1YhF_O^r|N{S "]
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
    var_4 = "apartment"
    assert var_4 == "apartment"
    var_3.handle_data(data=var_4)


def test_20():
    data_collection_.extract_property_records(raw_payload=[])
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_21():
    data_collection_.generate_mock_collected_properties(count=2701)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )


def test_22():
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
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_13 = data_collection_.generate_mock_collected_properties()
    data_collection_.deduplicate_property_records(
        new_records=var_13, existing_records=var_13
    )
    var_16 = 240
    assert var_16 == 240


@pytest.mark.xfail(strict=True)
def test_23():
    data_collection_.fetch_raw_collected_data(
        csv_path=[3146.76, -522], min_reliability=10.0
    )


@pytest.mark.xfail(strict=True)
def test_24():
    lambda *args, **kwargs: "4[H\x0b<g/Mjkn_\x0b<l}"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_23 = "(c<U#-4\\BRrs\x0cW)MepY"
    assert var_23 == "(c<U#-4\\BRrs\x0cW)MepY"
    data_collection_.generate_mock_collected_properties()
    var_26 = -1948
    assert var_26 == -1948
    var_27 = 250
    assert var_27 == 250
    data_collection_.extract_property_records(raw_payload=var_23)


@pytest.mark.xfail(strict=True)
def test_25():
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
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_3.handle_starttag(tag=":b)hCFKt|\x0bUlz\x0bj4", attrs=[var_3, True, var_3])


def test_26():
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
    assert var_42.html_records == []
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_42.handle_starttag(tag="[", attrs=[])


def test_27():
    var_46 = data_collection_.run_automated_collection(persist_to_properties_csv=False)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.format_collection_report(result=var_46)


@pytest.mark.xfail(strict=True)
def test_28():
    data_collection_.run_automated_collection(
        manager="townhouse", source_type=-547.74, deduplicate=False
    )


def test_29():
    var_18 = data_collection_.extract_property_records(
        raw_payload=lambda *args, **kwargs: False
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
    data_collection_.run_automated_collection(
        manager=var_18, deduplicate=var_18, fetch_fn='#u##l0|9Ffz.XU"Qy,b'
    )


def test_30():
    var_37 = data_collection_.generate_mock_collected_properties()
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
        new_records=var_37, ignored_urls=var_37
    )


def test_31():
    data_collection_.get_reliable_sources(manager=False)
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
    var_2 = ")ds"
    assert var_2 == ")ds"
    var_1.handle_endtag(tag=var_2)


@pytest.mark.xfail(strict=True)
def test_32():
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
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.fetch_raw_collected_data(manager=var_3)
    var_14 = "sCRipt"
    assert var_14 == "sCRipt"
    var_3.handle_starttag(tag="  [SKIPPED] 1scripb1scripb1;vs0\t\\`v\tu", attrs=[])
    var_37 = "scrip\x80:scripv"
    assert var_37 == "scrip\x80:scripv"
    var_38 = var_3.handle_endtag(tag=var_14)
    data_collection_.import_csv_properties(file_path=(), target_csv_path=var_38)


@pytest.mark.xfail(strict=True)
def test_33():
    lambda *args, **kwargs: "4[H\x0b<g/Mjkn_\x0b<l}"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_23 = "1]1>QI<Lsw\x0bY+I_Z"
    assert var_23 == "1]1>QI<Lsw\x0bY+I_Z"
    data_collection_.generate_mock_collected_properties()
    var_26 = -1948
    assert var_26 == -1948
    var_27 = 250
    assert var_27 == 250
    data_collection_.extract_property_records(raw_payload=var_23)


@pytest.mark.xfail(strict=True)
def test_34():
    lambda *args, **kwargs: "4[H\x0b<g/Mjkn_\x0b<l}"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_23 = ""
    assert var_23 == ""
    data_collection_.generate_mock_collected_properties()
    var_26 = -1948
    assert var_26 == -1948
    var_27 = 250
    assert var_27 == 250
    data_collection_.extract_property_records(raw_payload=var_23)
    data_collection_.fetch_raw_collected_data()
    data_collection_.extract_collected_property_prices(
        target_csv_path=(2605.17, "0xNuV\ny"), persist=-1
    )
