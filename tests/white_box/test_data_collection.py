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
        x = 1798235030079904500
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
from src.data_collection import CollectionResult, SourceCollectionStatus


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1798235030079904500)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1798235030079904500)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    data_collection_.get_reliable_sources(source_type=None)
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


def test_1():
    data_collection_.extract_property_records(
        raw_payload=lambda *args, **kwargs: [2273, 519.78, False]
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


def test_2():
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
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_32)


def test_3():
    data_collection_.extract_property_records(raw_payload={})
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
    data_collection_.run_automated_collection(deduplicate=True)


@pytest.mark.xfail(strict=True)
def test_4():
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=False)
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
    var_25 = -858.44
    assert var_25 == pytest.approx(-858.44, abs=0.01, rel=0.01)
    data_collection_.collect_from_registered_sources(target_csv_path={})


def test_5():
    data_collection_.fetch_raw_collected_data(
        csv_path="Gry#-K",
        manager={
            "collection_time": -505,
            "' already exists.": False,
            "monthly": 328.11,
        },
        include_registered_csv_sources=False,
        min_reliability=-3036.5,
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


def test_6():
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=False)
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


def test_7():
    data_collection_.generate_mock_collected_properties(include_area_fields=True)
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


def test_8():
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


@pytest.mark.xfail(strict=True)
def test_9():
    data_collection_.import_csv_properties(file_path=-1760)


def test_10():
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
    var_19.handle_data(data=5)


@pytest.mark.xfail(strict=True)
def test_11():
    data_collection_.extract_property_records(
        raw_payload=b"\x1f\x8b", source=b"\xe1&\xcc"
    )


def test_12():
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
    var_24.handle_endtag(tag="studio")


def test_13():
    data_collection_.seed_default_sources()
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


@pytest.mark.xfail(strict=True)
def test_14():
    data_collection_.extract_collected_property_prices()


@pytest.mark.xfail(strict=True)
def test_15():
    data_collection_.extract_property_records(raw_payload=108.18)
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
    var_1 = 2
    assert var_1 == 2
    var_3 = -3677
    assert var_3 == -3677
    var_4 = data_collection_.CollectionResult(
        sources_evaluated=-636,
        sources_processed=var_3,
        sources_succeeded=-2401,
        sources_failed=1256,
        total_extracted=1550,
        duplicates_skipped=var_3,
        new_records_collected=-4539,
        records_persisted=4,
        target_csv_path="_# )u /=U",
        collected_at="apartmenttownhouseyesensuite",
        source_statuses=[],
    )
    assert var_4 == CollectionResult(
        sources_evaluated=-636,
        sources_processed=-3677,
        sources_succeeded=-2401,
        sources_failed=1256,
        total_extracted=1550,
        duplicates_skipped=-3677,
        new_records_collected=-4539,
        records_persisted=4,
        target_csv_path="_# )u /=U",
        collected_at="apartmenttownhouseyesensuite",
        source_statuses=[],
        collected_records=[],
    )
    data_collection_.extract_collected_property_locations()


@pytest.mark.xfail(strict=True)
def test_16():
    data_collection_.seed_default_sources(manager=(), data_dir=True)


def test_17():
    var_0 = data_collection_.extract_property_records(raw_payload=int)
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
    var_8 = data_collection_.fetch_raw_collected_data(
        csv_path=var_0, include_registered_csv_sources=False
    )
    var_9 = 3
    assert var_9 == 3
    var_10 = 306
    assert var_10 == 306
    var_11 = data_collection_.fetch_raw_collected_data
    var_12 = data_collection_.CollectionResult(
        sources_evaluated=var_9,
        sources_processed={},
        sources_succeeded=var_9,
        sources_failed=var_8,
        total_extracted=var_10,
        duplicates_skipped=var_11,
        new_records_collected=var_10,
        records_persisted=var_11,
        target_csv_path=var_11,
        collected_at=False,
        source_statuses=var_0,
    )
    assert isinstance(var_12, data_collection_.CollectionResult)
    assert var_12.sources_evaluated == 3
    assert var_12.sources_processed == {}
    assert var_12.sources_succeeded == 3
    assert var_12.sources_failed == []
    assert var_12.total_extracted == 306
    assert var_12.new_records_collected == 306
    assert var_12.collected_at is False
    assert var_12.source_statuses == []
    assert var_12.collected_records == []
    data_collection_.format_collection_report(result=var_12)


@pytest.mark.xfail(strict=True)
def test_18():
    var_3 = "Maximum retry limit (.DE.interactive"
    assert var_3 == "Maximum retry limit (.DE.interactive"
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
    var_36 = False
    assert var_36 is False
    data_collection_.extract_collected_property_specifications(
        source_csv_path=True, persist=var_36
    )


def test_19():
    data_collection_.extract_property_records(raw_payload={})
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


def test_20():
    var_31 = data_collection_.generate_mock_collected_properties()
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
    var_34 = data_collection_.deduplicate_property_records(new_records=var_31)
    var_36 = var_34[1]
    assert var_36 == 2


@pytest.mark.xfail(strict=True)
def test_21():
    data_collection_.seed_default_sources(manager=[1.0])


def test_22():
    data_collection_.seed_default_sources()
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
    data_collection_.fetch_raw_collected_data()
    data_collection_.collect_from_registered_sources()


@pytest.mark.xfail(strict=True)
def test_23():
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
    var_25 = 'Persisted }_\x0bnx<bngdt{"jd*( qc'
    assert var_25 == 'Persisted }_\x0bnx<bngdt{"jd*( qc'
    var_24.handle_endtag(tag="studio")
    var_30 = -198
    assert var_30 == -198
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=[],
        source_name=var_25,
        source_type=var_25,
        status=var_25,
        new_count=var_30,
    )
    assert var_31 == SourceCollectionStatus(
        source_id=[],
        source_name='Persisted }_\x0bnx<bngdt{"jd*( qc',
        source_type='Persisted }_\x0bnx<bngdt{"jd*( qc',
        status='Persisted }_\x0bnx<bngdt{"jd*( qc',
        extracted_count=0,
        new_count=-198,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_35 = True
    assert var_35 is True
    data_collection_.run_automated_collection(
        manager=1000000.0,
        source_type=var_24,
        persist_to_properties_csv=b"\x1f\x8b",
        target_csv_path=var_30,
        deduplicate=var_35,
    )


def test_24():
    data_collection_.extract_property_records(raw_payload=[-281.04, 3], source=None)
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


@pytest.mark.xfail(strict=True)
def test_25():
    data_collection_.extract_property_records(raw_payload=["k1{KH\\`a):"])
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
    data_collection_.get_reliable_sources(source_type=None)
    var_25 = data_collection_.get_reliable_sources
    data_collection_.deduplicate_property_records(
        new_records=(-3244.58, 2347, 1861.92), existing_records=var_25
    )


@pytest.mark.xfail(strict=True)
def test_26():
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
    data_collection_.collect_records_from_source(source=var_20)


@pytest.mark.xfail(strict=True)
def test_27():
    data_collection_.generate_mock_collected_properties(manager=-340)


def test_28():
    data_collection_.generate_mock_collected_properties()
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


def test_29():
    data_collection_.generate_mock_collected_properties(count=679)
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


def test_30():
    data_collection_.extract_property_records(raw_payload={})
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
    data_collection_.fetch_raw_collected_data(csv_path='J }+->W\x0b<"W_AZy?!%"')
    var_9 = False
    assert var_9 is False
    data_collection_.run_automated_collection(deduplicate=var_9)


@pytest.mark.xfail(strict=True)
def test_31():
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
    data_collection_.collect_records_from_source(source=var_20, fetch_fn=set())


@pytest.mark.xfail(strict=True)
def test_32():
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
    var_20 = "psc"
    assert var_20 == "psc"
    var_19.handle_starttag(
        tag=var_20,
        attrs=(
            "Added source '4 Next scheduled collection: 4/n++dlbu,(~(",
            50.0,
            '-@x\\?8|CbH4"p',
        ),
    )


def test_33():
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
    var_32.handle_starttag(tag="\\pa3hK(05Nec@", attrs=[])


@pytest.mark.xfail(strict=True)
def test_34():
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
    var_25 = "sC"
    assert var_25 == "sC"
    var_24.handle_endtag(tag=var_25)
    var_27 = data_collection_.extract_collected_property_locations
    var_24.handle_starttag(
        tag="wlvuwiyylrcollection_schedules.json", attrs=[var_25, var_27]
    )


def test_35():
    data_collection_.extract_property_records(
        raw_payload={"rc": 34.19, "Status:      ": 104, ",": False}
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


@pytest.mark.xfail(strict=True)
def test_36():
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
    var_25 = "\x0b"
    assert var_25 == "\x0b"
    var_24.handle_endtag(tag=var_25)
    var_30 = lambda *args, **kwargs: []
    var_31 = 48
    assert var_31 == 48
    var_32 = data_collection_.CollectionResult(
        sources_evaluated=b"1p\xd5C\xe5\xbf\x9euE\xb4\x9bj\xf3r\x89\xc9\x8c1\x0f",
        sources_processed=var_30,
        sources_succeeded=var_30,
        sources_failed=var_31,
        total_extracted=var_31,
        duplicates_skipped=set(),
        new_records_collected=var_30,
        records_persisted=[],
        target_csv_path=var_25,
        collected_at=var_25,
        source_statuses=var_24,
    )
    assert isinstance(var_32, data_collection_.CollectionResult)
    assert (
        var_32.sources_evaluated
        == b"1p\xd5C\xe5\xbf\x9euE\xb4\x9bj\xf3r\x89\xc9\x8c1\x0f"
    )
    assert var_32.sources_failed == 48
    assert var_32.total_extracted == 48
    assert var_32.duplicates_skipped == set()
    assert var_32.records_persisted == []
    assert var_32.target_csv_path == "\x0b"
    assert var_32.collected_at == "\x0b"
    assert isinstance(var_32.source_statuses, data_collection_._PropertyHtmlParser)
    assert var_32.collected_records == []
    data_collection_.format_collection_report(result=var_32)


@pytest.mark.xfail(strict=True)
def test_37():
    data_collection_.extract_property_records(
        raw_payload="asc.Total Extracted      : .api.price_text"
    )


def test_38():
    var_1 = "x2_D\x0c(>B9;#/s"
    assert var_1 == "x2_D\x0c(>B9;#/s"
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
    var_3 = True
    assert var_3 is True
    data_collection_.collect_from_registered_sources(deduplicate=var_3)
    data_collection_.collect_from_registered_sources(persist_to_properties_csv=401.64)


@pytest.mark.xfail(strict=True)
def test_39():
    var_0 = data_collection_.extract_property_records(raw_payload=["k1{KH\\`a):"])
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
    var_35 = ".mR?HZkyg"
    assert var_35 == ".mR?HZkyg"
    data_collection_.deduplicate_property_records(
        new_records=var_0, existing_records=var_35
    )


def test_40():
    data_collection_.extract_property_records(raw_payload={})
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
    var_21 = "gxa%f+>QhMu=yZDPEPV"
    assert var_21 == "gxa%f+>QhMu=yZDPEPV"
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
    var_26 = "ql[lw"
    assert var_26 == "ql[lw"
    var_28 = data_collection_.collect_from_registered_sources
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_21,
        source_name=var_26,
        source_type="*XB:\tet{o(hU1tJ",
        status=var_26,
        new_count=-4225,
    )
    assert var_29 == SourceCollectionStatus(
        source_id="gxa%f+>QhMu=yZDPEPV",
        source_name="ql[lw",
        source_type="*XB:\tet{o(hU1tJ",
        status="ql[lw",
        extracted_count=0,
        new_count=-4225,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_csv_source(source=var_29)
    data_collection_.collect_from_registered_sources()
    var_32 = 1938
    assert var_32 == 1938
    var_33 = 0
    assert var_33 == 0
    var_34 = -1682
    assert var_34 == -1682
    var_35 = data_collection_.fetch_raw_collected_data
    var_36 = -1195
    assert var_36 == -1195
    var_37 = data_collection_.CollectionResult(
        sources_evaluated=var_28,
        sources_processed=var_32,
        sources_succeeded=var_33,
        sources_failed=var_32,
        total_extracted=var_34,
        duplicates_skipped=var_35,
        new_records_collected=var_33,
        records_persisted=var_36,
        target_csv_path=var_21,
        collected_at="Property data source '",
    )
    assert isinstance(var_37, data_collection_.CollectionResult)
    assert var_37.sources_processed == 1938
    assert var_37.sources_succeeded == 0
    assert var_37.sources_failed == 1938
    assert var_37.total_extracted == -1682
    assert var_37.new_records_collected == 0
    assert var_37.records_persisted == -1195
    assert var_37.target_csv_path == "gxa%f+>QhMu=yZDPEPV"
    assert var_37.collected_at == "Property data source '"
    assert var_37.source_statuses == []
    assert var_37.collected_records == []
    var_37.__eq__(other=var_28)


@pytest.mark.xfail(strict=True)
def test_41():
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
    var_25 = "&"
    assert var_25 == "&"
    var_24.handle_endtag(tag=var_25)
    var_31 = 48
    assert var_31 == 48
    var_32 = data_collection_.CollectionResult(
        sources_evaluated=var_31,
        sources_processed=-5291,
        sources_succeeded=1,
        sources_failed=0,
        total_extracted=var_31,
        duplicates_skipped=1673,
        new_records_collected=var_31,
        records_persisted=var_31,
        target_csv_path="@s0/\x0cLd{G/<)=",
        collected_at="p<",
        source_statuses=[var_31],
        collected_records=[],
    )
    assert var_32 == CollectionResult(
        sources_evaluated=48,
        sources_processed=-5291,
        sources_succeeded=1,
        sources_failed=0,
        total_extracted=48,
        duplicates_skipped=1673,
        new_records_collected=48,
        records_persisted=48,
        target_csv_path="@s0/\x0cLd{G/<)=",
        collected_at="p<",
        source_statuses=[48],
        collected_records=[],
    )
    data_collection_.format_collection_report(result=var_32)
