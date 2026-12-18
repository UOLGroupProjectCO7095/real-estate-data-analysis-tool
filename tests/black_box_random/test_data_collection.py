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
        x = 101
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
from src.exceptions import InvalidSourceDataError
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
    _pynguin_random.seed(101)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(101)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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


def test_1():
    var_0 = lambda *args, **kwargs: [80, "4", False]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = object
    var_2 = 2
    assert var_2 == 2
    var_3 = -307
    assert var_3 == -307
    var_4 = -2957
    assert var_4 == -2957
    var_5 = 154.1
    assert var_5 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_6 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_5
    )
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_0,
        sources_succeeded=var_1,
        sources_failed=var_2,
        total_extracted=var_1,
        duplicates_skipped=var_2,
        new_records_collected=var_3,
        records_persisted=var_4,
        target_csv_path=var_3,
        collected_at="Source type (",
        collected_records=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_7.sources_failed == 2
    assert var_7.duplicates_skipped == 2
    assert var_7.new_records_collected == -307
    assert var_7.records_persisted == -2957
    assert var_7.target_csv_path == -307
    assert var_7.collected_at == "Source type ("
    assert var_7.source_statuses == []
    assert var_7.collected_records == []


def test_2():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = lambda *args, **kwargs: [80, "4", False]
    var_2 = object
    var_3 = 2
    assert var_3 == 2
    var_4 = -307
    assert var_4 == -307
    var_5 = -2957
    assert var_5 == -2957
    var_6 = 154.1
    assert var_6 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_7 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_6
    )
    var_8 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_3,
        total_extracted=var_2,
        duplicates_skipped=var_3,
        new_records_collected=var_4,
        records_persisted=var_5,
        target_csv_path=var_4,
        collected_at="Source type (",
        collected_records=var_7,
    )
    assert isinstance(var_8, data_collection_.CollectionResult)
    assert var_8.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_8.sources_failed == 2
    assert var_8.duplicates_skipped == 2
    assert var_8.new_records_collected == -307
    assert var_8.records_persisted == -2957
    assert var_8.target_csv_path == -307
    assert var_8.collected_at == "Source type ("
    assert var_8.source_statuses == []
    assert var_8.collected_records == []
    var_9 = data_collection_.deduplicate_property_records(new_records={})
    var_11 = var_9[1]
    assert var_11 == 0


def test_3():
    data_collection_.extract_property_records(raw_payload=3)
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
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)


def test_5():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_1)


def test_6():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


def test_7():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_5 = "%Sk[i|1Md"
    assert var_5 == "%Sk[i|1Md"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=var_5,
        source_type=var_5,
        status=var_5,
        new_count=None,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_8 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_8)
    data_collection_.fetch_raw_collected_data(manager="': ")


def test_8():
    var_0 = lambda *args, **kwargs: [80, "4", False]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = object
    var_2 = 2
    assert var_2 == 2
    var_3 = -307
    assert var_3 == -307
    var_4 = -2957
    assert var_4 == -2957
    var_5 = 154.1
    assert var_5 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_6 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_5
    )
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_0,
        sources_succeeded=var_1,
        sources_failed=var_2,
        total_extracted=var_1,
        duplicates_skipped=var_2,
        new_records_collected=var_3,
        records_persisted=var_4,
        target_csv_path=var_3,
        collected_at="Source type (",
        collected_records=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_7.sources_failed == 2
    assert var_7.duplicates_skipped == 2
    assert var_7.new_records_collected == -307
    assert var_7.records_persisted == -2957
    assert var_7.target_csv_path == -307
    assert var_7.collected_at == "Source type ("
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = lambda *args, **kwargs: [728, -11.45]
    var_10 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_9)
    data_collection_.format_collection_report(result=var_10)
    var_12 = "%Sk[i|1Md"
    assert var_12 == "%Sk[i|1Md"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_12,
        source_type=var_12,
        status=var_12,
        new_count=None,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.generate_mock_collected_properties()


def test_9():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []


def test_10():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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


def test_11():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    var_4 = lambda *args, **kwargs: [728, -11.45]
    var_5 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_4)
    var_6 = data_collection_.format_collection_report(result=var_5)
    var_7 = -2513
    assert var_7 == -2513
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_6,
        source_type=var_0,
        status=b"v\x02\xbbG#\xaa",
        extracted_count=var_7,
        new_count=None,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.status == b"v\x02\xbbG#\xaa"
    assert var_8.extracted_count == -2513
    assert var_8.new_count is None
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8.__eq__(other=var_0)


def test_12():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)


def test_13():
    var_0 = lambda *args, **kwargs: [80, "4", False]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = object
    var_2 = 2
    assert var_2 == 2
    var_3 = -307
    assert var_3 == -307
    var_4 = -2957
    assert var_4 == -2957
    var_5 = 154.1
    assert var_5 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_6 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_5
    )
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_0,
        sources_succeeded=var_1,
        sources_failed=var_2,
        total_extracted=var_1,
        duplicates_skipped=var_2,
        new_records_collected=var_3,
        records_persisted=var_4,
        target_csv_path=var_3,
        collected_at="Source type (",
        collected_records=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_7.sources_failed == 2
    assert var_7.duplicates_skipped == 2
    assert var_7.new_records_collected == -307
    assert var_7.records_persisted == -2957
    assert var_7.target_csv_path == -307
    assert var_7.collected_at == "Source type ("
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_10.html_records == []
    var_10.handle_data(data=None)
    data_collection_.extract_property_records(raw_payload=3)
    var_13 = 992
    assert var_13 == 992
    var_14 = -529
    assert var_14 == -529
    var_15 = ".0I\\=)S[tFF2C_DX"
    assert var_15 == ".0I\\=)S[tFF2C_DX"
    var_16 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_13,
        sources_succeeded=var_14,
        sources_failed=var_14,
        total_extracted=b"sC\xea\x98e\xb0\xba\x82JX\xa0\x82",
        duplicates_skipped=var_13,
        new_records_collected=complex(1707.966, 21.77441),
        records_persisted=var_3,
        target_csv_path=var_15,
        collected_at=var_15,
    )
    assert var_16 == CollectionResult(
        sources_evaluated=-2957,
        sources_processed=992,
        sources_succeeded=-529,
        sources_failed=-529,
        total_extracted=b"sC\xea\x98e\xb0\xba\x82JX\xa0\x82",
        duplicates_skipped=992,
        new_records_collected=(1707.966 + 21.77441j),
        records_persisted=-307,
        target_csv_path=".0I\\=)S[tFF2C_DX",
        collected_at=".0I\\=)S[tFF2C_DX",
        source_statuses=[],
        collected_records=[],
    )


def test_14():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    var_4 = lambda *args, **kwargs: [80, "4", False]
    var_5 = object
    var_6 = 2
    assert var_6 == 2
    var_7 = -307
    assert var_7 == -307
    var_8 = -2957
    assert var_8 == -2957
    var_9 = 154.1
    assert var_9 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_10 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_9
    )
    var_11 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_4,
        sources_succeeded=var_5,
        sources_failed=var_6,
        total_extracted=var_5,
        duplicates_skipped=var_6,
        new_records_collected=var_7,
        records_persisted=var_8,
        target_csv_path=var_7,
        collected_at="Source type (",
        collected_records=var_10,
    )
    assert isinstance(var_11, data_collection_.CollectionResult)
    assert var_11.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_11.sources_failed == 2
    assert var_11.duplicates_skipped == 2
    assert var_11.new_records_collected == -307
    assert var_11.records_persisted == -2957
    assert var_11.target_csv_path == -307
    assert var_11.collected_at == "Source type ("
    assert var_11.source_statuses == []
    assert var_11.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_15 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_16 = data_collection_.run_automated_collection()
    var_17 = data_collection_.format_collection_report(result=var_16)
    var_18 = hash
    var_19 = -609
    assert var_19 == -609
    var_20 = "condo8type"
    assert var_20 == "condo8type"
    var_21 = data_collection_.CollectionResult(
        sources_evaluated=var_18,
        sources_processed=var_15,
        sources_succeeded=var_18,
        sources_failed=var_19,
        total_extracted=var_16,
        duplicates_skipped=var_15,
        new_records_collected=1095.58,
        records_persisted=var_17,
        target_csv_path=var_18,
        collected_at=var_20,
    )
    assert isinstance(var_21, data_collection_.CollectionResult)
    assert var_21.sources_processed == []
    assert var_21.sources_failed == -609
    assert var_21.duplicates_skipped == []
    assert var_21.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_21.collected_at == "condo8type"
    assert var_21.source_statuses == []
    assert var_21.collected_records == []
    var_22 = lambda *args, **kwargs: [728, -11.45]
    var_23 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_22)
    var_24 = data_collection_.format_collection_report(result=var_23)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_26 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_26)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_30.html_records == []
    var_30.handle_data(data=None)
    var_32 = "%Sk[i|1Md"
    assert var_32 == "%Sk[i|1Md"
    var_33 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=var_32,
        source_type=var_32,
        status=var_32,
        new_count=None,
    )
    assert var_33 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.handle_endtag(tag=var_24)


def test_15():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )


def test_16():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    data_collection_.extract_property_records(raw_payload=3)
    var_2 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_3 = data_collection_.run_automated_collection()
    var_4 = data_collection_.format_collection_report(result=var_3)
    var_5 = hash
    var_6 = -609
    assert var_6 == -609
    var_7 = "condo8type"
    assert var_7 == "condo8type"
    var_8 = data_collection_.CollectionResult(
        sources_evaluated=var_5,
        sources_processed=var_2,
        sources_succeeded=var_5,
        sources_failed=var_6,
        total_extracted=var_3,
        duplicates_skipped=var_2,
        new_records_collected=1095.58,
        records_persisted=var_4,
        target_csv_path=var_5,
        collected_at=var_7,
    )
    assert isinstance(var_8, data_collection_.CollectionResult)
    assert var_8.sources_processed == []
    assert var_8.sources_failed == -609
    assert var_8.duplicates_skipped == []
    assert var_8.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_8.collected_at == "condo8type"
    assert var_8.source_statuses == []
    assert var_8.collected_records == []
    var_9 = "leeds"
    assert var_9 == "leeds"
    var_10 = "vE_"
    assert var_10 == "vE_"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=b"\xff;\xebAhF4)\x17\x00a",
        source_type=var_7,
        status=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="leeds",
        source_name=b"\xff;\xebAhF4)\x17\x00a",
        source_type="condo8type",
        status="vE_",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11.__eq__(other=var_4)


def test_17():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)


def test_18():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_2 = data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )
    var_3 = 2787
    assert var_3 == 2787
    var_4 = -1828
    assert var_4 == -1828
    var_5 = -1597
    assert var_5 == -1597
    var_6 = 1729
    assert var_6 == 1729
    var_7 = lambda *args, **kwargs: 2753
    var_8 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_4,
        sources_succeeded=var_5,
        sources_failed=var_6,
        total_extracted=var_1,
        duplicates_skipped=var_5,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_3,
        target_csv_path=var_1,
        collected_at=var_7,
        source_statuses=var_6,
        collected_records=var_2,
    )
    assert isinstance(var_8, data_collection_.CollectionResult)
    assert var_8.sources_evaluated == 2787
    assert var_8.sources_processed == -1828
    assert var_8.sources_succeeded == -1597
    assert var_8.sources_failed == 1729
    assert var_8.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_8.duplicates_skipped == -1597
    assert var_8.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_8.records_persisted == 2787
    assert var_8.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_8.source_statuses == 1729
    assert var_8.collected_records == []


def test_19():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_2 = lambda *args, **kwargs: [80, "4", False]
    var_3 = object
    var_4 = 2
    assert var_4 == 2
    var_5 = -307
    assert var_5 == -307
    var_6 = -2957
    assert var_6 == -2957
    var_7 = 154.1
    assert var_7 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_8 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_7
    )
    var_9 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_2,
        sources_succeeded=var_3,
        sources_failed=var_4,
        total_extracted=var_3,
        duplicates_skipped=var_4,
        new_records_collected=var_5,
        records_persisted=var_6,
        target_csv_path=var_5,
        collected_at="Source type (",
        collected_records=var_8,
    )
    assert isinstance(var_9, data_collection_.CollectionResult)
    assert var_9.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_9.sources_failed == 2
    assert var_9.duplicates_skipped == 2
    assert var_9.new_records_collected == -307
    assert var_9.records_persisted == -2957
    assert var_9.target_csv_path == -307
    assert var_9.collected_at == "Source type ("
    assert var_9.source_statuses == []
    assert var_9.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_11 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_12 = data_collection_.run_automated_collection()
    var_13 = data_collection_.format_collection_report(result=var_12)
    var_14 = hash
    var_15 = -609
    assert var_15 == -609
    var_16 = "condo8type"
    assert var_16 == "condo8type"
    var_17 = data_collection_.CollectionResult(
        sources_evaluated=var_14,
        sources_processed=var_11,
        sources_succeeded=var_14,
        sources_failed=var_15,
        total_extracted=var_12,
        duplicates_skipped=var_11,
        new_records_collected=1095.58,
        records_persisted=var_13,
        target_csv_path=var_14,
        collected_at=var_16,
    )
    assert isinstance(var_17, data_collection_.CollectionResult)
    assert var_17.sources_processed == []
    assert var_17.sources_failed == -609
    assert var_17.duplicates_skipped == []
    assert var_17.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_17.collected_at == "condo8type"
    assert var_17.source_statuses == []
    assert var_17.collected_records == []
    var_12.__eq__(other=var_13)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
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
    assert var_22.html_records == []
    var_22.handle_data(data=None)
    var_24 = lambda *args, **kwargs: [728, -11.45]
    var_25 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_24)
    data_collection_.format_collection_report(result=var_25)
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
    assert var_27.html_records == []


def test_20():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_1)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_5.handle_data(data=None)
    data_collection_.extract_property_records(raw_payload=3)
    var_8 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_9 = data_collection_.run_automated_collection()
    var_10 = data_collection_.format_collection_report(result=var_9)
    var_11 = hash
    var_12 = -609
    assert var_12 == -609
    var_13 = "condo8type"
    assert var_13 == "condo8type"
    var_14 = data_collection_.CollectionResult(
        sources_evaluated=var_11,
        sources_processed=var_8,
        sources_succeeded=var_11,
        sources_failed=var_12,
        total_extracted=var_9,
        duplicates_skipped=var_8,
        new_records_collected=1095.58,
        records_persisted=var_10,
        target_csv_path=var_11,
        collected_at=var_13,
    )
    assert isinstance(var_14, data_collection_.CollectionResult)
    assert var_14.sources_processed == []
    assert var_14.sources_failed == -609
    assert var_14.duplicates_skipped == []
    assert var_14.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_14.collected_at == "condo8type"
    assert var_14.source_statuses == []
    assert var_14.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_16 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_17 = data_collection_.run_automated_collection()
    var_18 = data_collection_.format_collection_report(result=var_17)
    var_19 = hash
    var_20 = -609
    assert var_20 == -609
    var_21 = "condo8type"
    assert var_21 == "condo8type"
    var_22 = data_collection_.CollectionResult(
        sources_evaluated=var_19,
        sources_processed=var_16,
        sources_succeeded=var_19,
        sources_failed=var_20,
        total_extracted=var_17,
        duplicates_skipped=var_16,
        new_records_collected=1095.58,
        records_persisted=var_18,
        target_csv_path=var_19,
        collected_at=var_21,
    )
    assert isinstance(var_22, data_collection_.CollectionResult)
    assert var_22.sources_processed == []
    assert var_22.sources_failed == -609
    assert var_22.duplicates_skipped == []
    assert var_22.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_22.collected_at == "condo8type"
    assert var_22.source_statuses == []
    assert var_22.collected_records == []
    var_17.__eq__(other=var_18)
    var_24 = "%Sk[i|1Md"
    assert var_24 == "%Sk[i|1Md"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=var_24,
        source_type=var_24,
        status=var_24,
        new_count=None,
    )
    assert var_25 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_26 = data_collection_.fetch_raw_collected_data(
        manager=var_24, include_registered_csv_sources=[]
    )
    var_27 = 2787
    assert var_27 == 2787
    var_28 = -1828
    assert var_28 == -1828
    var_29 = -1597
    assert var_29 == -1597
    var_30 = 1729
    assert var_30 == 1729
    var_31 = lambda *args, **kwargs: 2753
    var_32 = data_collection_.CollectionResult(
        sources_evaluated=var_27,
        sources_processed=var_28,
        sources_succeeded=var_29,
        sources_failed=var_30,
        total_extracted=var_25,
        duplicates_skipped=var_29,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_27,
        target_csv_path=var_25,
        collected_at=var_31,
        source_statuses=var_30,
        collected_records=var_26,
    )
    assert isinstance(var_32, data_collection_.CollectionResult)
    assert var_32.sources_evaluated == 2787
    assert var_32.sources_processed == -1828
    assert var_32.sources_succeeded == -1597
    assert var_32.sources_failed == 1729
    assert var_32.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_32.duplicates_skipped == -1597
    assert var_32.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_32.records_persisted == 2787
    assert var_32.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_32.source_statuses == 1729
    assert var_32.collected_records == []
    var_33 = lambda *args, **kwargs: [728, -11.45]
    var_34 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_33)
    data_collection_.format_collection_report(result=var_34)
    data_collection_.format_collection_report(result=var_1)


def test_21():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.extract_property_records(raw_payload=3)
    var_3 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_4 = data_collection_.run_automated_collection()
    var_5 = data_collection_.format_collection_report(result=var_4)
    var_6 = hash
    var_7 = -609
    assert var_7 == -609
    var_8 = "condo8type"
    assert var_8 == "condo8type"
    var_9 = data_collection_.CollectionResult(
        sources_evaluated=var_6,
        sources_processed=var_3,
        sources_succeeded=var_6,
        sources_failed=var_7,
        total_extracted=var_4,
        duplicates_skipped=var_3,
        new_records_collected=1095.58,
        records_persisted=var_5,
        target_csv_path=var_6,
        collected_at=var_8,
    )
    assert isinstance(var_9, data_collection_.CollectionResult)
    assert var_9.sources_processed == []
    assert var_9.sources_failed == -609
    assert var_9.duplicates_skipped == []
    assert var_9.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_9.collected_at == "condo8type"
    assert var_9.source_statuses == []
    assert var_9.collected_records == []
    var_1.__eq__(other={1873.89})


def test_22():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_12.html_records == []
    var_12.handle_data(data=None)
    var_14 = lambda *args, **kwargs: [728, -11.45]
    var_15 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_14)
    data_collection_.format_collection_report(result=var_15)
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
    assert var_17.html_records == []
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_14)


def test_23():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_2 = data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )
    var_3 = 2787
    assert var_3 == 2787
    var_4 = -1828
    assert var_4 == -1828
    var_5 = -1597
    assert var_5 == -1597
    var_6 = 1729
    assert var_6 == 1729
    var_7 = lambda *args, **kwargs: 2753
    var_8 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_4,
        sources_succeeded=var_5,
        sources_failed=var_6,
        total_extracted=var_1,
        duplicates_skipped=var_5,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_3,
        target_csv_path=var_1,
        collected_at=var_7,
        source_statuses=var_6,
        collected_records=var_2,
    )
    assert isinstance(var_8, data_collection_.CollectionResult)
    assert var_8.sources_evaluated == 2787
    assert var_8.sources_processed == -1828
    assert var_8.sources_succeeded == -1597
    assert var_8.sources_failed == 1729
    assert var_8.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_8.duplicates_skipped == -1597
    assert var_8.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_8.records_persisted == 2787
    assert var_8.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_8.source_statuses == 1729
    assert var_8.collected_records == []
    var_9 = lambda *args, **kwargs: [728, -11.45]
    var_10 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_9)
    data_collection_.format_collection_report(result=var_10)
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
    var_13 = lambda *args, **kwargs: [80, "4", False]
    var_14 = object
    var_15 = 2
    assert var_15 == 2
    var_16 = -307
    assert var_16 == -307
    var_17 = -2957
    assert var_17 == -2957
    var_18 = 154.1
    assert var_18 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_19 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_18
    )
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_13,
        sources_succeeded=var_14,
        sources_failed=var_15,
        total_extracted=var_14,
        duplicates_skipped=var_15,
        new_records_collected=var_16,
        records_persisted=var_17,
        target_csv_path=var_16,
        collected_at="Source type (",
        collected_records=var_19,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_20.sources_failed == 2
    assert var_20.duplicates_skipped == 2
    assert var_20.new_records_collected == -307
    assert var_20.records_persisted == -2957
    assert var_20.target_csv_path == -307
    assert var_20.collected_at == "Source type ("
    assert var_20.source_statuses == []
    assert var_20.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_22 = lambda *args, **kwargs: [728, -11.45]
    var_23 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_22)
    data_collection_.format_collection_report(result=var_23)
    var_25 = "%Sk[i|1Md"
    assert var_25 == "%Sk[i|1Md"
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name=var_25,
        source_type=var_25,
        status=var_25,
        new_count=None,
    )
    assert var_26 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_27 = "76y="
    assert var_27 == "76y="
    var_12.handle_endtag(tag=var_27)


def test_24():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    var_4 = "%Sk[i|1Md"
    assert var_4 == "%Sk[i|1Md"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_4,
        source_type=var_4,
        status=var_4,
        new_count=None,
    )
    assert var_5 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_8 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_8)
    data_collection_.extract_property_records(raw_payload=3)
    var_11 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_12 = data_collection_.run_automated_collection()
    var_13 = data_collection_.format_collection_report(result=var_12)
    var_14 = hash
    var_15 = -609
    assert var_15 == -609
    var_16 = "condo8type"
    assert var_16 == "condo8type"
    var_17 = data_collection_.CollectionResult(
        sources_evaluated=var_14,
        sources_processed=var_11,
        sources_succeeded=var_14,
        sources_failed=var_15,
        total_extracted=var_12,
        duplicates_skipped=var_11,
        new_records_collected=1095.58,
        records_persisted=var_13,
        target_csv_path=var_14,
        collected_at=var_16,
    )
    assert isinstance(var_17, data_collection_.CollectionResult)
    assert var_17.sources_processed == []
    assert var_17.sources_failed == -609
    assert var_17.duplicates_skipped == []
    assert var_17.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_17.collected_at == "condo8type"
    assert var_17.source_statuses == []
    assert var_17.collected_records == []
    var_12.__eq__(other=var_13)
    var_19 = "%Sk[i|1Md"
    assert var_19 == "%Sk[i|1Md"
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=var_19,
        source_type=var_19,
        status=var_19,
        new_count=None,
    )
    assert var_20 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_21 = data_collection_.fetch_raw_collected_data(
        manager=var_19, include_registered_csv_sources=[]
    )
    var_22 = 2787
    assert var_22 == 2787
    var_23 = -1828
    assert var_23 == -1828
    var_24 = -1597
    assert var_24 == -1597
    var_25 = 1729
    assert var_25 == 1729
    var_26 = lambda *args, **kwargs: 2753
    var_27 = data_collection_.CollectionResult(
        sources_evaluated=var_22,
        sources_processed=var_23,
        sources_succeeded=var_24,
        sources_failed=var_25,
        total_extracted=var_20,
        duplicates_skipped=var_24,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_22,
        target_csv_path=var_20,
        collected_at=var_26,
        source_statuses=var_25,
        collected_records=var_21,
    )
    assert isinstance(var_27, data_collection_.CollectionResult)
    assert var_27.sources_evaluated == 2787
    assert var_27.sources_processed == -1828
    assert var_27.sources_succeeded == -1597
    assert var_27.sources_failed == 1729
    assert var_27.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_27.duplicates_skipped == -1597
    assert var_27.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_27.records_persisted == 2787
    assert var_27.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_27.source_statuses == 1729
    assert var_27.collected_records == []
    var_28 = lambda *args, **kwargs: [728, -11.45]
    var_29 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_28)
    data_collection_.format_collection_report(result=var_29)
    data_collection_.extract_property_records(raw_payload=3)
    var_32 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_33 = data_collection_.run_automated_collection()
    var_34 = data_collection_.format_collection_report(result=var_33)
    var_35 = hash
    var_36 = -609
    assert var_36 == -609
    var_37 = "condo8type"
    assert var_37 == "condo8type"
    var_38 = data_collection_.CollectionResult(
        sources_evaluated=var_35,
        sources_processed=var_32,
        sources_succeeded=var_35,
        sources_failed=var_36,
        total_extracted=var_33,
        duplicates_skipped=var_32,
        new_records_collected=1095.58,
        records_persisted=var_34,
        target_csv_path=var_35,
        collected_at=var_37,
    )
    assert isinstance(var_38, data_collection_.CollectionResult)
    assert var_38.sources_processed == []
    assert var_38.sources_failed == -609
    assert var_38.duplicates_skipped == []
    assert var_38.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_38.collected_at == "condo8type"
    assert var_38.source_statuses == []
    assert var_38.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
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
    assert var_41.html_records == []
    var_41.handle_data(data=None)
    var_43 = "%Sk[i|1Md"
    assert var_43 == "%Sk[i|1Md"
    var_44 = data_collection_.SourceCollectionStatus(
        source_id=var_43,
        source_name=var_43,
        source_type=var_43,
        status=var_43,
        new_count=None,
    )
    assert var_44 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_43, include_registered_csv_sources=[]
    )
    var_1.__eq__(other=complex(49.14174, 3507.071624))


def test_25():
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
    var_1 = "V)"
    assert var_1 == "V)"
    var_0.handle_endtag(tag=var_1)


def test_26():
    data_collection_.extract_property_records(raw_payload=3)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_2 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_3 = data_collection_.run_automated_collection()
    var_4 = data_collection_.format_collection_report(result=var_3)
    var_5 = hash
    var_6 = -609
    assert var_6 == -609
    var_7 = "condo8type"
    assert var_7 == "condo8type"
    var_8 = data_collection_.CollectionResult(
        sources_evaluated=var_5,
        sources_processed=var_2,
        sources_succeeded=var_5,
        sources_failed=var_6,
        total_extracted=var_3,
        duplicates_skipped=var_2,
        new_records_collected=1095.58,
        records_persisted=var_4,
        target_csv_path=var_5,
        collected_at=var_7,
    )
    assert isinstance(var_8, data_collection_.CollectionResult)
    assert var_8.sources_processed == []
    assert var_8.sources_failed == -609
    assert var_8.duplicates_skipped == []
    assert var_8.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_8.collected_at == "condo8type"
    assert var_8.source_statuses == []
    assert var_8.collected_records == []
    var_3.__eq__(other=var_4)
    var_10 = "%Sk[i|1Md"
    assert var_10 == "%Sk[i|1Md"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_10,
        source_type=var_10,
        status=var_10,
        new_count=None,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_10, include_registered_csv_sources=[]
    )
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_16 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_16, data_collection_._PropertyHtmlParser)
    assert var_16.convert_charrefs is True
    assert var_16.scripting is False
    assert var_16.rawdata == ""
    assert var_16.lasttag == "???"
    assert var_16.interesting == re.compile("[&<]")
    assert var_16.cdata_elem is None
    assert var_16.lineno == 1
    assert var_16.offset == 0
    assert var_16.json_ld_blocks == []
    assert var_16.html_records == []
    var_16.handle_data(data=None)
    data_collection_.generate_mock_collected_properties()


def test_27():
    data_collection_.extract_property_records(raw_payload=3)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: [728, -11.45]
    var_2 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_1)
    data_collection_.format_collection_report(result=var_2)
    var_4 = "%Sk[i|1Md"
    assert var_4 == "%Sk[i|1Md"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_4,
        source_type=var_4,
        status=var_4,
        new_count=None,
    )
    assert var_5 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6 = data_collection_.fetch_raw_collected_data(
        manager=var_4, include_registered_csv_sources=[]
    )
    var_7 = 2787
    assert var_7 == 2787
    var_8 = -1828
    assert var_8 == -1828
    var_9 = -1597
    assert var_9 == -1597
    var_10 = 1729
    assert var_10 == 1729
    var_11 = lambda *args, **kwargs: 2753
    var_12 = data_collection_.CollectionResult(
        sources_evaluated=var_7,
        sources_processed=var_8,
        sources_succeeded=var_9,
        sources_failed=var_10,
        total_extracted=var_5,
        duplicates_skipped=var_9,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_7,
        target_csv_path=var_5,
        collected_at=var_11,
        source_statuses=var_10,
        collected_records=var_6,
    )
    assert isinstance(var_12, data_collection_.CollectionResult)
    assert var_12.sources_evaluated == 2787
    assert var_12.sources_processed == -1828
    assert var_12.sources_succeeded == -1597
    assert var_12.sources_failed == 1729
    assert var_12.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_12.duplicates_skipped == -1597
    assert var_12.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_12.records_persisted == 2787
    assert var_12.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_12.source_statuses == 1729
    assert var_12.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_14 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_14)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_18.html_records == []
    var_18.handle_data(data=None)
    var_20 = lambda *args, **kwargs: [80, "4", False]
    var_21 = object
    var_22 = 2
    assert var_22 == 2
    var_23 = -307
    assert var_23 == -307
    var_24 = -2957
    assert var_24 == -2957
    var_25 = 154.1
    assert var_25 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_26 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_25
    )
    var_27 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_20,
        sources_succeeded=var_21,
        sources_failed=var_22,
        total_extracted=var_21,
        duplicates_skipped=var_22,
        new_records_collected=var_23,
        records_persisted=var_24,
        target_csv_path=var_23,
        collected_at="Source type (",
        collected_records=var_26,
    )
    assert isinstance(var_27, data_collection_.CollectionResult)
    assert var_27.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_27.sources_failed == 2
    assert var_27.duplicates_skipped == 2
    assert var_27.new_records_collected == -307
    assert var_27.records_persisted == -2957
    assert var_27.target_csv_path == -307
    assert var_27.collected_at == "Source type ("
    assert var_27.source_statuses == []
    assert var_27.collected_records == []
    var_28 = "%Sk[i|1Md"
    assert var_28 == "%Sk[i|1Md"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name=var_28,
        source_type=var_28,
        status=var_28,
        new_count=None,
    )
    assert var_29 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_28, include_registered_csv_sources=[]
    )
    var_31 = lambda *args, **kwargs: [728, -11.45]
    var_32 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_31)
    data_collection_.format_collection_report(result=var_32)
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
    data_collection_.generate_mock_collected_properties(count=var_8)


def test_28():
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
    var_1 = "V)"
    assert var_1 == "V)"
    var_0.handle_endtag(tag=var_1)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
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
    var_6.handle_data(data=None)
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    var_11 = data_collection_.format_collection_report(result=var_10)
    var_12 = hash
    var_13 = -609
    assert var_13 == -609
    var_14 = "condo8type"
    assert var_14 == "condo8type"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_9,
        sources_succeeded=var_12,
        sources_failed=var_13,
        total_extracted=var_10,
        duplicates_skipped=var_9,
        new_records_collected=1095.58,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_processed == []
    assert var_15.sources_failed == -609
    assert var_15.duplicates_skipped == []
    assert var_15.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_15.collected_at == "condo8type"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_17 = lambda *args, **kwargs: [728, -11.45]
    var_18 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_17)
    data_collection_.format_collection_report(result=var_18)
    var_20 = "%Sk[i|1Md"
    assert var_20 == "%Sk[i|1Md"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=var_20,
        source_type=var_20,
        status=var_20,
        new_count=None,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_22 = data_collection_.fetch_raw_collected_data(
        manager=var_20, include_registered_csv_sources=[]
    )
    var_23 = 2787
    assert var_23 == 2787
    var_24 = -1828
    assert var_24 == -1828
    var_25 = -1597
    assert var_25 == -1597
    var_26 = 1729
    assert var_26 == 1729
    var_27 = lambda *args, **kwargs: 2753
    var_28 = data_collection_.CollectionResult(
        sources_evaluated=var_23,
        sources_processed=var_24,
        sources_succeeded=var_25,
        sources_failed=var_26,
        total_extracted=var_21,
        duplicates_skipped=var_25,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_23,
        target_csv_path=var_21,
        collected_at=var_27,
        source_statuses=var_26,
        collected_records=var_22,
    )
    assert isinstance(var_28, data_collection_.CollectionResult)
    assert var_28.sources_evaluated == 2787
    assert var_28.sources_processed == -1828
    assert var_28.sources_succeeded == -1597
    assert var_28.sources_failed == 1729
    assert var_28.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_28.duplicates_skipped == -1597
    assert var_28.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_28.records_persisted == 2787
    assert var_28.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_28.source_statuses == 1729
    assert var_28.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_30 = data_collection_.run_automated_collection()
    var_31 = data_collection_.format_collection_report(result=var_30)
    var_32 = lambda *args, **kwargs: [728, -11.45]
    var_33 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_32)
    data_collection_.format_collection_report(result=var_33)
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
    assert var_35.html_records == []
    var_21.__eq__(other=var_31)


def test_29():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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


def test_30():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_9 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_11 = var_9[1]
    assert var_11 == 0


def test_31():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_2 = data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )
    var_3 = 2787
    assert var_3 == 2787
    var_4 = -1828
    assert var_4 == -1828
    var_5 = -1597
    assert var_5 == -1597
    var_6 = 1729
    assert var_6 == 1729
    var_7 = lambda *args, **kwargs: 2753
    var_8 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_4,
        sources_succeeded=var_5,
        sources_failed=var_6,
        total_extracted=var_1,
        duplicates_skipped=var_5,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_3,
        target_csv_path=var_1,
        collected_at=var_7,
        source_statuses=var_6,
        collected_records=var_2,
    )
    assert isinstance(var_8, data_collection_.CollectionResult)
    assert var_8.sources_evaluated == 2787
    assert var_8.sources_processed == -1828
    assert var_8.sources_succeeded == -1597
    assert var_8.sources_failed == 1729
    assert var_8.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_8.duplicates_skipped == -1597
    assert var_8.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_8.records_persisted == 2787
    assert var_8.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_8.source_statuses == 1729
    assert var_8.collected_records == []
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_9, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_13 = lambda *args, **kwargs: [80, "4", False]
    var_14 = object
    var_15 = 2
    assert var_15 == 2
    var_16 = -307
    assert var_16 == -307
    var_17 = -2957
    assert var_17 == -2957
    var_18 = 154.1
    assert var_18 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_19 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_18
    )
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_13,
        sources_succeeded=var_14,
        sources_failed=var_15,
        total_extracted=var_14,
        duplicates_skipped=var_15,
        new_records_collected=var_16,
        records_persisted=var_17,
        target_csv_path=var_16,
        collected_at="Source type (",
        collected_records=var_19,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_20.sources_failed == 2
    assert var_20.duplicates_skipped == 2
    assert var_20.new_records_collected == -307
    assert var_20.records_persisted == -2957
    assert var_20.target_csv_path == -307
    assert var_20.collected_at == "Source type ("
    assert var_20.source_statuses == []
    assert var_20.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_22 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_23 = data_collection_.run_automated_collection()
    var_24 = data_collection_.format_collection_report(result=var_23)
    var_25 = hash
    var_26 = -609
    assert var_26 == -609
    var_27 = "condo8type"
    assert var_27 == "condo8type"
    var_28 = data_collection_.CollectionResult(
        sources_evaluated=var_25,
        sources_processed=var_22,
        sources_succeeded=var_25,
        sources_failed=var_26,
        total_extracted=var_23,
        duplicates_skipped=var_22,
        new_records_collected=1095.58,
        records_persisted=var_24,
        target_csv_path=var_25,
        collected_at=var_27,
    )
    assert isinstance(var_28, data_collection_.CollectionResult)
    assert var_28.sources_processed == []
    assert var_28.sources_failed == -609
    assert var_28.duplicates_skipped == []
    assert var_28.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_28.collected_at == "condo8type"
    assert var_28.source_statuses == []
    assert var_28.collected_records == []
    var_23.__eq__(other=var_24)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_32 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_32)
    data_collection_.collect_from_registered_sources()


def test_32():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = lambda *args, **kwargs: [728, -11.45]
    var_9 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_8)
    var_10 = data_collection_.format_collection_report(result=var_9)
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
    var_12 = data_collection_.CollectionResult(
        sources_evaluated={"'? [y/N]: ": -1718.94},
        sources_processed=var_5,
        sources_succeeded=var_2,
        sources_failed=[],
        total_extracted=var_4,
        duplicates_skipped=var_10,
        new_records_collected=var_5,
        records_persisted=var_5,
        target_csv_path=var_10,
        collected_at=var_8,
    )
    assert isinstance(var_12, data_collection_.CollectionResult)
    assert var_12.sources_evaluated == {"'? [y/N]: ": -1718.94}
    assert var_12.sources_processed == -609
    assert var_12.sources_failed == []
    assert var_12.new_records_collected == -609
    assert var_12.records_persisted == -609
    assert var_12.source_statuses == []
    assert var_12.collected_records == []


def test_33():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_2 = "%Sk[i|1Md"
    assert var_2 == "%Sk[i|1Md"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_2,
        source_type=var_2,
        status=var_2,
        new_count=None,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_4 = data_collection_.fetch_raw_collected_data(
        manager=var_2, include_registered_csv_sources=[]
    )
    var_5 = 2787
    assert var_5 == 2787
    var_6 = -1828
    assert var_6 == -1828
    var_7 = -1597
    assert var_7 == -1597
    var_8 = 1729
    assert var_8 == 1729
    var_9 = lambda *args, **kwargs: 2753
    var_10 = data_collection_.CollectionResult(
        sources_evaluated=var_5,
        sources_processed=var_6,
        sources_succeeded=var_7,
        sources_failed=var_8,
        total_extracted=var_3,
        duplicates_skipped=var_7,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_5,
        target_csv_path=var_3,
        collected_at=var_9,
        source_statuses=var_8,
        collected_records=var_4,
    )
    assert isinstance(var_10, data_collection_.CollectionResult)
    assert var_10.sources_evaluated == 2787
    assert var_10.sources_processed == -1828
    assert var_10.sources_succeeded == -1597
    assert var_10.sources_failed == 1729
    assert var_10.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_10.duplicates_skipped == -1597
    assert var_10.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_10.records_persisted == 2787
    assert var_10.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_10.source_statuses == 1729
    assert var_10.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_12 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_13 = data_collection_.run_automated_collection()
    var_14 = data_collection_.format_collection_report(result=var_13)
    var_15 = hash
    var_16 = -609
    assert var_16 == -609
    var_17 = "condo8type"
    assert var_17 == "condo8type"
    var_18 = data_collection_.CollectionResult(
        sources_evaluated=var_15,
        sources_processed=var_12,
        sources_succeeded=var_15,
        sources_failed=var_16,
        total_extracted=var_13,
        duplicates_skipped=var_12,
        new_records_collected=1095.58,
        records_persisted=var_14,
        target_csv_path=var_15,
        collected_at=var_17,
    )
    assert isinstance(var_18, data_collection_.CollectionResult)
    assert var_18.sources_processed == []
    assert var_18.sources_failed == -609
    assert var_18.duplicates_skipped == []
    assert var_18.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_18.collected_at == "condo8type"
    assert var_18.source_statuses == []
    assert var_18.collected_records == []
    var_19 = "%Sk[i|1Md"
    assert var_19 == "%Sk[i|1Md"
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=var_19,
        source_type=var_19,
        status=var_19,
        new_count=None,
    )
    assert var_20 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_19, include_registered_csv_sources=[]
    )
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
    assert var_22.html_records == []
    var_23 = "V)"
    assert var_23 == "V)"
    var_22.handle_endtag(tag=var_23)
    data_collection_.extract_property_records(raw_payload=3)
    var_26 = "house,condo,condo,condo"
    assert var_26 == "house,condo,condo,condo"
    var_27 = "9I,/"
    assert var_27 == "9I,/"
    var_28 = 'H"lHzjz\x0cMK2c<;?b*<'
    assert var_28 == 'H"lHzjz\x0cMK2c<;?b*<'
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_26,
        source_name=var_27,
        source_type=var_8,
        status=var_19,
        error_message=var_28,
    )
    assert var_29 == SourceCollectionStatus(
        source_id="house,condo,condo,condo",
        source_name="9I,/",
        source_type=1729,
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message='H"lHzjz\x0cMK2c<;?b*<',
    )


def test_34():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
    var_4 = lambda *args, **kwargs: [728, -11.45]
    var_5 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_4)
    data_collection_.format_collection_report(result=var_5)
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
    var_8 = lambda *args, **kwargs: [728, -11.45]
    var_9 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_8)
    data_collection_.format_collection_report(result=var_9)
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
    var_12 = "V)"
    assert var_12 == "V)"
    var_11.handle_endtag(tag=var_12)
    var_14 = lambda *args, **kwargs: [728, -11.45]
    var_15 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_14)
    data_collection_.format_collection_report(result=var_15)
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
    assert var_17.html_records == []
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
    assert var_18.html_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_20 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_21 = data_collection_.run_automated_collection()
    var_22 = data_collection_.format_collection_report(result=var_21)
    var_23 = hash
    var_24 = -609
    assert var_24 == -609
    var_25 = "condo8type"
    assert var_25 == "condo8type"
    var_26 = data_collection_.CollectionResult(
        sources_evaluated=var_23,
        sources_processed=var_20,
        sources_succeeded=var_23,
        sources_failed=var_24,
        total_extracted=var_21,
        duplicates_skipped=var_20,
        new_records_collected=1095.58,
        records_persisted=var_22,
        target_csv_path=var_23,
        collected_at=var_25,
    )
    assert isinstance(var_26, data_collection_.CollectionResult)
    assert var_26.sources_processed == []
    assert var_26.sources_failed == -609
    assert var_26.duplicates_skipped == []
    assert var_26.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_26.collected_at == "condo8type"
    assert var_26.source_statuses == []
    assert var_26.collected_records == []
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
    assert var_27.html_records == []


def test_35():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_1)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_5 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_6 = data_collection_.run_automated_collection()
    var_7 = data_collection_.format_collection_report(result=var_6)
    var_8 = hash
    var_9 = -609
    assert var_9 == -609
    var_10 = "condo8type"
    assert var_10 == "condo8type"
    var_11 = data_collection_.CollectionResult(
        sources_evaluated=var_8,
        sources_processed=var_5,
        sources_succeeded=var_8,
        sources_failed=var_9,
        total_extracted=var_6,
        duplicates_skipped=var_5,
        new_records_collected=1095.58,
        records_persisted=var_7,
        target_csv_path=var_8,
        collected_at=var_10,
    )
    assert isinstance(var_11, data_collection_.CollectionResult)
    assert var_11.sources_processed == []
    assert var_11.sources_failed == -609
    assert var_11.duplicates_skipped == []
    assert var_11.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_11.collected_at == "condo8type"
    assert var_11.source_statuses == []
    assert var_11.collected_records == []
    var_12 = data_collection_.deduplicate_property_records(new_records=())
    var_14 = var_12[1]
    assert var_14 == 0


def test_36():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    var_3 = "%Sk[i|1Md"
    assert var_3 == "%Sk[i|1Md"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_3,
        source_type=var_3,
        status=var_3,
        new_count=None,
    )
    assert var_4 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = data_collection_.fetch_raw_collected_data(
        manager=var_3, include_registered_csv_sources=[]
    )
    var_6 = 2787
    assert var_6 == 2787
    var_7 = -1828
    assert var_7 == -1828
    var_8 = -1597
    assert var_8 == -1597
    var_9 = 1729
    assert var_9 == 1729
    var_10 = lambda *args, **kwargs: 2753
    var_11 = data_collection_.CollectionResult(
        sources_evaluated=var_6,
        sources_processed=var_7,
        sources_succeeded=var_8,
        sources_failed=var_9,
        total_extracted=var_4,
        duplicates_skipped=var_8,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_6,
        target_csv_path=var_4,
        collected_at=var_10,
        source_statuses=var_9,
        collected_records=var_5,
    )
    assert isinstance(var_11, data_collection_.CollectionResult)
    assert var_11.sources_evaluated == 2787
    assert var_11.sources_processed == -1828
    assert var_11.sources_succeeded == -1597
    assert var_11.sources_failed == 1729
    assert var_11.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_11.duplicates_skipped == -1597
    assert var_11.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_11.records_persisted == 2787
    assert var_11.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_11.source_statuses == 1729
    assert var_11.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_13 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_13)
    data_collection_.extract_property_records(raw_payload=3)
    var_16 = "%Sk[i|1Md"
    assert var_16 == "%Sk[i|1Md"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_16,
        source_type=var_16,
        status=var_16,
        new_count=None,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_18 = data_collection_.fetch_raw_collected_data(
        manager=var_16, include_registered_csv_sources=[]
    )
    var_19 = data_collection_.extract_property_records(raw_payload=3)
    var_20 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_21 = data_collection_.run_automated_collection()
    var_22 = data_collection_.format_collection_report(result=var_21)
    var_23 = hash
    var_24 = -609
    assert var_24 == -609
    var_25 = "condo8type"
    assert var_25 == "condo8type"
    var_26 = data_collection_.CollectionResult(
        sources_evaluated=var_23,
        sources_processed=var_20,
        sources_succeeded=var_23,
        sources_failed=var_24,
        total_extracted=var_21,
        duplicates_skipped=var_20,
        new_records_collected=1095.58,
        records_persisted=var_22,
        target_csv_path=var_23,
        collected_at=var_25,
    )
    assert isinstance(var_26, data_collection_.CollectionResult)
    assert var_26.sources_processed == []
    assert var_26.sources_failed == -609
    assert var_26.duplicates_skipped == []
    assert var_26.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_26.collected_at == "condo8type"
    assert var_26.source_statuses == []
    assert var_26.collected_records == []
    var_27 = "%Sk[i|1Md"
    assert var_27 == "%Sk[i|1Md"
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_27,
        source_name=var_27,
        source_type=var_27,
        status=var_27,
        new_count=None,
    )
    assert var_28 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_29 = 837
    assert var_29 == 837
    data_collection_.CollectionResult(
        sources_evaluated=var_21,
        sources_processed=var_6,
        sources_succeeded=complex(-2043.313754, -2672.0),
        sources_failed=var_19,
        total_extracted=var_29,
        duplicates_skipped=-910,
        new_records_collected=var_5,
        records_persisted=-950.29,
        target_csv_path=var_18,
        collected_at=var_27,
    )


def test_37():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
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
    var_5 = "V)"
    assert var_5 == "V)"
    var_4.handle_endtag(tag=var_5)
    data_collection_.extract_property_records(raw_payload=3)
    var_8 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_9 = data_collection_.run_automated_collection()
    var_10 = data_collection_.format_collection_report(result=var_9)
    var_11 = hash
    var_12 = -609
    assert var_12 == -609
    var_13 = "condo8type"
    assert var_13 == "condo8type"
    var_14 = data_collection_.CollectionResult(
        sources_evaluated=var_11,
        sources_processed=var_8,
        sources_succeeded=var_11,
        sources_failed=var_12,
        total_extracted=var_9,
        duplicates_skipped=var_8,
        new_records_collected=1095.58,
        records_persisted=var_10,
        target_csv_path=var_11,
        collected_at=var_13,
    )
    assert isinstance(var_14, data_collection_.CollectionResult)
    assert var_14.sources_processed == []
    assert var_14.sources_failed == -609
    assert var_14.duplicates_skipped == []
    assert var_14.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_14.collected_at == "condo8type"
    assert var_14.source_statuses == []
    assert var_14.collected_records == []
    var_9.__eq__(other=var_10)
    var_16 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_16, data_collection_._PropertyHtmlParser)
    assert var_16.convert_charrefs is True
    assert var_16.scripting is False
    assert var_16.rawdata == ""
    assert var_16.lasttag == "???"
    assert var_16.interesting == re.compile("[&<]")
    assert var_16.cdata_elem is None
    assert var_16.lineno == 1
    assert var_16.offset == 0
    assert var_16.json_ld_blocks == []
    assert var_16.html_records == []


def test_38():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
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
    var_5 = "V)"
    assert var_5 == "V)"
    var_4.handle_endtag(tag=var_5)
    var_4.handle_endtag(tag=var_5)


def test_39():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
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
    var_5 = "V)"
    assert var_5 == "V)"
    var_4.handle_endtag(tag=var_5)
    data_collection_.extract_property_records(raw_payload=3)
    var_8 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_9 = data_collection_.run_automated_collection()
    var_10 = data_collection_.format_collection_report(result=var_9)
    var_11 = hash
    var_12 = -609
    assert var_12 == -609
    var_13 = "condo8type"
    assert var_13 == "condo8type"
    var_14 = data_collection_.CollectionResult(
        sources_evaluated=var_11,
        sources_processed=var_8,
        sources_succeeded=var_11,
        sources_failed=var_12,
        total_extracted=var_9,
        duplicates_skipped=var_8,
        new_records_collected=1095.58,
        records_persisted=var_10,
        target_csv_path=var_11,
        collected_at=var_13,
    )
    assert isinstance(var_14, data_collection_.CollectionResult)
    assert var_14.sources_processed == []
    assert var_14.sources_failed == -609
    assert var_14.duplicates_skipped == []
    assert var_14.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_14.collected_at == "condo8type"
    assert var_14.source_statuses == []
    assert var_14.collected_records == []
    var_15 = lambda *args, **kwargs: [728, -11.45]
    var_16 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_15)
    var_17 = data_collection_.format_collection_report(result=var_16)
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
    assert var_18.html_records == []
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
    assert var_19.html_records == []
    var_20 = "%Sk[i|1Md"
    assert var_20 == "%Sk[i|1Md"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=var_20,
        source_type=var_20,
        status=var_20,
        new_count=None,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_22 = data_collection_.fetch_raw_collected_data(
        manager=var_20, include_registered_csv_sources=[]
    )
    var_23 = 2787
    assert var_23 == 2787
    var_24 = -1828
    assert var_24 == -1828
    var_25 = -1597
    assert var_25 == -1597
    var_26 = 1729
    assert var_26 == 1729
    var_27 = lambda *args, **kwargs: 2753
    var_28 = data_collection_.CollectionResult(
        sources_evaluated=var_23,
        sources_processed=var_24,
        sources_succeeded=var_25,
        sources_failed=var_26,
        total_extracted=var_21,
        duplicates_skipped=var_25,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_23,
        target_csv_path=var_21,
        collected_at=var_27,
        source_statuses=var_26,
        collected_records=var_22,
    )
    assert isinstance(var_28, data_collection_.CollectionResult)
    assert var_28.sources_evaluated == 2787
    assert var_28.sources_processed == -1828
    assert var_28.sources_succeeded == -1597
    assert var_28.sources_failed == 1729
    assert var_28.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_28.duplicates_skipped == -1597
    assert var_28.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_28.records_persisted == 2787
    assert var_28.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_28.source_statuses == 1729
    assert var_28.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_31.html_records == []
    var_31.handle_data(data=None)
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
    var_34 = "V)"
    assert var_34 == "V)"
    var_33.handle_endtag(tag=var_34)
    var_33.handle_endtag(tag=var_34)
    var_37 = "%Sk[i|1Md"
    assert var_37 == "%Sk[i|1Md"
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=var_37,
        source_name=var_37,
        source_type=var_37,
        status=var_37,
        new_count=None,
    )
    assert var_38 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_39 = "3-xL2\\Aeni"
    assert var_39 == "3-xL2\\Aeni"
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_27,
        source_type=var_37,
        status=var_39,
        error_message=set(),
    )
    assert isinstance(var_40, data_collection_.SourceCollectionStatus)
    assert var_40.source_type == "%Sk[i|1Md"
    assert var_40.status == "3-xL2\\Aeni"
    assert var_40.extracted_count == 0
    assert var_40.new_count == 0
    assert var_40.duplicates_skipped == 0
    assert var_40.error_message == set()


def test_40():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    var_4 = "%Sk[i|1Md"
    assert var_4 == "%Sk[i|1Md"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_4,
        source_type=var_4,
        status=var_4,
        new_count=None,
    )
    assert var_5 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_4, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_9.handle_data(data=None)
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
    var_12 = "V)"
    assert var_12 == "V)"
    var_11.handle_endtag(tag=var_12)
    var_11.handle_endtag(tag=var_12)
    var_15 = "%Sk[i|1Md"
    assert var_15 == "%Sk[i|1Md"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=var_15,
        source_type=var_15,
        status=var_15,
        new_count=None,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_17 = data_collection_.fetch_raw_collected_data(
        manager=var_15, include_registered_csv_sources=[]
    )
    var_18 = 2787
    assert var_18 == 2787
    var_19 = -1828
    assert var_19 == -1828
    var_20 = -1597
    assert var_20 == -1597
    var_21 = 1729
    assert var_21 == 1729
    var_22 = lambda *args, **kwargs: 2753
    var_23 = data_collection_.CollectionResult(
        sources_evaluated=var_18,
        sources_processed=var_19,
        sources_succeeded=var_20,
        sources_failed=var_21,
        total_extracted=var_16,
        duplicates_skipped=var_20,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_18,
        target_csv_path=var_16,
        collected_at=var_22,
        source_statuses=var_21,
        collected_records=var_17,
    )
    assert isinstance(var_23, data_collection_.CollectionResult)
    assert var_23.sources_evaluated == 2787
    assert var_23.sources_processed == -1828
    assert var_23.sources_succeeded == -1597
    assert var_23.sources_failed == 1729
    assert var_23.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_23.duplicates_skipped == -1597
    assert var_23.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_23.records_persisted == 2787
    assert var_23.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_23.source_statuses == 1729
    assert var_23.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_25 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_26 = data_collection_.run_automated_collection()
    var_27 = data_collection_.format_collection_report(result=var_26)
    var_28 = hash
    var_29 = -609
    assert var_29 == -609
    var_30 = "condo8type"
    assert var_30 == "condo8type"
    var_31 = data_collection_.CollectionResult(
        sources_evaluated=var_28,
        sources_processed=var_25,
        sources_succeeded=var_28,
        sources_failed=var_29,
        total_extracted=var_26,
        duplicates_skipped=var_25,
        new_records_collected=1095.58,
        records_persisted=var_27,
        target_csv_path=var_28,
        collected_at=var_30,
    )
    assert isinstance(var_31, data_collection_.CollectionResult)
    assert var_31.sources_processed == []
    assert var_31.sources_failed == -609
    assert var_31.duplicates_skipped == []
    assert var_31.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_31.collected_at == "condo8type"
    assert var_31.source_statuses == []
    assert var_31.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_33 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_33)
    data_collection_.format_collection_report(result=var_31)


def test_41():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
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


def test_42():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_11.html_records == []
    var_12 = var_11.handle_data(data=None)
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
    data_collection_.extract_property_records(raw_payload=3)
    var_15 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_16 = data_collection_.run_automated_collection()
    var_17 = data_collection_.format_collection_report(result=var_16)
    var_18 = hash
    var_19 = -609
    assert var_19 == -609
    var_20 = "condo8type"
    assert var_20 == "condo8type"
    var_21 = data_collection_.CollectionResult(
        sources_evaluated=var_18,
        sources_processed=var_15,
        sources_succeeded=var_18,
        sources_failed=var_19,
        total_extracted=var_16,
        duplicates_skipped=var_15,
        new_records_collected=1095.58,
        records_persisted=var_17,
        target_csv_path=var_18,
        collected_at=var_20,
    )
    assert isinstance(var_21, data_collection_.CollectionResult)
    assert var_21.sources_processed == []
    assert var_21.sources_failed == -609
    assert var_21.duplicates_skipped == []
    assert var_21.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_21.collected_at == "condo8type"
    assert var_21.source_statuses == []
    assert var_21.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_24.html_records == []
    var_24.handle_data(data=None)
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
    assert var_26.html_records == []
    var_27 = "V)"
    assert var_27 == "V)"
    var_26.handle_endtag(tag=var_27)
    var_26.handle_endtag(tag=var_27)
    var_30 = lambda *args, **kwargs: [728, -11.45]
    var_31 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_30)
    data_collection_.format_collection_report(result=var_31)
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
    var_34 = "%Sk[i|1Md"
    assert var_34 == "%Sk[i|1Md"
    var_35 = data_collection_.SourceCollectionStatus(
        source_id=var_34,
        source_name=var_34,
        source_type=var_34,
        status=var_34,
        new_count=None,
    )
    assert var_35 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_37 = 1762
    assert var_37 == 1762
    var_38 = "76y=.v)"
    assert var_38 == "76y=.v)"
    var_39 = data_collection_.SourceCollectionStatus(
        source_id={
            "Source is inactive": -124,
            "Path to JSON source registry file (default: ": 2,
            "DE": 70,
        },
        source_name=var_4,
        source_type=var_12,
        status=var_3,
        new_count=var_37,
        error_message=var_38,
    )
    assert isinstance(var_39, data_collection_.SourceCollectionStatus)
    assert var_39.source_id == {
        "Source is inactive": -124,
        "Path to JSON source registry file (default: ": 2,
        "DE": 70,
    }
    assert var_39.source_type is None
    assert var_39.extracted_count == 0
    assert var_39.new_count == 1762
    assert var_39.duplicates_skipped == 0
    assert var_39.error_message == "76y=.v)"


def test_43():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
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
    var_6 = "V)"
    assert var_6 == "V)"
    var_5.handle_endtag(tag=var_6)
    var_8 = lambda *args, **kwargs: [728, -11.45]
    var_9 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_8)
    data_collection_.format_collection_report(result=var_9)
    var_11 = lambda *args, **kwargs: [728, -11.45]
    var_12 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_11)
    data_collection_.format_collection_report(result=var_12)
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
    assert var_14.html_records == []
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
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_18.html_records == []
    var_18.handle_data(data=None)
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
    var_21 = "V)"
    assert var_21 == "V)"
    var_20.handle_endtag(tag=var_21)
    var_20.handle_endtag(tag=var_21)
    var_24 = "%Sk[i|1Md"
    assert var_24 == "%Sk[i|1Md"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=var_24,
        source_type=var_24,
        status=var_24,
        new_count=None,
    )
    assert var_25 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_24, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_29.html_records == []
    var_29.handle_data(data=None)
    data_collection_.extract_property_records(raw_payload=3)
    var_32 = "%Sk[i|1Md"
    assert var_32 == "%Sk[i|1Md"
    var_33 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=var_32,
        source_type=var_32,
        status=var_32,
        new_count=None,
    )
    assert var_33 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_35 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_36 = data_collection_.run_automated_collection()
    var_37 = data_collection_.format_collection_report(result=var_36)
    var_38 = hash
    var_39 = -609
    assert var_39 == -609
    var_40 = "condo8type"
    assert var_40 == "condo8type"
    var_41 = data_collection_.CollectionResult(
        sources_evaluated=var_38,
        sources_processed=var_35,
        sources_succeeded=var_38,
        sources_failed=var_39,
        total_extracted=var_36,
        duplicates_skipped=var_35,
        new_records_collected=1095.58,
        records_persisted=var_37,
        target_csv_path=var_38,
        collected_at=var_40,
    )
    assert isinstance(var_41, data_collection_.CollectionResult)
    assert var_41.sources_processed == []
    assert var_41.sources_failed == -609
    assert var_41.duplicates_skipped == []
    assert var_41.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_41.collected_at == "condo8type"
    assert var_41.source_statuses == []
    assert var_41.collected_records == []
    var_36.__eq__(other=var_37)
    var_5.handle_endtag(tag=var_37)


def test_44():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    var_9 = lambda *args, **kwargs: [728, -11.45]
    var_10 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_9)
    data_collection_.format_collection_report(result=var_10)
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
    var_14 = "%Sk[i|1Md"
    assert var_14 == "%Sk[i|1Md"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_14,
        source_type=var_14,
        status=var_14,
        new_count=None,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_16 = lambda *args, **kwargs: [80, "4", False]
    var_17 = object
    var_18 = 2
    assert var_18 == 2
    var_19 = -307
    assert var_19 == -307
    var_20 = -2957
    assert var_20 == -2957
    var_21 = 154.1
    assert var_21 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_22 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_21
    )
    var_23 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_16,
        sources_succeeded=var_17,
        sources_failed=var_18,
        total_extracted=var_17,
        duplicates_skipped=var_18,
        new_records_collected=var_19,
        records_persisted=var_20,
        target_csv_path=var_19,
        collected_at="Source type (",
        collected_records=var_22,
    )
    assert isinstance(var_23, data_collection_.CollectionResult)
    assert var_23.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_23.sources_failed == 2
    assert var_23.duplicates_skipped == 2
    assert var_23.new_records_collected == -307
    assert var_23.records_persisted == -2957
    assert var_23.target_csv_path == -307
    assert var_23.collected_at == "Source type ("
    assert var_23.source_statuses == []
    assert var_23.collected_records == []
    var_24 = data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_26.html_records == []
    var_26.handle_data(data=None)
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
    var_29 = "V)"
    assert var_29 == "V)"
    var_28.handle_endtag(tag=var_29)
    var_31 = "%Sk[i|1Md"
    assert var_31 == "%Sk[i|1Md"
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_31,
        source_name=var_31,
        source_type=var_31,
        status=var_31,
        new_count=None,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_31, include_registered_csv_sources=[]
    )
    var_34 = data_collection_.deduplicate_property_records(new_records=var_24)
    var_36 = var_34[1]
    assert var_36 == 0


def test_45():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
    var_4 = lambda *args, **kwargs: [80, "4", False]
    var_5 = object
    var_6 = 2
    assert var_6 == 2
    var_7 = -307
    assert var_7 == -307
    var_8 = -2957
    assert var_8 == -2957
    var_9 = 154.1
    assert var_9 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_10 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_9
    )
    var_11 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_4,
        sources_succeeded=var_5,
        sources_failed=var_6,
        total_extracted=var_5,
        duplicates_skipped=var_6,
        new_records_collected=var_7,
        records_persisted=var_8,
        target_csv_path=var_7,
        collected_at="Source type (",
        collected_records=var_10,
    )
    assert isinstance(var_11, data_collection_.CollectionResult)
    assert var_11.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_11.sources_failed == 2
    assert var_11.duplicates_skipped == 2
    assert var_11.new_records_collected == -307
    assert var_11.records_persisted == -2957
    assert var_11.target_csv_path == -307
    assert var_11.collected_at == "Source type ("
    assert var_11.source_statuses == []
    assert var_11.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_14 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_15 = data_collection_.run_automated_collection()
    var_16 = data_collection_.format_collection_report(result=var_15)
    var_17 = hash
    var_18 = -609
    assert var_18 == -609
    var_19 = "condo8type"
    assert var_19 == "condo8type"
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=var_17,
        sources_processed=var_14,
        sources_succeeded=var_17,
        sources_failed=var_18,
        total_extracted=var_15,
        duplicates_skipped=var_14,
        new_records_collected=1095.58,
        records_persisted=var_16,
        target_csv_path=var_17,
        collected_at=var_19,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_processed == []
    assert var_20.sources_failed == -609
    assert var_20.duplicates_skipped == []
    assert var_20.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_20.collected_at == "condo8type"
    assert var_20.source_statuses == []
    assert var_20.collected_records == []
    var_21 = lambda *args, **kwargs: [728, -11.45]
    var_22 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_21)
    data_collection_.format_collection_report(result=var_22)
    var_24 = lambda *args, **kwargs: [728, -11.45]
    var_25 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_24)
    data_collection_.format_collection_report(result=var_25)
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
    assert var_27.html_records == []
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
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_31.html_records == []
    var_31.handle_data(data=None)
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
    var_34 = '5-#8"@&@)'
    assert var_34 == '5-#8"@&@)'
    var_35 = data_collection_.SourceCollectionStatus(
        source_id=var_34,
        source_name=5,
        source_type=True,
        status=var_21,
        new_count=var_7,
    )
    assert isinstance(var_35, data_collection_.SourceCollectionStatus)
    assert var_35.source_id == '5-#8"@&@)'
    assert var_35.source_name == 5
    assert var_35.source_type is True
    assert var_35.extracted_count == 0
    assert var_35.new_count == -307
    assert var_35.duplicates_skipped == 0
    assert var_35.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


def test_46():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )
    var_3 = "%Sk[i|1Md"
    assert var_3 == "%Sk[i|1Md"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_3,
        source_type=var_3,
        status=var_3,
        new_count=None,
    )
    assert var_4 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_6 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_7 = data_collection_.run_automated_collection()
    var_8 = data_collection_.format_collection_report(result=var_7)
    var_9 = hash
    var_10 = -609
    assert var_10 == -609
    var_11 = "condo8type"
    assert var_11 == "condo8type"
    var_12 = data_collection_.CollectionResult(
        sources_evaluated=var_9,
        sources_processed=var_6,
        sources_succeeded=var_9,
        sources_failed=var_10,
        total_extracted=var_7,
        duplicates_skipped=var_6,
        new_records_collected=1095.58,
        records_persisted=var_8,
        target_csv_path=var_9,
        collected_at=var_11,
    )
    assert isinstance(var_12, data_collection_.CollectionResult)
    assert var_12.sources_processed == []
    assert var_12.sources_failed == -609
    assert var_12.duplicates_skipped == []
    assert var_12.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_12.collected_at == "condo8type"
    assert var_12.source_statuses == []
    assert var_12.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_14 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_15 = data_collection_.run_automated_collection()
    var_16 = data_collection_.format_collection_report(result=var_15)
    var_17 = hash
    var_18 = -609
    assert var_18 == -609
    var_19 = "condo8type"
    assert var_19 == "condo8type"
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=var_17,
        sources_processed=var_14,
        sources_succeeded=var_17,
        sources_failed=var_18,
        total_extracted=var_15,
        duplicates_skipped=var_14,
        new_records_collected=1095.58,
        records_persisted=var_16,
        target_csv_path=var_17,
        collected_at=var_19,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_processed == []
    assert var_20.sources_failed == -609
    assert var_20.duplicates_skipped == []
    assert var_20.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_20.collected_at == "condo8type"
    assert var_20.source_statuses == []
    assert var_20.collected_records == []
    var_15.__eq__(other=var_16)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_23 = -1244
    assert var_23 == -1244
    var_24 = 3413
    assert var_24 == 3413
    var_25 = "condo"
    assert var_25 == "condo"
    var_26 = data_collection_.CollectionResult(
        sources_evaluated=var_23,
        sources_processed=var_18,
        sources_succeeded=False,
        sources_failed=var_24,
        total_extracted=var_9,
        duplicates_skipped=var_4,
        new_records_collected="4^MBjEY}BZzv",
        records_persisted=var_3,
        target_csv_path=-2261.31,
        collected_at=var_25,
    )
    assert isinstance(var_26, data_collection_.CollectionResult)
    assert var_26.sources_evaluated == -1244
    assert var_26.sources_processed == -609
    assert var_26.sources_succeeded is False
    assert var_26.sources_failed == 3413
    assert var_26.duplicates_skipped == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_26.new_records_collected == "4^MBjEY}BZzv"
    assert var_26.records_persisted == "%Sk[i|1Md"
    assert var_26.target_csv_path == pytest.approx(-2261.31, abs=0.01, rel=0.01)
    assert var_26.collected_at == "condo"
    assert var_26.source_statuses == []
    assert var_26.collected_records == []


def test_47():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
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
    var_5 = "V)"
    assert var_5 == "V)"
    var_4.handle_endtag(tag=var_5)
    var_4.handle_endtag(tag=var_5)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_10.html_records == []
    var_10.handle_data(data=None)
    data_collection_.generate_mock_collected_properties()


def test_48():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_4.handle_data(data=None)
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
    var_7 = "V)"
    assert var_7 == "V)"
    var_6.handle_endtag(tag=var_7)
    var_6.handle_endtag(tag=var_7)
    var_10 = lambda *args, **kwargs: [80, "4", False]
    var_11 = object
    var_12 = 2
    assert var_12 == 2
    var_13 = -307
    assert var_13 == -307
    var_14 = -2957
    assert var_14 == -2957
    var_15 = 154.1
    assert var_15 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_16 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_15
    )
    var_17 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_10,
        sources_succeeded=var_11,
        sources_failed=var_12,
        total_extracted=var_11,
        duplicates_skipped=var_12,
        new_records_collected=var_13,
        records_persisted=var_14,
        target_csv_path=var_13,
        collected_at="Source type (",
        collected_records=var_16,
    )
    assert isinstance(var_17, data_collection_.CollectionResult)
    assert var_17.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_17.sources_failed == 2
    assert var_17.duplicates_skipped == 2
    assert var_17.new_records_collected == -307
    assert var_17.records_persisted == -2957
    assert var_17.target_csv_path == -307
    assert var_17.collected_at == "Source type ("
    assert var_17.source_statuses == []
    assert var_17.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_19 = "%Sk[i|1Md"
    assert var_19 == "%Sk[i|1Md"
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=var_19,
        source_type=var_19,
        status=var_19,
        new_count=None,
    )
    assert var_20 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_19, include_registered_csv_sources=[]
    )
    var_22 = lambda *args, **kwargs: [728, -11.45]
    var_23 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_22)
    data_collection_.format_collection_report(result=var_23)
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
    assert var_25.html_records == []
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
    assert var_26.html_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_28 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_29 = data_collection_.run_automated_collection()
    var_30 = data_collection_.format_collection_report(result=var_29)
    var_31 = hash
    var_32 = -609
    assert var_32 == -609
    var_33 = "condo8type"
    assert var_33 == "condo8type"
    var_34 = data_collection_.CollectionResult(
        sources_evaluated=var_31,
        sources_processed=var_28,
        sources_succeeded=var_31,
        sources_failed=var_32,
        total_extracted=var_29,
        duplicates_skipped=var_28,
        new_records_collected=1095.58,
        records_persisted=var_30,
        target_csv_path=var_31,
        collected_at=var_33,
    )
    assert isinstance(var_34, data_collection_.CollectionResult)
    assert var_34.sources_processed == []
    assert var_34.sources_failed == -609
    assert var_34.duplicates_skipped == []
    assert var_34.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_34.collected_at == "condo8type"
    assert var_34.source_statuses == []
    assert var_34.collected_records == []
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
    assert var_35.html_records == []


def test_49():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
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
    var_4 = "V)"
    assert var_4 == "V)"
    var_3.handle_endtag(tag=var_4)
    var_6 = "%Sk[i|1Md"
    assert var_6 == "%Sk[i|1Md"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=var_6,
        source_type=var_6,
        status=var_6,
        new_count=None,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_8 = data_collection_.fetch_raw_collected_data(
        manager=var_6, include_registered_csv_sources=[]
    )
    var_9 = 2787
    assert var_9 == 2787
    var_10 = -1828
    assert var_10 == -1828
    var_11 = -1597
    assert var_11 == -1597
    var_12 = 1729
    assert var_12 == 1729
    var_13 = lambda *args, **kwargs: 2753
    var_14 = data_collection_.CollectionResult(
        sources_evaluated=var_9,
        sources_processed=var_10,
        sources_succeeded=var_11,
        sources_failed=var_12,
        total_extracted=var_7,
        duplicates_skipped=var_11,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_9,
        target_csv_path=var_7,
        collected_at=var_13,
        source_statuses=var_12,
        collected_records=var_8,
    )
    assert isinstance(var_14, data_collection_.CollectionResult)
    assert var_14.sources_evaluated == 2787
    assert var_14.sources_processed == -1828
    assert var_14.sources_succeeded == -1597
    assert var_14.sources_failed == 1729
    assert var_14.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_14.duplicates_skipped == -1597
    assert var_14.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_14.records_persisted == 2787
    assert var_14.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_14.source_statuses == 1729
    assert var_14.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_17.html_records == []
    var_17.handle_data(data=None)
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
    assert var_19.html_records == []
    var_20 = "V)"
    assert var_20 == "V)"
    var_19.handle_endtag(tag=var_20)
    var_19.handle_endtag(tag=var_20)
    var_23 = lambda *args, **kwargs: [80, "4", False]
    var_24 = object
    var_25 = 2
    assert var_25 == 2
    var_26 = -307
    assert var_26 == -307
    var_27 = -2957
    assert var_27 == -2957
    var_28 = 154.1
    assert var_28 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_29 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_28
    )
    var_30 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_23,
        sources_succeeded=var_24,
        sources_failed=var_25,
        total_extracted=var_24,
        duplicates_skipped=var_25,
        new_records_collected=var_26,
        records_persisted=var_27,
        target_csv_path=var_26,
        collected_at="Source type (",
        collected_records=var_29,
    )
    assert isinstance(var_30, data_collection_.CollectionResult)
    assert var_30.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_30.sources_failed == 2
    assert var_30.duplicates_skipped == 2
    assert var_30.new_records_collected == -307
    assert var_30.records_persisted == -2957
    assert var_30.target_csv_path == -307
    assert var_30.collected_at == "Source type ("
    assert var_30.source_statuses == []
    assert var_30.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_32 = "%Sk[i|1Md"
    assert var_32 == "%Sk[i|1Md"
    var_33 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=var_32,
        source_type=var_32,
        status=var_32,
        new_count=None,
    )
    assert var_33 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_34 = lambda *args, **kwargs: [728, -11.45]
    var_35 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_34)
    var_36 = data_collection_.format_collection_report(result=var_35)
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
    assert var_37.html_records == []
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
    assert var_38.html_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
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
    assert var_41.html_records == []
    var_41.handle_data(data=None)
    data_collection_.extract_property_records(raw_payload=3)
    var_44 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_45 = data_collection_.run_automated_collection()
    var_46 = data_collection_.format_collection_report(result=var_45)
    var_47 = hash
    var_48 = -609
    assert var_48 == -609
    var_49 = "condo8type"
    assert var_49 == "condo8type"
    var_50 = data_collection_.CollectionResult(
        sources_evaluated=var_47,
        sources_processed=var_44,
        sources_succeeded=var_47,
        sources_failed=var_48,
        total_extracted=var_45,
        duplicates_skipped=var_44,
        new_records_collected=1095.58,
        records_persisted=var_46,
        target_csv_path=var_47,
        collected_at=var_49,
    )
    assert isinstance(var_50, data_collection_.CollectionResult)
    assert var_50.sources_processed == []
    assert var_50.sources_failed == -609
    assert var_50.duplicates_skipped == []
    assert var_50.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_50.collected_at == "condo8type"
    assert var_50.source_statuses == []
    assert var_50.collected_records == []
    var_45.__eq__(other=var_46)
    var_17.handle_starttag(tag=var_36, attrs=var_29)


def test_50():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    var_3 = "%Sk[i|1Md"
    assert var_3 == "%Sk[i|1Md"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_3,
        source_type=var_3,
        status=var_3,
        new_count=None,
    )
    assert var_4 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_7 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_8 = data_collection_.run_automated_collection()
    var_9 = data_collection_.format_collection_report(result=var_8)
    var_10 = hash
    var_11 = -609
    assert var_11 == -609
    var_12 = "condo8type"
    assert var_12 == "condo8type"
    var_13 = data_collection_.CollectionResult(
        sources_evaluated=var_10,
        sources_processed=var_7,
        sources_succeeded=var_10,
        sources_failed=var_11,
        total_extracted=var_8,
        duplicates_skipped=var_7,
        new_records_collected=1095.58,
        records_persisted=var_9,
        target_csv_path=var_10,
        collected_at=var_12,
    )
    assert isinstance(var_13, data_collection_.CollectionResult)
    assert var_13.sources_processed == []
    assert var_13.sources_failed == -609
    assert var_13.duplicates_skipped == []
    assert var_13.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_13.collected_at == "condo8type"
    assert var_13.source_statuses == []
    assert var_13.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_17.html_records == []
    var_17.handle_data(data=None)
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
    assert var_19.html_records == []
    var_20 = "V)"
    assert var_20 == "V)"
    var_19.handle_endtag(tag=var_20)
    data_collection_.extract_property_records(raw_payload=3)
    var_23 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_24 = data_collection_.run_automated_collection()
    var_25 = data_collection_.format_collection_report(result=var_24)
    var_26 = hash
    var_27 = -609
    assert var_27 == -609
    var_28 = "condo8type"
    assert var_28 == "condo8type"
    var_29 = data_collection_.CollectionResult(
        sources_evaluated=var_26,
        sources_processed=var_23,
        sources_succeeded=var_26,
        sources_failed=var_27,
        total_extracted=var_24,
        duplicates_skipped=var_23,
        new_records_collected=1095.58,
        records_persisted=var_25,
        target_csv_path=var_26,
        collected_at=var_28,
    )
    assert isinstance(var_29, data_collection_.CollectionResult)
    assert var_29.sources_processed == []
    assert var_29.sources_failed == -609
    assert var_29.duplicates_skipped == []
    assert var_29.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_29.collected_at == "condo8type"
    assert var_29.source_statuses == []
    assert var_29.collected_records == []
    var_24.__eq__(other=var_25)
    var_31 = "%Sk[i|1Md"
    assert var_31 == "%Sk[i|1Md"
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_31,
        source_name=var_31,
        source_type=var_31,
        status=var_31,
        new_count=None,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_31, include_registered_csv_sources=[]
    )
    var_34 = lambda *args, **kwargs: [728, -11.45]
    var_35 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_34)
    data_collection_.format_collection_report(result=var_35)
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
    assert var_37.html_records == []
    var_38 = data_collection_.deduplicate_property_records(
        new_records=var_7, ignored_urls=var_34
    )
    var_40 = var_38[1]
    assert var_40 == 0


def test_51():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    data_collection_.extract_property_records(raw_payload=3)
    var_5 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_6 = data_collection_.run_automated_collection()
    var_7 = data_collection_.format_collection_report(result=var_6)
    var_8 = hash
    var_9 = -609
    assert var_9 == -609
    var_10 = "condo8type"
    assert var_10 == "condo8type"
    var_11 = data_collection_.CollectionResult(
        sources_evaluated=var_8,
        sources_processed=var_5,
        sources_succeeded=var_8,
        sources_failed=var_9,
        total_extracted=var_6,
        duplicates_skipped=var_5,
        new_records_collected=1095.58,
        records_persisted=var_7,
        target_csv_path=var_8,
        collected_at=var_10,
    )
    assert isinstance(var_11, data_collection_.CollectionResult)
    assert var_11.sources_processed == []
    assert var_11.sources_failed == -609
    assert var_11.duplicates_skipped == []
    assert var_11.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_11.collected_at == "condo8type"
    assert var_11.source_statuses == []
    assert var_11.collected_records == []
    var_6.__eq__(other=var_7)
    var_3.handle_data(data=var_10)


def test_52():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_1)
    var_3 = lambda *args, **kwargs: [728, -11.45]
    var_4 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_3)
    data_collection_.format_collection_report(result=var_4)
    data_collection_.extract_property_records(raw_payload=3)
    var_7 = "%Sk[i|1Md"
    assert var_7 == "%Sk[i|1Md"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=var_7,
        source_type=var_7,
        status=var_7,
        new_count=None,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_11.html_records == []
    var_12 = var_11.handle_data(data=None)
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
    assert var_14.html_records == []
    var_15 = "V)"
    assert var_15 == "V)"
    var_14.handle_endtag(tag=var_15)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_19.html_records == []
    var_19.handle_data(data=None)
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
    var_22 = "V)"
    assert var_22 == "V)"
    var_21.handle_endtag(tag=var_22)
    var_21.handle_endtag(tag=var_22)
    var_25 = lambda *args, **kwargs: [80, "4", False]
    var_26 = object
    var_27 = 2
    assert var_27 == 2
    var_28 = -307
    assert var_28 == -307
    var_29 = -2957
    assert var_29 == -2957
    var_30 = 154.1
    assert var_30 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_31 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_30
    )
    var_32 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_25,
        sources_succeeded=var_26,
        sources_failed=var_27,
        total_extracted=var_26,
        duplicates_skipped=var_27,
        new_records_collected=var_28,
        records_persisted=var_29,
        target_csv_path=var_28,
        collected_at="Source type (",
        collected_records=var_31,
    )
    assert isinstance(var_32, data_collection_.CollectionResult)
    assert var_32.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_32.sources_failed == 2
    assert var_32.duplicates_skipped == 2
    assert var_32.new_records_collected == -307
    assert var_32.records_persisted == -2957
    assert var_32.target_csv_path == -307
    assert var_32.collected_at == "Source type ("
    assert var_32.source_statuses == []
    assert var_32.collected_records == []
    var_33 = lambda *args, **kwargs: [728, -11.45]
    var_34 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_33)
    data_collection_.format_collection_report(result=var_34)
    var_36 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_36, data_collection_._PropertyHtmlParser)
    assert var_36.convert_charrefs is True
    assert var_36.scripting is False
    assert var_36.rawdata == ""
    assert var_36.lasttag == "???"
    assert var_36.interesting == re.compile("[&<]")
    assert var_36.cdata_elem is None
    assert var_36.lineno == 1
    assert var_36.offset == 0
    assert var_36.json_ld_blocks == []
    assert var_36.html_records == []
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
    assert var_37.html_records == []
    var_38 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_27,
        sources_succeeded=var_33,
        sources_failed=var_3,
        total_extracted=-3179.54,
        duplicates_skipped=var_25,
        new_records_collected=var_3,
        records_persisted=var_11,
        target_csv_path={
            "Description: ": True,
            "Partial Specs        : ": 1847.81,
            "CV": True,
        },
        collected_at=complex(-2397.7099688, 2986.5583),
        source_statuses=var_12,
        collected_records=None,
    )
    assert isinstance(var_38, data_collection_.CollectionResult)
    assert var_38.sources_processed == 2
    assert var_38.total_extracted == pytest.approx(-3179.54, abs=0.01, rel=0.01)
    assert isinstance(var_38.records_persisted, data_collection_._PropertyHtmlParser)
    assert var_38.target_csv_path == {
        "Description: ": True,
        "Partial Specs        : ": 1847.81,
        "CV": True,
    }
    assert var_38.collected_at == (-2397.7099688 + 2986.5583j)
    assert var_38.source_statuses is None
    assert var_38.collected_records is None


def test_53():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_7.handle_data(data=None)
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
    var_10 = "%Sk[i|1Md"
    assert var_10 == "%Sk[i|1Md"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_10,
        source_type=var_10,
        status=var_10,
        new_count=None,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_12 = lambda *args, **kwargs: [80, "4", False]
    var_13 = object
    var_14 = 2
    assert var_14 == 2
    var_15 = -307
    assert var_15 == -307
    var_16 = -2957
    assert var_16 == -2957
    var_17 = 154.1
    assert var_17 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_18 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_17
    )
    var_19 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_12,
        sources_succeeded=var_13,
        sources_failed=var_14,
        total_extracted=var_13,
        duplicates_skipped=var_14,
        new_records_collected=var_15,
        records_persisted=var_16,
        target_csv_path=var_15,
        collected_at="Source type (",
        collected_records=var_18,
    )
    assert isinstance(var_19, data_collection_.CollectionResult)
    assert var_19.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_19.sources_failed == 2
    assert var_19.duplicates_skipped == 2
    assert var_19.new_records_collected == -307
    assert var_19.records_persisted == -2957
    assert var_19.target_csv_path == -307
    assert var_19.collected_at == "Source type ("
    assert var_19.source_statuses == []
    assert var_19.collected_records == []
    var_11.__eq__(other="UK")


def test_54():
    var_0 = lambda *args, **kwargs: [80, "4", False]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = object
    var_2 = 2
    assert var_2 == 2
    var_3 = -307
    assert var_3 == -307
    var_4 = -2957
    assert var_4 == -2957
    var_5 = 154.1
    assert var_5 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_6 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_5
    )
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_0,
        sources_succeeded=var_1,
        sources_failed=var_2,
        total_extracted=var_1,
        duplicates_skipped=var_2,
        new_records_collected=var_3,
        records_persisted=var_4,
        target_csv_path=var_3,
        collected_at="Source type (",
        collected_records=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_7.sources_failed == 2
    assert var_7.duplicates_skipped == 2
    assert var_7.new_records_collected == -307
    assert var_7.records_persisted == -2957
    assert var_7.target_csv_path == -307
    assert var_7.collected_at == "Source type ("
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = "%Sk[i|1Md"
    assert var_8 == "%Sk[i|1Md"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=var_8,
        source_type=var_8,
        status=var_8,
        new_count=None,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_11 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_11)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_14.html_records == []
    var_15 = "V)"
    assert var_15 == "V)"
    var_14.handle_endtag(tag=var_15)
    var_17 = "%Sk[i|1Md"
    assert var_17 == "%Sk[i|1Md"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_17,
        source_type=var_17,
        status=var_17,
        new_count=None,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_19 = data_collection_.fetch_raw_collected_data(
        manager=var_17, include_registered_csv_sources=[]
    )
    var_20 = 2787
    assert var_20 == 2787
    var_21 = -1828
    assert var_21 == -1828
    var_22 = -1597
    assert var_22 == -1597
    var_23 = 1729
    assert var_23 == 1729
    var_24 = lambda *args, **kwargs: 2753
    var_25 = data_collection_.CollectionResult(
        sources_evaluated=var_20,
        sources_processed=var_21,
        sources_succeeded=var_22,
        sources_failed=var_23,
        total_extracted=var_18,
        duplicates_skipped=var_22,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_20,
        target_csv_path=var_18,
        collected_at=var_24,
        source_statuses=var_23,
        collected_records=var_19,
    )
    assert isinstance(var_25, data_collection_.CollectionResult)
    assert var_25.sources_evaluated == 2787
    assert var_25.sources_processed == -1828
    assert var_25.sources_succeeded == -1597
    assert var_25.sources_failed == 1729
    assert var_25.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_25.duplicates_skipped == -1597
    assert var_25.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_25.records_persisted == 2787
    assert var_25.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_25.source_statuses == 1729
    assert var_25.collected_records == []
    var_9.__eq__(other=b"\x8d\xd8-\xb8\x8c\\b\xfc\x99WG\xf4{")


def test_55():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_1)
    data_collection_.extract_property_records(raw_payload=3)
    var_4 = lambda *args, **kwargs: [728, -11.45]
    var_5 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_4)
    data_collection_.format_collection_report(result=var_5)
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
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11 = data_collection_.fetch_raw_collected_data(
        manager=var_9, include_registered_csv_sources=[]
    )
    var_12 = 2787
    assert var_12 == 2787
    var_13 = -1828
    assert var_13 == -1828
    var_14 = -1597
    assert var_14 == -1597
    var_15 = 1729
    assert var_15 == 1729
    var_16 = lambda *args, **kwargs: 2753
    var_17 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_13,
        sources_succeeded=var_14,
        sources_failed=var_15,
        total_extracted=var_10,
        duplicates_skipped=var_14,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_12,
        target_csv_path=var_10,
        collected_at=var_16,
        source_statuses=var_15,
        collected_records=var_11,
    )
    assert isinstance(var_17, data_collection_.CollectionResult)
    assert var_17.sources_evaluated == 2787
    assert var_17.sources_processed == -1828
    assert var_17.sources_succeeded == -1597
    assert var_17.sources_failed == 1729
    assert var_17.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_17.duplicates_skipped == -1597
    assert var_17.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_17.records_persisted == 2787
    assert var_17.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_17.source_statuses == 1729
    assert var_17.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_19 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_20 = data_collection_.run_automated_collection()
    var_21 = data_collection_.format_collection_report(result=var_20)
    var_22 = hash
    var_23 = -609
    assert var_23 == -609
    var_24 = "condo8type"
    assert var_24 == "condo8type"
    var_25 = data_collection_.CollectionResult(
        sources_evaluated=var_22,
        sources_processed=var_19,
        sources_succeeded=var_22,
        sources_failed=var_23,
        total_extracted=var_20,
        duplicates_skipped=var_19,
        new_records_collected=1095.58,
        records_persisted=var_21,
        target_csv_path=var_22,
        collected_at=var_24,
    )
    assert isinstance(var_25, data_collection_.CollectionResult)
    assert var_25.sources_processed == []
    assert var_25.sources_failed == -609
    assert var_25.duplicates_skipped == []
    assert var_25.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_25.collected_at == "condo8type"
    assert var_25.source_statuses == []
    assert var_25.collected_records == []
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
    assert var_26.html_records == []
    var_27 = "V)"
    assert var_27 == "V)"
    var_26.handle_endtag(tag=var_27)
    data_collection_.extract_property_records(raw_payload=3)
    var_30 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_31.html_records == []
    var_31.handle_data(data=None)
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
    var_34 = lambda *args, **kwargs: [728, -11.45]
    var_35 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_34)
    data_collection_.format_collection_report(result=var_35)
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
    assert var_37.html_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_40 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_40, data_collection_._PropertyHtmlParser)
    assert var_40.convert_charrefs is True
    assert var_40.scripting is False
    assert var_40.rawdata == ""
    assert var_40.lasttag == "???"
    assert var_40.interesting == re.compile("[&<]")
    assert var_40.cdata_elem is None
    assert var_40.lineno == 1
    assert var_40.offset == 0
    assert var_40.json_ld_blocks == []
    assert var_40.html_records == []
    var_40.handle_data(data=None)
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
    var_43 = "V)"
    assert var_43 == "V)"
    var_42.handle_endtag(tag=var_43)
    var_42.handle_endtag(tag=var_43)
    var_46 = "%Sk[i|1Md"
    assert var_46 == "%Sk[i|1Md"
    var_47 = data_collection_.SourceCollectionStatus(
        source_id=var_46,
        source_name=var_46,
        source_type=var_46,
        status=var_46,
        new_count=None,
    )
    assert var_47 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_46, include_registered_csv_sources=[]
    )
    var_10.__eq__(other=var_30)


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
    var_1 = "V)"
    assert var_1 == "V)"
    var_0.handle_endtag(tag=var_1)
    var_3 = lambda *args, **kwargs: [80, "4", False]
    var_4 = object
    var_5 = 2
    assert var_5 == 2
    var_6 = -307
    assert var_6 == -307
    var_7 = -2957
    assert var_7 == -2957
    var_8 = 154.1
    assert var_8 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_9 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_8
    )
    var_10 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_3,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_4,
        duplicates_skipped=var_5,
        new_records_collected=var_6,
        records_persisted=var_7,
        target_csv_path=var_6,
        collected_at="Source type (",
        collected_records=var_9,
    )
    assert isinstance(var_10, data_collection_.CollectionResult)
    assert var_10.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_10.sources_failed == 2
    assert var_10.duplicates_skipped == 2
    assert var_10.new_records_collected == -307
    assert var_10.records_persisted == -2957
    assert var_10.target_csv_path == -307
    assert var_10.collected_at == "Source type ("
    assert var_10.source_statuses == []
    assert var_10.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_13.handle_data(data=None)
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
    var_16 = "V)"
    assert var_16 == "V)"
    var_15.handle_endtag(tag=var_16)
    var_15.handle_endtag(tag=var_16)
    var_19 = lambda *args, **kwargs: [728, -11.45]
    var_20 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_19)
    data_collection_.format_collection_report(result=var_20)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_23 = -334
    assert var_23 == -334
    var_24 = -1407
    assert var_24 == -1407
    var_25 = -110
    assert var_25 == -110
    var_26 = -671
    assert var_26 == -671
    var_27 = data_collection_.CollectionResult(
        sources_evaluated=var_23,
        sources_processed=var_5,
        sources_succeeded=var_24,
        sources_failed=set(),
        total_extracted=var_25,
        duplicates_skipped=var_26,
        new_records_collected=set(),
        records_persisted=-931.85,
        target_csv_path=var_0,
        collected_at=var_4,
    )
    assert isinstance(var_27, data_collection_.CollectionResult)
    assert var_27.sources_evaluated == -334
    assert var_27.sources_processed == 2
    assert var_27.sources_succeeded == -1407
    assert var_27.sources_failed == set()
    assert var_27.total_extracted == -110
    assert var_27.duplicates_skipped == -671
    assert var_27.new_records_collected == set()
    assert var_27.records_persisted == pytest.approx(-931.85, abs=0.01, rel=0.01)
    assert isinstance(var_27.target_csv_path, data_collection_._PropertyHtmlParser)
    assert var_27.source_statuses == []
    assert var_27.collected_records == []


def test_57():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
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
    var_5 = "V)"
    assert var_5 == "V)"
    var_4.handle_endtag(tag=var_5)
    var_4.handle_endtag(tag=var_5)
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    var_11 = data_collection_.format_collection_report(result=var_10)
    var_12 = hash
    var_13 = -609
    assert var_13 == -609
    var_14 = "condo8type"
    assert var_14 == "condo8type"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_9,
        sources_succeeded=var_12,
        sources_failed=var_13,
        total_extracted=var_10,
        duplicates_skipped=var_9,
        new_records_collected=1095.58,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_processed == []
    assert var_15.sources_failed == -609
    assert var_15.duplicates_skipped == []
    assert var_15.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_15.collected_at == "condo8type"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_10.__eq__(other=var_11)
    data_collection_.extract_property_records(raw_payload=3)
    var_18 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_19 = data_collection_.run_automated_collection()
    var_20 = data_collection_.format_collection_report(result=var_19)
    var_21 = hash
    var_22 = -609
    assert var_22 == -609
    var_23 = "condo8type"
    assert var_23 == "condo8type"
    var_24 = data_collection_.CollectionResult(
        sources_evaluated=var_21,
        sources_processed=var_18,
        sources_succeeded=var_21,
        sources_failed=var_22,
        total_extracted=var_19,
        duplicates_skipped=var_18,
        new_records_collected=1095.58,
        records_persisted=var_20,
        target_csv_path=var_21,
        collected_at=var_23,
    )
    assert isinstance(var_24, data_collection_.CollectionResult)
    assert var_24.sources_processed == []
    assert var_24.sources_failed == -609
    assert var_24.duplicates_skipped == []
    assert var_24.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_24.collected_at == "condo8type"
    assert var_24.source_statuses == []
    assert var_24.collected_records == []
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
    assert var_25.html_records == []
    var_26 = "V)"
    assert var_26 == "V)"
    var_25.handle_endtag(tag=var_26)
    var_28 = "%Sk[i|1Md"
    assert var_28 == "%Sk[i|1Md"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name=var_28,
        source_type=var_28,
        status=var_28,
        new_count=None,
    )
    assert var_29 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_28, include_registered_csv_sources=[]
    )
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_32 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_32)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_36 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_36, data_collection_._PropertyHtmlParser)
    assert var_36.convert_charrefs is True
    assert var_36.scripting is False
    assert var_36.rawdata == ""
    assert var_36.lasttag == "???"
    assert var_36.interesting == re.compile("[&<]")
    assert var_36.cdata_elem is None
    assert var_36.lineno == 1
    assert var_36.offset == 0
    assert var_36.json_ld_blocks == []
    assert var_36.html_records == []
    var_36.handle_data(data=None)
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
    assert var_38.html_records == []
    var_10.__eq__(other={2974, False})


def test_58():
    var_0 = lambda *args, **kwargs: [80, "4", False]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = object
    var_2 = 2
    assert var_2 == 2
    var_3 = -307
    assert var_3 == -307
    var_4 = -2957
    assert var_4 == -2957
    var_5 = 154.1
    assert var_5 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_6 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_5
    )
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_0,
        sources_succeeded=var_1,
        sources_failed=var_2,
        total_extracted=var_1,
        duplicates_skipped=var_2,
        new_records_collected=var_3,
        records_persisted=var_4,
        target_csv_path=var_3,
        collected_at="Source type (",
        collected_records=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_7.sources_failed == 2
    assert var_7.duplicates_skipped == 2
    assert var_7.new_records_collected == -307
    assert var_7.records_persisted == -2957
    assert var_7.target_csv_path == -307
    assert var_7.collected_at == "Source type ("
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = lambda *args, **kwargs: [728, -11.45]
    var_9 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_8)
    data_collection_.format_collection_report(result=var_9)
    data_collection_.extract_property_records(raw_payload=3)
    var_12 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_13 = data_collection_.run_automated_collection()
    var_14 = data_collection_.format_collection_report(result=var_13)
    var_15 = hash
    var_16 = -609
    assert var_16 == -609
    var_17 = "condo8type"
    assert var_17 == "condo8type"
    var_18 = data_collection_.CollectionResult(
        sources_evaluated=var_15,
        sources_processed=var_12,
        sources_succeeded=var_15,
        sources_failed=var_16,
        total_extracted=var_13,
        duplicates_skipped=var_12,
        new_records_collected=1095.58,
        records_persisted=var_14,
        target_csv_path=var_15,
        collected_at=var_17,
    )
    assert isinstance(var_18, data_collection_.CollectionResult)
    assert var_18.sources_processed == []
    assert var_18.sources_failed == -609
    assert var_18.duplicates_skipped == []
    assert var_18.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_18.collected_at == "condo8type"
    assert var_18.source_statuses == []
    assert var_18.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_21.handle_data(data=None)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_25 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_25)
    var_27 = lambda *args, **kwargs: [728, -11.45]
    var_28 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_27)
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
    assert var_30.html_records == []
    var_31 = "%Sk[i|1Md"
    assert var_31 == "%Sk[i|1Md"
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_31,
        source_name=var_31,
        source_type=var_31,
        status=var_31,
        new_count=None,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_33 = data_collection_.fetch_raw_collected_data(
        manager=var_31, include_registered_csv_sources=[]
    )
    var_34 = 2787
    assert var_34 == 2787
    var_35 = -1828
    assert var_35 == -1828
    var_36 = -1597
    assert var_36 == -1597
    var_37 = 1729
    assert var_37 == 1729
    var_38 = lambda *args, **kwargs: 2753
    var_39 = data_collection_.CollectionResult(
        sources_evaluated=var_34,
        sources_processed=var_35,
        sources_succeeded=var_36,
        sources_failed=var_37,
        total_extracted=var_32,
        duplicates_skipped=var_36,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_34,
        target_csv_path=var_32,
        collected_at=var_38,
        source_statuses=var_37,
        collected_records=var_33,
    )
    assert isinstance(var_39, data_collection_.CollectionResult)
    assert var_39.sources_evaluated == 2787
    assert var_39.sources_processed == -1828
    assert var_39.sources_succeeded == -1597
    assert var_39.sources_failed == 1729
    assert var_39.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_39.duplicates_skipped == -1597
    assert var_39.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_39.records_persisted == 2787
    assert var_39.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_39.source_statuses == 1729
    assert var_39.collected_records == []
    var_40 = "%Sk[i|1Md"
    assert var_40 == "%Sk[i|1Md"
    var_41 = data_collection_.SourceCollectionStatus(
        source_id=var_40,
        source_name=var_40,
        source_type=var_40,
        status=var_40,
        new_count=None,
    )
    assert var_41 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_9.__eq__(other=var_0)


def test_59():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    data_collection_.extract_property_records(raw_payload=var_0)


def test_60():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    data_collection_.extract_property_records(raw_payload=var_0)
    var_4 = lambda *args, **kwargs: [728, -11.45]
    var_5 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_4)
    data_collection_.format_collection_report(result=var_5)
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
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_9, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.extract_property_records(raw_payload=3)
    var_14 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_15 = data_collection_.run_automated_collection()
    var_16 = data_collection_.format_collection_report(result=var_15)
    var_17 = hash
    var_18 = -609
    assert var_18 == -609
    var_19 = "condo8type"
    assert var_19 == "condo8type"
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=var_17,
        sources_processed=var_14,
        sources_succeeded=var_17,
        sources_failed=var_18,
        total_extracted=var_15,
        duplicates_skipped=var_14,
        new_records_collected=1095.58,
        records_persisted=var_16,
        target_csv_path=var_17,
        collected_at=var_19,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_processed == []
    assert var_20.sources_failed == -609
    assert var_20.duplicates_skipped == []
    assert var_20.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_20.collected_at == "condo8type"
    assert var_20.source_statuses == []
    assert var_20.collected_records == []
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
    var_22 = "V)"
    assert var_22 == "V)"
    var_21.handle_endtag(tag=var_22)
    var_24 = -993
    assert var_24 == -993
    var_25 = 3
    assert var_25 == 3
    var_26 = "h`My\x0cBr3[MJh)Tn"
    assert var_26 == "h`My\x0cBr3[MJh)Tn"
    var_27 = data_collection_.CollectionResult(
        sources_evaluated=set(),
        sources_processed=var_24,
        sources_succeeded={0},
        sources_failed=var_14,
        total_extracted=var_17,
        duplicates_skipped=var_0,
        new_records_collected=var_25,
        records_persisted=var_14,
        target_csv_path=var_26,
        collected_at=var_9,
    )
    assert isinstance(var_27, data_collection_.CollectionResult)
    assert var_27.sources_evaluated == set()
    assert var_27.sources_processed == -993
    assert var_27.sources_succeeded == {0}
    assert var_27.sources_failed == []
    assert var_27.new_records_collected == 3
    assert var_27.records_persisted == []
    assert var_27.target_csv_path == "h`My\x0cBr3[MJh)Tn"
    assert var_27.collected_at == "%Sk[i|1Md"
    assert var_27.source_statuses == []
    assert var_27.collected_records == []


def test_61():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    data_collection_.extract_property_records(raw_payload=var_0)
    var_4 = lambda *args, **kwargs: [728, -11.45]
    var_5 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_4)
    data_collection_.format_collection_report(result=var_5)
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
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_11.html_records == []
    var_11.handle_data(data=None)
    var_13 = "%Sk[i|1Md"
    assert var_13 == "%Sk[i|1Md"
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name=var_13,
        source_type=var_13,
        status=var_13,
        new_count=None,
    )
    assert var_14 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_15 = data_collection_.fetch_raw_collected_data(
        manager=var_13, include_registered_csv_sources=[]
    )
    var_16 = 2787
    assert var_16 == 2787
    var_17 = -1828
    assert var_17 == -1828
    var_18 = -1597
    assert var_18 == -1597
    var_19 = 1729
    assert var_19 == 1729
    var_20 = lambda *args, **kwargs: 2753
    var_21 = data_collection_.CollectionResult(
        sources_evaluated=var_16,
        sources_processed=var_17,
        sources_succeeded=var_18,
        sources_failed=var_19,
        total_extracted=var_14,
        duplicates_skipped=var_18,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_16,
        target_csv_path=var_14,
        collected_at=var_20,
        source_statuses=var_19,
        collected_records=var_15,
    )
    assert isinstance(var_21, data_collection_.CollectionResult)
    assert var_21.sources_evaluated == 2787
    assert var_21.sources_processed == -1828
    assert var_21.sources_succeeded == -1597
    assert var_21.sources_failed == 1729
    assert var_21.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_21.duplicates_skipped == -1597
    assert var_21.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_21.records_persisted == 2787
    assert var_21.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_21.source_statuses == 1729
    assert var_21.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_23 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_24 = data_collection_.run_automated_collection()
    var_25 = data_collection_.format_collection_report(result=var_24)
    var_26 = hash
    var_27 = -609
    assert var_27 == -609
    var_28 = "condo8type"
    assert var_28 == "condo8type"
    var_29 = data_collection_.CollectionResult(
        sources_evaluated=var_26,
        sources_processed=var_23,
        sources_succeeded=var_26,
        sources_failed=var_27,
        total_extracted=var_24,
        duplicates_skipped=var_23,
        new_records_collected=1095.58,
        records_persisted=var_25,
        target_csv_path=var_26,
        collected_at=var_28,
    )
    assert isinstance(var_29, data_collection_.CollectionResult)
    assert var_29.sources_processed == []
    assert var_29.sources_failed == -609
    assert var_29.duplicates_skipped == []
    assert var_29.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_29.collected_at == "condo8type"
    assert var_29.source_statuses == []
    assert var_29.collected_records == []
    var_24.__eq__(other=var_25)
    data_collection_.extract_property_records(raw_payload=3)
    var_32 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_33 = data_collection_.run_automated_collection()
    var_34 = data_collection_.format_collection_report(result=var_33)
    var_35 = hash
    var_36 = -609
    assert var_36 == -609
    var_37 = "condo8type"
    assert var_37 == "condo8type"
    var_38 = data_collection_.CollectionResult(
        sources_evaluated=var_35,
        sources_processed=var_32,
        sources_succeeded=var_35,
        sources_failed=var_36,
        total_extracted=var_33,
        duplicates_skipped=var_32,
        new_records_collected=1095.58,
        records_persisted=var_34,
        target_csv_path=var_35,
        collected_at=var_37,
    )
    assert isinstance(var_38, data_collection_.CollectionResult)
    assert var_38.sources_processed == []
    assert var_38.sources_failed == -609
    assert var_38.duplicates_skipped == []
    assert var_38.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_38.collected_at == "condo8type"
    assert var_38.source_statuses == []
    assert var_38.collected_records == []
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
    assert var_39.html_records == []
    var_40 = "V)"
    assert var_40 == "V)"
    var_39.handle_endtag(tag=var_40)
    var_5.__eq__(
        other={"Source identifier must be a non-empty string.": "mh8KM8w|BwJo*-"}
    )


@pytest.mark.xfail(strict=True)
def test_62():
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
    data_collection_.extract_collected_property_specifications(
        records=set(), persist=var_0
    )


@pytest.mark.xfail(strict=True)
def test_63():
    data_collection_.import_csv_properties(file_path=-1578)


@pytest.mark.xfail(strict=True)
def test_64():
    var_0 = "4,"
    assert var_0 == "4,"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 1229.4
    assert var_1 == pytest.approx(1229.4, abs=0.01, rel=0.01)
    data_collection_.DataSource(
        name=var_0,
        source_type=(" )Vhaj", True),
        location=var_0,
        reliability_score=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_65():
    data_collection_.get_reliable_sources(min_reliability=-4795.41)


@pytest.mark.xfail(strict=True)
def test_66():
    data_collection_.import_csv_properties(file_path=True, target_csv_path=None)


@pytest.mark.xfail(strict=True)
def test_67():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = data_collection_.run_automated_collection()
    var_2 = data_collection_.format_collection_report(result=var_1)
    data_collection_.extract_property_records(raw_payload=3)
    var_4 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_5 = data_collection_.run_automated_collection()
    var_6 = data_collection_.format_collection_report(result=var_5)
    var_7 = hash
    var_8 = -609
    assert var_8 == -609
    var_9 = "condo8type"
    assert var_9 == "condo8type"
    var_10 = data_collection_.CollectionResult(
        sources_evaluated=var_7,
        sources_processed=var_4,
        sources_succeeded=var_7,
        sources_failed=var_8,
        total_extracted=var_5,
        duplicates_skipped=var_4,
        new_records_collected=1095.58,
        records_persisted=var_6,
        target_csv_path=var_7,
        collected_at=var_9,
    )
    assert isinstance(var_10, data_collection_.CollectionResult)
    assert var_10.sources_processed == []
    assert var_10.sources_failed == -609
    assert var_10.duplicates_skipped == []
    assert var_10.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_10.collected_at == "condo8type"
    assert var_10.source_statuses == []
    assert var_10.collected_records == []
    var_11 = False
    assert var_11 is False
    data_collection_.extract_collected_property_prices(records=var_2, persist=var_11)


def test_68():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    data_collection_.SourceCollectionStatus(
        source_id=[],
        source_name=(10000, "Reliability [.studio.ensuite.house", "`K\x0b"),
        source_type=var_3,
        status=var_3,
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = lambda *args, **kwargs: [80, "4", False]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = object
    var_2 = 2
    assert var_2 == 2
    var_3 = -307
    assert var_3 == -307
    var_4 = -2957
    assert var_4 == -2957
    var_5 = 154.1
    assert var_5 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_6 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_5
    )
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_0,
        sources_succeeded=var_1,
        sources_failed=var_2,
        total_extracted=var_1,
        duplicates_skipped=var_2,
        new_records_collected=var_3,
        records_persisted=var_4,
        target_csv_path=var_3,
        collected_at="Source type (",
        collected_records=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_7.sources_failed == 2
    assert var_7.duplicates_skipped == 2
    assert var_7.new_records_collected == -307
    assert var_7.records_persisted == -2957
    assert var_7.target_csv_path == -307
    assert var_7.collected_at == "Source type ("
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    var_11 = data_collection_.format_collection_report(result=var_10)
    var_12 = hash
    var_13 = -609
    assert var_13 == -609
    var_14 = "condo8type"
    assert var_14 == "condo8type"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_9,
        sources_succeeded=var_12,
        sources_failed=var_13,
        total_extracted=var_10,
        duplicates_skipped=var_9,
        new_records_collected=1095.58,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_processed == []
    assert var_15.sources_failed == -609
    assert var_15.duplicates_skipped == []
    assert var_15.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_15.collected_at == "condo8type"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_16 = lambda *args, **kwargs: [728, -11.45]
    var_17 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_16)
    data_collection_.format_collection_report(result=var_17)
    data_collection_.extract_property_records(raw_payload=3)
    var_20 = data_collection_.DataSourceManager()
    assert (
        f"{type(var_20).__module__}.{type(var_20).__qualname__}"
        == "src.data_sources.DataSourceManager"
    )
    assert (
        f"{type(var_20.repository).__module__}.{type(var_20.repository).__qualname__}"
        == "src.file_storage.JsonSourceRepository"
    )
    var_20.remove_source(identifier={})


@pytest.mark.xfail(strict=True)
def test_70():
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
    var_1 = "jpz(-Q>*>`<>H"
    assert var_1 == "jpz(-Q>*>`<>H"
    var_2 = lambda *args, **kwargs: True
    data_collection_.StreamRecoder(
        stream=complex(-1676.9294, -3047.01),
        encode=-1020.15,
        decode=var_2,
        Reader=-125.17,
        Writer=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_71():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11 = lambda *args, **kwargs: [728, -11.45]
    var_12 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_11)
    data_collection_.format_collection_report(result=var_12)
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
    assert var_14.html_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_16 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_16)
    var_18 = lambda *args, **kwargs: [728, -11.45]
    var_19 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_18)
    data_collection_.format_collection_report(result=var_19)
    data_collection_.extract_property_records(raw_payload=3)
    var_22 = lambda *args, **kwargs: False
    data_collection_.deduplicate_property_records(
        new_records=var_22, ignored_urls=var_1
    )


@pytest.mark.xfail(strict=True)
def test_72():
    var_0 = False
    assert var_0 is False
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_collected_property_locations(
        persist=var_0, include_component_columns=var_0
    )


@pytest.mark.xfail(strict=True)
def test_73():
    var_0 = lambda *args, **kwargs: [80, "4", False]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = object
    var_2 = 2
    assert var_2 == 2
    var_3 = -307
    assert var_3 == -307
    var_4 = -2957
    assert var_4 == -2957
    var_5 = 154.1
    assert var_5 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_6 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_5
    )
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_0,
        sources_succeeded=var_1,
        sources_failed=var_2,
        total_extracted=var_1,
        duplicates_skipped=var_2,
        new_records_collected=var_3,
        records_persisted=var_4,
        target_csv_path=var_3,
        collected_at="Source type (",
        collected_records=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_7.sources_failed == 2
    assert var_7.duplicates_skipped == 2
    assert var_7.new_records_collected == -307
    assert var_7.records_persisted == -2957
    assert var_7.target_csv_path == -307
    assert var_7.collected_at == "Source type ("
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = lambda *args, **kwargs: [728, -11.45]
    var_9 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_8)
    data_collection_.format_collection_report(result=var_9)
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
    var_11.handle_starttag(tag=2124.89, attrs=var_8)


@pytest.mark.xfail(strict=True)
def test_74():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    var_3 = lambda *args, **kwargs: [728, -11.45]
    var_4 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_3)
    data_collection_.format_collection_report(result=var_4)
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
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    var_11 = data_collection_.format_collection_report(result=var_10)
    var_12 = hash
    var_13 = -609
    assert var_13 == -609
    var_14 = "condo8type"
    assert var_14 == "condo8type"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_9,
        sources_succeeded=var_12,
        sources_failed=var_13,
        total_extracted=var_10,
        duplicates_skipped=var_9,
        new_records_collected=1095.58,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_processed == []
    assert var_15.sources_failed == -609
    assert var_15.duplicates_skipped == []
    assert var_15.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_15.collected_at == "condo8type"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_16 = "%Sk[i|1Md"
    assert var_16 == "%Sk[i|1Md"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_16,
        source_type=var_16,
        status=var_16,
        new_count=None,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_18 = lambda *args, **kwargs: [80, "4", False]
    var_19 = object
    var_20 = 2
    assert var_20 == 2
    var_21 = -307
    assert var_21 == -307
    var_22 = -2957
    assert var_22 == -2957
    var_23 = 154.1
    assert var_23 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_24 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_23
    )
    var_25 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_18,
        sources_succeeded=var_19,
        sources_failed=var_20,
        total_extracted=var_19,
        duplicates_skipped=var_20,
        new_records_collected=var_21,
        records_persisted=var_22,
        target_csv_path=var_21,
        collected_at="Source type (",
        collected_records=var_24,
    )
    assert isinstance(var_25, data_collection_.CollectionResult)
    assert var_25.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_25.sources_failed == 2
    assert var_25.duplicates_skipped == 2
    assert var_25.new_records_collected == -307
    assert var_25.records_persisted == -2957
    assert var_25.target_csv_path == -307
    assert var_25.collected_at == "Source type ("
    assert var_25.source_statuses == []
    assert var_25.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_27 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_27)
    var_29 = False
    assert var_29 is False
    data_collection_.extract_collected_property_locations(
        target_csv_path={"Birmingham": True}, persist=var_29
    )


@pytest.mark.xfail(strict=True)
def test_75():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    var_3 = data_collection_.extract_property_records(raw_payload=3)
    data_collection_.extract_collected_property_specifications(
        target_csv_path=var_3, persist=None
    )


@pytest.mark.xfail(strict=True)
def test_76():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    var_4 = "%Sk[i|1Md"
    assert var_4 == "%Sk[i|1Md"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_4,
        source_type=var_4,
        status=var_4,
        new_count=None,
    )
    assert var_5 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6 = False
    assert var_6 is False
    data_collection_.extract_collected_property_specifications(
        target_csv_path=var_0, persist=var_6
    )


@pytest.mark.xfail(strict=True)
def test_77():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_1)
    data_collection_.extract_property_records(raw_payload=3)
    var_4 = lambda *args, **kwargs: [728, -11.45]
    var_5 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_4)
    data_collection_.format_collection_report(result=var_5)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    var_11 = data_collection_.format_collection_report(result=var_10)
    var_12 = hash
    var_13 = -609
    assert var_13 == -609
    var_14 = "condo8type"
    assert var_14 == "condo8type"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_9,
        sources_succeeded=var_12,
        sources_failed=var_13,
        total_extracted=var_10,
        duplicates_skipped=var_9,
        new_records_collected=1095.58,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_processed == []
    assert var_15.sources_failed == -609
    assert var_15.duplicates_skipped == []
    assert var_15.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_15.collected_at == "condo8type"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_16 = "%Sk[i|1Md"
    assert var_16 == "%Sk[i|1Md"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_16,
        source_type=var_16,
        status=var_16,
        new_count=None,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_20.handle_data(data=None)
    var_22 = lambda *args, **kwargs: [728, -11.45]
    var_23 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_22)
    data_collection_.format_collection_report(result=var_23)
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
    assert var_25.html_records == []
    var_26 = lambda *args, **kwargs: [80, "4", False]
    var_27 = object
    var_28 = 2
    assert var_28 == 2
    var_29 = -307
    assert var_29 == -307
    var_30 = -2957
    assert var_30 == -2957
    var_31 = 154.1
    assert var_31 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_32 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_31
    )
    var_33 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_26,
        sources_succeeded=var_27,
        sources_failed=var_28,
        total_extracted=var_27,
        duplicates_skipped=var_28,
        new_records_collected=var_29,
        records_persisted=var_30,
        target_csv_path=var_29,
        collected_at="Source type (",
        collected_records=var_32,
    )
    assert isinstance(var_33, data_collection_.CollectionResult)
    assert var_33.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_33.sources_failed == 2
    assert var_33.duplicates_skipped == 2
    assert var_33.new_records_collected == -307
    assert var_33.records_persisted == -2957
    assert var_33.target_csv_path == -307
    assert var_33.collected_at == "Source type ("
    assert var_33.source_statuses == []
    assert var_33.collected_records == []
    data_collection_.extract_collected_property_locations()


def test_78():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
    var_4 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_5 = data_collection_.run_automated_collection()
    var_6 = data_collection_.format_collection_report(result=var_5)
    var_7 = lambda *args, **kwargs: [728, -11.45]
    var_8 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_7)
    data_collection_.format_collection_report(result=var_8)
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
    var_10.handle_starttag(tag=var_6, attrs=var_4)


@pytest.mark.xfail(strict=True)
def test_79():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_5 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_5)
    var_7 = lambda *args, **kwargs: [728, -11.45]
    var_8 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_7)
    data_collection_.format_collection_report(result=var_8)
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
    data_collection_.extract_property_records(raw_payload=3)
    var_12 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_13 = data_collection_.run_automated_collection()
    var_14 = data_collection_.format_collection_report(result=var_13)
    var_15 = hash
    var_16 = -609
    assert var_16 == -609
    var_17 = "condo8type"
    assert var_17 == "condo8type"
    var_18 = data_collection_.CollectionResult(
        sources_evaluated=var_15,
        sources_processed=var_12,
        sources_succeeded=var_15,
        sources_failed=var_16,
        total_extracted=var_13,
        duplicates_skipped=var_12,
        new_records_collected=1095.58,
        records_persisted=var_14,
        target_csv_path=var_15,
        collected_at=var_17,
    )
    assert isinstance(var_18, data_collection_.CollectionResult)
    assert var_18.sources_processed == []
    assert var_18.sources_failed == -609
    assert var_18.duplicates_skipped == []
    assert var_18.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_18.collected_at == "condo8type"
    assert var_18.source_statuses == []
    assert var_18.collected_records == []
    var_19 = lambda *args, **kwargs: [728, -11.45]
    var_20 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_19)
    data_collection_.format_collection_report(result=var_20)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_24 = lambda *args, **kwargs: [80, "4", False]
    var_25 = object
    var_26 = 2
    assert var_26 == 2
    var_27 = -307
    assert var_27 == -307
    var_28 = -2957
    assert var_28 == -2957
    var_29 = 154.1
    assert var_29 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_30 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_29
    )
    var_31 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_24,
        sources_succeeded=var_25,
        sources_failed=var_26,
        total_extracted=var_25,
        duplicates_skipped=var_26,
        new_records_collected=var_27,
        records_persisted=var_28,
        target_csv_path=var_27,
        collected_at="Source type (",
        collected_records=var_30,
    )
    assert isinstance(var_31, data_collection_.CollectionResult)
    assert var_31.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_31.sources_failed == 2
    assert var_31.duplicates_skipped == 2
    assert var_31.new_records_collected == -307
    assert var_31.records_persisted == -2957
    assert var_31.target_csv_path == -307
    assert var_31.collected_at == "Source type ("
    assert var_31.source_statuses == []
    assert var_31.collected_records == []
    data_collection_.generate_mock_collected_properties(count=2092, manager=[])


@pytest.mark.xfail(strict=True)
def test_80():
    data_collection_.extract_property_records(raw_payload=3)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "%Sk[i|1Md"
    assert var_1 == "%Sk[i|1Md"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_1,
        source_type=var_1,
        status=var_1,
        new_count=None,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_4 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_4)
    data_collection_.import_csv_properties(file_path=[True])


@pytest.mark.xfail(strict=True)
def test_81():
    data_collection_.extract_property_records(raw_payload=3)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: [80, "4", False]
    var_2 = object
    var_3 = 2
    assert var_3 == 2
    var_4 = -307
    assert var_4 == -307
    var_5 = -2957
    assert var_5 == -2957
    var_6 = 154.1
    assert var_6 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_7 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_6
    )
    var_8 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_3,
        total_extracted=var_2,
        duplicates_skipped=var_3,
        new_records_collected=var_4,
        records_persisted=var_5,
        target_csv_path=var_4,
        collected_at="Source type (",
        collected_records=var_7,
    )
    assert isinstance(var_8, data_collection_.CollectionResult)
    assert var_8.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_8.sources_failed == 2
    assert var_8.duplicates_skipped == 2
    assert var_8.new_records_collected == -307
    assert var_8.records_persisted == -2957
    assert var_8.target_csv_path == -307
    assert var_8.collected_at == "Source type ("
    assert var_8.source_statuses == []
    assert var_8.collected_records == []
    data_collection_.run_automated_collection(manager=var_1, fetch_fn={1, -3240, True})


@pytest.mark.xfail(strict=True)
def test_82():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_4 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_4)
    var_6 = False
    assert var_6 is False
    data_collection_.import_csv_properties(
        file_path=None, target_csv_path=0.5, persist=var_6
    )


@pytest.mark.xfail(strict=True)
def test_83():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
    var_4 = "%Sk[i|1Md"
    assert var_4 == "%Sk[i|1Md"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_4,
        source_type=var_4,
        status=var_4,
        new_count=None,
    )
    assert var_5 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6 = lambda *args, **kwargs: [80, "4", False]
    var_7 = object
    var_8 = 2
    assert var_8 == 2
    var_9 = -307
    assert var_9 == -307
    var_10 = -2957
    assert var_10 == -2957
    var_11 = 154.1
    assert var_11 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_12 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_11
    )
    var_13 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_6,
        sources_succeeded=var_7,
        sources_failed=var_8,
        total_extracted=var_7,
        duplicates_skipped=var_8,
        new_records_collected=var_9,
        records_persisted=var_10,
        target_csv_path=var_9,
        collected_at="Source type (",
        collected_records=var_12,
    )
    assert isinstance(var_13, data_collection_.CollectionResult)
    assert var_13.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_13.sources_failed == 2
    assert var_13.duplicates_skipped == 2
    assert var_13.new_records_collected == -307
    assert var_13.records_persisted == -2957
    assert var_13.target_csv_path == -307
    assert var_13.collected_at == "Source type ("
    assert var_13.source_statuses == []
    assert var_13.collected_records == []
    data_collection_.extract_property_records(
        raw_payload=var_9,
        source={
            "Minimum reliability score between 0.0 and 1.0 (default: 0.0).": -1581.5
        },
    )


@pytest.mark.xfail(strict=True)
def test_84():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
    data_collection_.run_automated_collection(
        manager=b"f|\xe0%\x90\x9d",
        source_type=("{.--persist.house.house", -659.32),
        target_csv_path=set(),
        timeout=(),
    )


@pytest.mark.xfail(strict=True)
def test_85():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11 = data_collection_.fetch_raw_collected_data(
        manager=var_9, include_registered_csv_sources=[]
    )
    var_12 = 2787
    assert var_12 == 2787
    var_13 = -1828
    assert var_13 == -1828
    var_14 = -1597
    assert var_14 == -1597
    var_15 = 1729
    assert var_15 == 1729
    var_16 = lambda *args, **kwargs: 2753
    var_17 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_13,
        sources_succeeded=var_14,
        sources_failed=var_15,
        total_extracted=var_10,
        duplicates_skipped=var_14,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_12,
        target_csv_path=var_10,
        collected_at=var_16,
        source_statuses=var_15,
        collected_records=var_11,
    )
    assert isinstance(var_17, data_collection_.CollectionResult)
    assert var_17.sources_evaluated == 2787
    assert var_17.sources_processed == -1828
    assert var_17.sources_succeeded == -1597
    assert var_17.sources_failed == 1729
    assert var_17.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_17.duplicates_skipped == -1597
    assert var_17.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_17.records_persisted == 2787
    assert var_17.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_17.source_statuses == 1729
    assert var_17.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_20.handle_data(data=None)
    data_collection_.import_csv_properties(
        file_path=complex(-904.194, 221.9475285),
        target_csv_path="  - With Postcode  : 8studio8Extract and report locations without writing changes to CSV.8house",
    )


@pytest.mark.xfail(strict=True)
def test_86():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_2 = "%Sk[i|1Md"
    assert var_2 == "%Sk[i|1Md"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=var_2,
        source_type=var_2,
        status=var_2,
        new_count=None,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_2, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_6 = lambda *args, **kwargs: [80, "4", False]
    var_7 = object
    var_8 = 2
    assert var_8 == 2
    var_9 = -307
    assert var_9 == -307
    var_10 = -2957
    assert var_10 == -2957
    var_11 = 154.1
    assert var_11 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_12 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_11
    )
    var_13 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_6,
        sources_succeeded=var_7,
        sources_failed=var_8,
        total_extracted=var_7,
        duplicates_skipped=var_8,
        new_records_collected=var_9,
        records_persisted=var_10,
        target_csv_path=var_9,
        collected_at="Source type (",
        collected_records=var_12,
    )
    assert isinstance(var_13, data_collection_.CollectionResult)
    assert var_13.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_13.sources_failed == 2
    assert var_13.duplicates_skipped == 2
    assert var_13.new_records_collected == -307
    assert var_13.records_persisted == -2957
    assert var_13.target_csv_path == -307
    assert var_13.collected_at == "Source type ("
    assert var_13.source_statuses == []
    assert var_13.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_15 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_16 = data_collection_.run_automated_collection()
    var_17 = data_collection_.format_collection_report(result=var_16)
    var_18 = hash
    var_19 = -609
    assert var_19 == -609
    var_20 = "condo8type"
    assert var_20 == "condo8type"
    var_21 = data_collection_.CollectionResult(
        sources_evaluated=var_18,
        sources_processed=var_15,
        sources_succeeded=var_18,
        sources_failed=var_19,
        total_extracted=var_16,
        duplicates_skipped=var_15,
        new_records_collected=1095.58,
        records_persisted=var_17,
        target_csv_path=var_18,
        collected_at=var_20,
    )
    assert isinstance(var_21, data_collection_.CollectionResult)
    assert var_21.sources_processed == []
    assert var_21.sources_failed == -609
    assert var_21.duplicates_skipped == []
    assert var_21.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_21.collected_at == "condo8type"
    assert var_21.source_statuses == []
    assert var_21.collected_records == []
    var_16.__eq__(other=var_17)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_24 = lambda *args, **kwargs: [728, -11.45]
    var_25 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_24)
    data_collection_.format_collection_report(result=var_25)
    data_collection_.extract_collected_property_locations(target_csv_path=[])


@pytest.mark.xfail(strict=True)
def test_87():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_9, include_registered_csv_sources=[]
    )
    var_12 = lambda *args, **kwargs: [728, -11.45]
    var_13 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_12)
    data_collection_.format_collection_report(result=var_13)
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
    data_collection_.extract_property_records(raw_payload=3)
    var_17 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_18 = data_collection_.run_automated_collection()
    var_19 = data_collection_.format_collection_report(result=var_18)
    var_20 = hash
    var_21 = -609
    assert var_21 == -609
    var_22 = "condo8type"
    assert var_22 == "condo8type"
    var_23 = data_collection_.CollectionResult(
        sources_evaluated=var_20,
        sources_processed=var_17,
        sources_succeeded=var_20,
        sources_failed=var_21,
        total_extracted=var_18,
        duplicates_skipped=var_17,
        new_records_collected=1095.58,
        records_persisted=var_19,
        target_csv_path=var_20,
        collected_at=var_22,
    )
    assert isinstance(var_23, data_collection_.CollectionResult)
    assert var_23.sources_processed == []
    assert var_23.sources_failed == -609
    assert var_23.duplicates_skipped == []
    assert var_23.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_23.collected_at == "condo8type"
    assert var_23.source_statuses == []
    assert var_23.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_26.html_records == []
    var_26.handle_data(data=None)
    var_28 = data_collection_.DataSourceManager(repository=var_4)
    assert (
        f"{type(var_28).__module__}.{type(var_28).__qualname__}"
        == "src.data_sources.DataSourceManager"
    )
    var_29 = ""
    assert var_29 == ""
    var_28.get_source(identifier=var_29)


def test_88():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_9, include_registered_csv_sources=[]
    )
    var_12 = "%Sk[i|1Md"
    assert var_12 == "%Sk[i|1Md"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_12,
        source_type=var_12,
        status=var_12,
        new_count=None,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_14 = lambda *args, **kwargs: [80, "4", False]
    var_15 = object
    var_16 = 2
    assert var_16 == 2
    var_17 = -307
    assert var_17 == -307
    var_18 = -2957
    assert var_18 == -2957
    var_19 = 154.1
    assert var_19 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_20 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_19
    )
    var_21 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_14,
        sources_succeeded=var_15,
        sources_failed=var_16,
        total_extracted=var_15,
        duplicates_skipped=var_16,
        new_records_collected=var_17,
        records_persisted=var_18,
        target_csv_path=var_17,
        collected_at="Source type (",
        collected_records=var_20,
    )
    assert isinstance(var_21, data_collection_.CollectionResult)
    assert var_21.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_21.sources_failed == 2
    assert var_21.duplicates_skipped == 2
    assert var_21.new_records_collected == -307
    assert var_21.records_persisted == -2957
    assert var_21.target_csv_path == -307
    assert var_21.collected_at == "Source type ("
    assert var_21.source_statuses == []
    assert var_21.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_23 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_24 = data_collection_.run_automated_collection()
    var_25 = data_collection_.format_collection_report(result=var_24)
    var_26 = hash
    var_27 = -609
    assert var_27 == -609
    var_28 = "condo8type"
    assert var_28 == "condo8type"
    var_29 = data_collection_.CollectionResult(
        sources_evaluated=var_26,
        sources_processed=var_23,
        sources_succeeded=var_26,
        sources_failed=var_27,
        total_extracted=var_24,
        duplicates_skipped=var_23,
        new_records_collected=1095.58,
        records_persisted=var_25,
        target_csv_path=var_26,
        collected_at=var_28,
    )
    assert isinstance(var_29, data_collection_.CollectionResult)
    assert var_29.sources_processed == []
    assert var_29.sources_failed == -609
    assert var_29.duplicates_skipped == []
    assert var_29.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_29.collected_at == "condo8type"
    assert var_29.source_statuses == []
    assert var_29.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_31 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_31)
    var_33 = lambda *args, **kwargs: [728, -11.45]
    var_34 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_33)
    data_collection_.format_collection_report(result=var_34)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_38.html_records == []
    var_38.handle_data(data=None)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_41 = lambda *args, **kwargs: [728, -11.45]
    var_42 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_41)
    data_collection_.format_collection_report(result=var_42)
    var_44 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_44, data_collection_._PropertyHtmlParser)
    assert var_44.convert_charrefs is True
    assert var_44.scripting is False
    assert var_44.rawdata == ""
    assert var_44.lasttag == "???"
    assert var_44.interesting == re.compile("[&<]")
    assert var_44.cdata_elem is None
    assert var_44.lineno == 1
    assert var_44.offset == 0
    assert var_44.json_ld_blocks == []
    assert var_44.html_records == []
    var_2.__eq__(other=b"3:B\xd9\x98\xa7\x1a\x06\xa9\xfa\xe9?\xf6\x15>\xaa\x11\x94x")


@pytest.mark.xfail(strict=True)
def test_89():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    var_3 = lambda *args, **kwargs: [728, -11.45]
    var_4 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_3)
    data_collection_.format_collection_report(result=var_4)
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
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    var_11 = data_collection_.format_collection_report(result=var_10)
    var_12 = hash
    var_13 = -609
    assert var_13 == -609
    var_14 = "condo8type"
    assert var_14 == "condo8type"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_9,
        sources_succeeded=var_12,
        sources_failed=var_13,
        total_extracted=var_10,
        duplicates_skipped=var_9,
        new_records_collected=1095.58,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_processed == []
    assert var_15.sources_failed == -609
    assert var_15.duplicates_skipped == []
    assert var_15.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_15.collected_at == "condo8type"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_18.html_records == []
    var_18.handle_data(data=None)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_21 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_21)
    var_23 = "%Sk[i|1Md"
    assert var_23 == "%Sk[i|1Md"
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=var_23,
        source_type=var_23,
        status=var_23,
        new_count=None,
    )
    assert var_24 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_25 = lambda *args, **kwargs: [80, "4", False]
    var_26 = object
    var_27 = 2
    assert var_27 == 2
    var_28 = -307
    assert var_28 == -307
    var_29 = -2957
    assert var_29 == -2957
    var_30 = 154.1
    assert var_30 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_31 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_30
    )
    var_32 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_25,
        sources_succeeded=var_26,
        sources_failed=var_27,
        total_extracted=var_26,
        duplicates_skipped=var_27,
        new_records_collected=var_28,
        records_persisted=var_29,
        target_csv_path=var_28,
        collected_at="Source type (",
        collected_records=var_31,
    )
    assert isinstance(var_32, data_collection_.CollectionResult)
    assert var_32.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_32.sources_failed == 2
    assert var_32.duplicates_skipped == 2
    assert var_32.new_records_collected == -307
    assert var_32.records_persisted == -2957
    assert var_32.target_csv_path == -307
    assert var_32.collected_at == "Source type ("
    assert var_32.source_statuses == []
    assert var_32.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_34 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_35 = data_collection_.run_automated_collection()
    var_36 = data_collection_.format_collection_report(result=var_35)
    var_37 = hash
    var_38 = -609
    assert var_38 == -609
    var_39 = "condo8type"
    assert var_39 == "condo8type"
    var_40 = data_collection_.CollectionResult(
        sources_evaluated=var_37,
        sources_processed=var_34,
        sources_succeeded=var_37,
        sources_failed=var_38,
        total_extracted=var_35,
        duplicates_skipped=var_34,
        new_records_collected=1095.58,
        records_persisted=var_36,
        target_csv_path=var_37,
        collected_at=var_39,
    )
    assert isinstance(var_40, data_collection_.CollectionResult)
    assert var_40.sources_processed == []
    assert var_40.sources_failed == -609
    assert var_40.duplicates_skipped == []
    assert var_40.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_40.collected_at == "condo8type"
    assert var_40.source_statuses == []
    assert var_40.collected_records == []
    var_35.__eq__(other=var_36)
    var_42 = "%Sk[i|1Md"
    assert var_42 == "%Sk[i|1Md"
    var_43 = data_collection_.SourceCollectionStatus(
        source_id=var_42,
        source_name=var_42,
        source_type=var_42,
        status=var_42,
        new_count=None,
    )
    assert var_43 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_42, include_registered_csv_sources=[]
    )
    data_collection_.extract_collected_property_specifications(persist=var_25)


def test_90():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    with pytest.raises(InvalidSourceDataError):
        data_collection_.DataSource.from_dict(data=None)


@pytest.mark.xfail(strict=True)
def test_91():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = "%Sk[i|1Md"
    assert var_1 == "%Sk[i|1Md"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_1,
        source_type=var_1,
        status=var_1,
        new_count=None,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.fetch_raw_collected_data(
        manager=var_1, include_registered_csv_sources=[]
    )
    var_4 = 2787
    assert var_4 == 2787
    var_5 = -1828
    assert var_5 == -1828
    var_6 = -1597
    assert var_6 == -1597
    var_7 = 1729
    assert var_7 == 1729
    var_8 = lambda *args, **kwargs: 2753
    var_9 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_5,
        sources_succeeded=var_6,
        sources_failed=var_7,
        total_extracted=var_2,
        duplicates_skipped=var_6,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_4,
        target_csv_path=var_2,
        collected_at=var_8,
        source_statuses=var_7,
        collected_records=var_3,
    )
    assert isinstance(var_9, data_collection_.CollectionResult)
    assert var_9.sources_evaluated == 2787
    assert var_9.sources_processed == -1828
    assert var_9.sources_succeeded == -1597
    assert var_9.sources_failed == 1729
    assert var_9.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_9.duplicates_skipped == -1597
    assert var_9.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_9.records_persisted == 2787
    assert var_9.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_9.source_statuses == 1729
    assert var_9.collected_records == []
    var_10 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_11 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_11)
    data_collection_.extract_property_records(raw_payload=3)
    var_14 = lambda *args, **kwargs: [728, -11.45]
    var_15 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_14)
    data_collection_.format_collection_report(result=var_15)
    data_collection_.deduplicate_property_records(
        new_records={
            "Invalid source_type ": True,
            "Endpoint URL (http/https) or feed path (for csv_feed).": "specifications",
        },
        existing_records=var_10,
    )


@pytest.mark.xfail(strict=True)
def test_92():
    data_collection_.extract_collected_property_locations(
        source_csv_path=False, target_csv_path=complex(-754.7070619, 4820.8372)
    )


@pytest.mark.xfail(strict=True)
def test_93():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_1)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_5.handle_data(data=None)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_8 = lambda *args, **kwargs: [728, -11.45]
    var_9 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_8)
    data_collection_.format_collection_report(result=var_9)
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
    data_collection_.extract_property_records(raw_payload=3)
    var_13 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_14 = data_collection_.run_automated_collection()
    var_15 = data_collection_.format_collection_report(result=var_14)
    var_16 = hash
    var_17 = -609
    assert var_17 == -609
    var_18 = "condo8type"
    assert var_18 == "condo8type"
    var_19 = data_collection_.CollectionResult(
        sources_evaluated=var_16,
        sources_processed=var_13,
        sources_succeeded=var_16,
        sources_failed=var_17,
        total_extracted=var_14,
        duplicates_skipped=var_13,
        new_records_collected=1095.58,
        records_persisted=var_15,
        target_csv_path=var_16,
        collected_at=var_18,
    )
    assert isinstance(var_19, data_collection_.CollectionResult)
    assert var_19.sources_processed == []
    assert var_19.sources_failed == -609
    assert var_19.duplicates_skipped == []
    assert var_19.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_19.collected_at == "condo8type"
    assert var_19.source_statuses == []
    assert var_19.collected_records == []
    var_14.__eq__(other=var_15)
    data_collection_.extract_property_records(raw_payload=3)
    var_22 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_23 = data_collection_.run_automated_collection()
    var_24 = data_collection_.format_collection_report(result=var_23)
    var_25 = hash
    var_26 = -609
    assert var_26 == -609
    var_27 = "condo8type"
    assert var_27 == "condo8type"
    var_28 = data_collection_.CollectionResult(
        sources_evaluated=var_25,
        sources_processed=var_22,
        sources_succeeded=var_25,
        sources_failed=var_26,
        total_extracted=var_23,
        duplicates_skipped=var_22,
        new_records_collected=1095.58,
        records_persisted=var_24,
        target_csv_path=var_25,
        collected_at=var_27,
    )
    assert isinstance(var_28, data_collection_.CollectionResult)
    assert var_28.sources_processed == []
    assert var_28.sources_failed == -609
    assert var_28.duplicates_skipped == []
    assert var_28.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_28.collected_at == "condo8type"
    assert var_28.source_statuses == []
    assert var_28.collected_records == []
    var_29 = "%Sk[i|1Md"
    assert var_29 == "%Sk[i|1Md"
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=var_29,
        source_type=var_29,
        status=var_29,
        new_count=None,
    )
    assert var_30 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_31 = data_collection_.fetch_raw_collected_data(
        manager=var_29, include_registered_csv_sources=[]
    )
    var_32 = 2787
    assert var_32 == 2787
    var_33 = -1828
    assert var_33 == -1828
    var_34 = -1597
    assert var_34 == -1597
    var_35 = 1729
    assert var_35 == 1729
    var_36 = lambda *args, **kwargs: 2753
    var_37 = data_collection_.CollectionResult(
        sources_evaluated=var_32,
        sources_processed=var_33,
        sources_succeeded=var_34,
        sources_failed=var_35,
        total_extracted=var_30,
        duplicates_skipped=var_34,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_32,
        target_csv_path=var_30,
        collected_at=var_36,
        source_statuses=var_35,
        collected_records=var_31,
    )
    assert isinstance(var_37, data_collection_.CollectionResult)
    assert var_37.sources_evaluated == 2787
    assert var_37.sources_processed == -1828
    assert var_37.sources_succeeded == -1597
    assert var_37.sources_failed == 1729
    assert var_37.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_37.duplicates_skipped == -1597
    assert var_37.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_37.records_persisted == 2787
    assert var_37.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_37.source_statuses == 1729
    assert var_37.collected_records == []
    data_collection_.import_csv_properties(file_path=var_16, persist=var_16)


@pytest.mark.xfail(strict=True)
def test_94():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = "%Sk[i|1Md"
    assert var_1 == "%Sk[i|1Md"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=var_1,
        source_type=var_1,
        status=var_1,
        new_count=None,
    )
    assert var_2 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_1, include_registered_csv_sources=[]
    )
    var_4 = lambda *args, **kwargs: [728, -11.45]
    var_5 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_4)
    data_collection_.format_collection_report(result=var_5)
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
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_9 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_9)
    var_11 = "%Sk[i|1Md"
    assert var_11 == "%Sk[i|1Md"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=var_11,
        source_type=var_11,
        status=var_11,
        new_count=None,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_13 = data_collection_.fetch_raw_collected_data(
        manager=var_11, include_registered_csv_sources=[]
    )
    var_14 = 2787
    assert var_14 == 2787
    var_15 = -1828
    assert var_15 == -1828
    var_16 = -1597
    assert var_16 == -1597
    var_17 = 1729
    assert var_17 == 1729
    var_18 = lambda *args, **kwargs: 2753
    var_19 = data_collection_.CollectionResult(
        sources_evaluated=var_14,
        sources_processed=var_15,
        sources_succeeded=var_16,
        sources_failed=var_17,
        total_extracted=var_12,
        duplicates_skipped=var_16,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_14,
        target_csv_path=var_12,
        collected_at=var_18,
        source_statuses=var_17,
        collected_records=var_13,
    )
    assert isinstance(var_19, data_collection_.CollectionResult)
    assert var_19.sources_evaluated == 2787
    assert var_19.sources_processed == -1828
    assert var_19.sources_succeeded == -1597
    assert var_19.sources_failed == 1729
    assert var_19.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_19.duplicates_skipped == -1597
    assert var_19.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_19.records_persisted == 2787
    assert var_19.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_19.source_statuses == 1729
    assert var_19.collected_records == []
    var_20 = "%Sk[i|1Md"
    assert var_20 == "%Sk[i|1Md"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=var_20,
        source_type=var_20,
        status=var_20,
        new_count=None,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_23 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_24 = data_collection_.run_automated_collection()
    var_25 = data_collection_.format_collection_report(result=var_24)
    var_26 = hash
    var_27 = -609
    assert var_27 == -609
    var_28 = "condo8type"
    assert var_28 == "condo8type"
    var_29 = data_collection_.CollectionResult(
        sources_evaluated=var_26,
        sources_processed=var_23,
        sources_succeeded=var_26,
        sources_failed=var_27,
        total_extracted=var_24,
        duplicates_skipped=var_23,
        new_records_collected=1095.58,
        records_persisted=var_25,
        target_csv_path=var_26,
        collected_at=var_28,
    )
    assert isinstance(var_29, data_collection_.CollectionResult)
    assert var_29.sources_processed == []
    assert var_29.sources_failed == -609
    assert var_29.duplicates_skipped == []
    assert var_29.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_29.collected_at == "condo8type"
    assert var_29.source_statuses == []
    assert var_29.collected_records == []
    var_7.handle_starttag(tag="studio", attrs=var_26)


@pytest.mark.xfail(strict=True)
def test_95():
    data_collection_.extract_property_records(raw_payload=3)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_3.handle_data(data=None)
    var_5 = lambda *args, **kwargs: [728, -11.45]
    var_6 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_5)
    data_collection_.format_collection_report(result=var_6)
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
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_10)
    var_12 = lambda *args, **kwargs: [728, -11.45]
    var_13 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_12)
    data_collection_.format_collection_report(result=var_13)
    var_15 = "%Sk[i|1Md"
    assert var_15 == "%Sk[i|1Md"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=var_15,
        source_type=var_15,
        status=var_15,
        new_count=None,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_15, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_19 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_20 = data_collection_.run_automated_collection()
    var_21 = data_collection_.format_collection_report(result=var_20)
    var_22 = hash
    var_23 = -609
    assert var_23 == -609
    var_24 = "condo8type"
    assert var_24 == "condo8type"
    var_25 = data_collection_.CollectionResult(
        sources_evaluated=var_22,
        sources_processed=var_19,
        sources_succeeded=var_22,
        sources_failed=var_23,
        total_extracted=var_20,
        duplicates_skipped=var_19,
        new_records_collected=1095.58,
        records_persisted=var_21,
        target_csv_path=var_22,
        collected_at=var_24,
    )
    assert isinstance(var_25, data_collection_.CollectionResult)
    assert var_25.sources_processed == []
    assert var_25.sources_failed == -609
    assert var_25.duplicates_skipped == []
    assert var_25.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_25.collected_at == "condo8type"
    assert var_25.source_statuses == []
    assert var_25.collected_records == []
    var_26 = var_20.__eq__(other=var_21)
    data_collection_.extract_property_records(raw_payload=3)
    var_28 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_29 = data_collection_.run_automated_collection()
    var_30 = data_collection_.format_collection_report(result=var_29)
    var_31 = hash
    var_32 = -609
    assert var_32 == -609
    var_33 = "condo8type"
    assert var_33 == "condo8type"
    var_34 = data_collection_.CollectionResult(
        sources_evaluated=var_31,
        sources_processed=var_28,
        sources_succeeded=var_31,
        sources_failed=var_32,
        total_extracted=var_29,
        duplicates_skipped=var_28,
        new_records_collected=1095.58,
        records_persisted=var_30,
        target_csv_path=var_31,
        collected_at=var_33,
    )
    assert isinstance(var_34, data_collection_.CollectionResult)
    assert var_34.sources_processed == []
    assert var_34.sources_failed == -609
    assert var_34.duplicates_skipped == []
    assert var_34.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_34.collected_at == "condo8type"
    assert var_34.source_statuses == []
    assert var_34.collected_records == []
    var_35 = "%Sk[i|1Md"
    assert var_35 == "%Sk[i|1Md"
    var_36 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=var_35,
        source_type=var_35,
        status=var_35,
        new_count=None,
    )
    assert var_36 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_37 = data_collection_.fetch_raw_collected_data(
        manager=var_35, include_registered_csv_sources=[]
    )
    var_38 = 2787
    assert var_38 == 2787
    var_39 = -1828
    assert var_39 == -1828
    var_40 = -1597
    assert var_40 == -1597
    var_41 = 1729
    assert var_41 == 1729
    var_42 = lambda *args, **kwargs: 2753
    var_43 = data_collection_.CollectionResult(
        sources_evaluated=var_38,
        sources_processed=var_39,
        sources_succeeded=var_40,
        sources_failed=var_41,
        total_extracted=var_36,
        duplicates_skipped=var_40,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_38,
        target_csv_path=var_36,
        collected_at=var_42,
        source_statuses=var_41,
        collected_records=var_37,
    )
    assert isinstance(var_43, data_collection_.CollectionResult)
    assert var_43.sources_evaluated == 2787
    assert var_43.sources_processed == -1828
    assert var_43.sources_succeeded == -1597
    assert var_43.sources_failed == 1729
    assert var_43.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_43.duplicates_skipped == -1597
    assert var_43.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_43.records_persisted == 2787
    assert var_43.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_43.source_statuses == 1729
    assert var_43.collected_records == []
    var_44 = True
    assert var_44 is True
    data_collection_.run_automated_collection(
        manager=var_5, persist_to_properties_csv=var_44, timeout=var_26
    )


@pytest.mark.xfail(strict=True)
def test_96():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_13.handle_data(data=None)
    data_collection_.extract_property_records(raw_payload=3)
    var_16 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_17 = data_collection_.run_automated_collection()
    var_18 = data_collection_.format_collection_report(result=var_17)
    var_19 = hash
    var_20 = -609
    assert var_20 == -609
    var_21 = "condo8type"
    assert var_21 == "condo8type"
    var_22 = data_collection_.CollectionResult(
        sources_evaluated=var_19,
        sources_processed=var_16,
        sources_succeeded=var_19,
        sources_failed=var_20,
        total_extracted=var_17,
        duplicates_skipped=var_16,
        new_records_collected=1095.58,
        records_persisted=var_18,
        target_csv_path=var_19,
        collected_at=var_21,
    )
    assert isinstance(var_22, data_collection_.CollectionResult)
    assert var_22.sources_processed == []
    assert var_22.sources_failed == -609
    assert var_22.duplicates_skipped == []
    assert var_22.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_22.collected_at == "condo8type"
    assert var_22.source_statuses == []
    assert var_22.collected_records == []
    var_23 = "%Sk[i|1Md"
    assert var_23 == "%Sk[i|1Md"
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=var_23,
        source_type=var_23,
        status=var_23,
        new_count=None,
    )
    assert var_24 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_23, include_registered_csv_sources=[]
    )
    data_collection_.collect_from_csv_source(source={1000.0, True, "_,house"})


@pytest.mark.xfail(strict=True)
def test_97():
    data_collection_.run_automated_collection(source_type=161)


def test_98():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    var_2.__eq__(other=var_1)


@pytest.mark.xfail(strict=True)
def test_99():
    var_0 = lambda *args, **kwargs: [80, "4", False]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = object
    var_2 = 2
    assert var_2 == 2
    var_3 = -307
    assert var_3 == -307
    var_4 = -2957
    assert var_4 == -2957
    var_5 = 154.1
    assert var_5 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_6 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_5
    )
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_0,
        sources_succeeded=var_1,
        sources_failed=var_2,
        total_extracted=var_1,
        duplicates_skipped=var_2,
        new_records_collected=var_3,
        records_persisted=var_4,
        target_csv_path=var_3,
        collected_at="Source type (",
        collected_records=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_7.sources_failed == 2
    assert var_7.duplicates_skipped == 2
    assert var_7.new_records_collected == -307
    assert var_7.records_persisted == -2957
    assert var_7.target_csv_path == -307
    assert var_7.collected_at == "Source type ("
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    var_11 = data_collection_.format_collection_report(result=var_10)
    var_12 = hash
    var_13 = -609
    assert var_13 == -609
    var_14 = "condo8type"
    assert var_14 == "condo8type"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_9,
        sources_succeeded=var_12,
        sources_failed=var_13,
        total_extracted=var_10,
        duplicates_skipped=var_9,
        new_records_collected=1095.58,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_processed == []
    assert var_15.sources_failed == -609
    assert var_15.duplicates_skipped == []
    assert var_15.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_15.collected_at == "condo8type"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_10.__eq__(other=var_11)
    var_17 = lambda *args, **kwargs: [728, -11.45]
    var_18 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_17)
    data_collection_.format_collection_report(result=var_18)
    var_20 = "%Sk[i|1Md"
    assert var_20 == "%Sk[i|1Md"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=var_20,
        source_type=var_20,
        status=var_20,
        new_count=None,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_20, include_registered_csv_sources=[]
    )
    var_23 = lambda *args, **kwargs: [728, -11.45]
    var_24 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_23)
    data_collection_.format_collection_report(result=var_24)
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
    assert var_26.html_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_30.html_records == []
    var_30.handle_data(data=None)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_33 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_33)
    var_35 = "%Sk[i|1Md"
    assert var_35 == "%Sk[i|1Md"
    var_36 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=var_35,
        source_type=var_35,
        status=var_35,
        new_count=None,
    )
    assert var_36 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_37 = data_collection_.fetch_raw_collected_data(
        manager=var_35, include_registered_csv_sources=[]
    )
    var_38 = 2787
    assert var_38 == 2787
    var_39 = -1828
    assert var_39 == -1828
    var_40 = -1597
    assert var_40 == -1597
    var_41 = 1729
    assert var_41 == 1729
    var_42 = lambda *args, **kwargs: 2753
    var_43 = data_collection_.CollectionResult(
        sources_evaluated=var_38,
        sources_processed=var_39,
        sources_succeeded=var_40,
        sources_failed=var_41,
        total_extracted=var_36,
        duplicates_skipped=var_40,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_38,
        target_csv_path=var_36,
        collected_at=var_42,
        source_statuses=var_41,
        collected_records=var_37,
    )
    assert isinstance(var_43, data_collection_.CollectionResult)
    assert var_43.sources_evaluated == 2787
    assert var_43.sources_processed == -1828
    assert var_43.sources_succeeded == -1597
    assert var_43.sources_failed == 1729
    assert var_43.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_43.duplicates_skipped == -1597
    assert var_43.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_43.records_persisted == 2787
    assert var_43.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_43.source_statuses == 1729
    assert var_43.collected_records == []
    data_collection_.extract_collected_property_locations(records=var_17, persist=var_1)


@pytest.mark.xfail(strict=True)
def test_100():
    var_0 = 6
    assert var_0 == 6
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_2 = "A2 Jn`%\nZ6rU_Y"
    assert var_2 == "A2 Jn`%\nZ6rU_Y"
    data_collection_.IncrementalEncoder()


@pytest.mark.xfail(strict=True)
def test_101():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = lambda *args, **kwargs: [728, -11.45]
    var_9 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_8)
    data_collection_.format_collection_report(result=var_9)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_12 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_12)
    data_collection_.format_collection_report(result=False)


@pytest.mark.xfail(strict=True)
def test_102():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_4 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_4)
    var_6 = lambda *args, **kwargs: [80, "4", False]
    var_7 = object
    var_8 = 2
    assert var_8 == 2
    var_9 = -307
    assert var_9 == -307
    var_10 = -2957
    assert var_10 == -2957
    var_11 = 154.1
    assert var_11 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_12 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_11
    )
    var_13 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_6,
        sources_succeeded=var_7,
        sources_failed=var_8,
        total_extracted=var_7,
        duplicates_skipped=var_8,
        new_records_collected=var_9,
        records_persisted=var_10,
        target_csv_path=var_9,
        collected_at="Source type (",
        collected_records=var_12,
    )
    assert isinstance(var_13, data_collection_.CollectionResult)
    assert var_13.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_13.sources_failed == 2
    assert var_13.duplicates_skipped == 2
    assert var_13.new_records_collected == -307
    assert var_13.records_persisted == -2957
    assert var_13.target_csv_path == -307
    assert var_13.collected_at == "Source type ("
    assert var_13.source_statuses == []
    assert var_13.collected_records == []
    var_14 = lambda *args, **kwargs: 1961
    data_collection_.extract_collected_property_locations(target_csv_path=var_14)


@pytest.mark.xfail(strict=True)
def test_103():
    data_collection_.collect_from_registered_sources(target_csv_path=(" (", 4, -1155))


@pytest.mark.xfail(strict=True)
def test_104():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    var_11 = data_collection_.format_collection_report(result=var_10)
    var_12 = hash
    var_13 = -609
    assert var_13 == -609
    var_14 = "condo8type"
    assert var_14 == "condo8type"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_9,
        sources_succeeded=var_12,
        sources_failed=var_13,
        total_extracted=var_10,
        duplicates_skipped=var_9,
        new_records_collected=1095.58,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_processed == []
    assert var_15.sources_failed == -609
    assert var_15.duplicates_skipped == []
    assert var_15.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_15.collected_at == "condo8type"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_10.__eq__(other=var_11)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_19.html_records == []
    var_19.handle_data(data=None)
    var_21 = "%Sk[i|1Md"
    assert var_21 == "%Sk[i|1Md"
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_21,
        source_name=var_21,
        source_type=var_21,
        status=var_21,
        new_count=None,
    )
    assert var_22 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_23 = lambda *args, **kwargs: [728, -11.45]
    var_24 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_23)
    data_collection_.format_collection_report(result=var_24)
    var_26 = "%Sk[i|1Md"
    assert var_26 == "%Sk[i|1Md"
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_26,
        source_name=var_26,
        source_type=var_26,
        status=var_26,
        new_count=None,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_28 = data_collection_.fetch_raw_collected_data(
        manager=var_26, include_registered_csv_sources=[]
    )
    var_29 = 2787
    assert var_29 == 2787
    var_30 = -1828
    assert var_30 == -1828
    var_31 = -1597
    assert var_31 == -1597
    var_32 = 1729
    assert var_32 == 1729
    var_33 = lambda *args, **kwargs: 2753
    var_34 = data_collection_.CollectionResult(
        sources_evaluated=var_29,
        sources_processed=var_30,
        sources_succeeded=var_31,
        sources_failed=var_32,
        total_extracted=var_27,
        duplicates_skipped=var_31,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_29,
        target_csv_path=var_27,
        collected_at=var_33,
        source_statuses=var_32,
        collected_records=var_28,
    )
    assert isinstance(var_34, data_collection_.CollectionResult)
    assert var_34.sources_evaluated == 2787
    assert var_34.sources_processed == -1828
    assert var_34.sources_succeeded == -1597
    assert var_34.sources_failed == 1729
    assert var_34.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_34.duplicates_skipped == -1597
    assert var_34.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_34.records_persisted == 2787
    assert var_34.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_34.source_statuses == 1729
    assert var_34.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_36 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_36, data_collection_._PropertyHtmlParser)
    assert var_36.convert_charrefs is True
    assert var_36.scripting is False
    assert var_36.rawdata == ""
    assert var_36.lasttag == "???"
    assert var_36.interesting == re.compile("[&<]")
    assert var_36.cdata_elem is None
    assert var_36.lineno == 1
    assert var_36.offset == 0
    assert var_36.json_ld_blocks == []
    assert var_36.html_records == []
    var_37 = "V)"
    assert var_37 == "V)"
    var_36.handle_endtag(tag=var_37)
    var_39 = "%Sk[i|1Md"
    assert var_39 == "%Sk[i|1Md"
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=var_39,
        source_name=var_39,
        source_type=var_39,
        status=var_39,
        new_count=None,
    )
    assert var_40 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_39, include_registered_csv_sources=[]
    )
    var_42 = lambda *args, **kwargs: [80, "4", False]
    var_43 = object
    var_44 = 2
    assert var_44 == 2
    var_45 = -307
    assert var_45 == -307
    var_46 = -2957
    assert var_46 == -2957
    var_47 = 154.1
    assert var_47 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_48 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_47
    )
    var_49 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_42,
        sources_succeeded=var_43,
        sources_failed=var_44,
        total_extracted=var_43,
        duplicates_skipped=var_44,
        new_records_collected=var_45,
        records_persisted=var_46,
        target_csv_path=var_45,
        collected_at="Source type (",
        collected_records=var_48,
    )
    assert isinstance(var_49, data_collection_.CollectionResult)
    assert var_49.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_49.sources_failed == 2
    assert var_49.duplicates_skipped == 2
    assert var_49.new_records_collected == -307
    assert var_49.records_persisted == -2957
    assert var_49.target_csv_path == -307
    assert var_49.collected_at == "Source type ("
    assert var_49.source_statuses == []
    assert var_49.collected_records == []
    data_collection_.extract_collected_property_specifications(
        source_csv_path=var_46, target_csv_path={-4443.16, "e' auy:-f\"<"}
    )


@pytest.mark.xfail(strict=True)
def test_105():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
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
    var_3 = "V)"
    assert var_3 == "V)"
    var_2.handle_endtag(tag=var_3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_6 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_6)
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    var_11 = data_collection_.format_collection_report(result=var_10)
    var_12 = hash
    var_13 = -609
    assert var_13 == -609
    var_14 = "condo8type"
    assert var_14 == "condo8type"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_9,
        sources_succeeded=var_12,
        sources_failed=var_13,
        total_extracted=var_10,
        duplicates_skipped=var_9,
        new_records_collected=1095.58,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_processed == []
    assert var_15.sources_failed == -609
    assert var_15.duplicates_skipped == []
    assert var_15.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_15.collected_at == "condo8type"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_16 = lambda *args, **kwargs: [80, "4", False]
    var_17 = object
    var_18 = 2
    assert var_18 == 2
    var_19 = -307
    assert var_19 == -307
    var_20 = -2957
    assert var_20 == -2957
    var_21 = 154.1
    assert var_21 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_22 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_21
    )
    var_23 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_16,
        sources_succeeded=var_17,
        sources_failed=var_18,
        total_extracted=var_17,
        duplicates_skipped=var_18,
        new_records_collected=var_19,
        records_persisted=var_20,
        target_csv_path=var_19,
        collected_at="Source type (",
        collected_records=var_22,
    )
    assert isinstance(var_23, data_collection_.CollectionResult)
    assert var_23.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_23.sources_failed == 2
    assert var_23.duplicates_skipped == 2
    assert var_23.new_records_collected == -307
    assert var_23.records_persisted == -2957
    assert var_23.target_csv_path == -307
    assert var_23.collected_at == "Source type ("
    assert var_23.source_statuses == []
    assert var_23.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_26.html_records == []
    var_26.handle_data(data=None)
    var_28 = "%Sk[i|1Md"
    assert var_28 == "%Sk[i|1Md"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name=var_28,
        source_type=var_28,
        status=var_28,
        new_count=None,
    )
    assert var_29 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_30 = data_collection_.fetch_raw_collected_data(
        manager=var_28, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_32 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_33 = data_collection_.run_automated_collection()
    var_34 = data_collection_.format_collection_report(result=var_33)
    var_35 = hash
    var_36 = -609
    assert var_36 == -609
    var_37 = "condo8type"
    assert var_37 == "condo8type"
    var_38 = data_collection_.CollectionResult(
        sources_evaluated=var_35,
        sources_processed=var_32,
        sources_succeeded=var_35,
        sources_failed=var_36,
        total_extracted=var_33,
        duplicates_skipped=var_32,
        new_records_collected=1095.58,
        records_persisted=var_34,
        target_csv_path=var_35,
        collected_at=var_37,
    )
    assert isinstance(var_38, data_collection_.CollectionResult)
    assert var_38.sources_processed == []
    assert var_38.sources_failed == -609
    assert var_38.duplicates_skipped == []
    assert var_38.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_38.collected_at == "condo8type"
    assert var_38.source_statuses == []
    assert var_38.collected_records == []
    var_33.__eq__(other=var_34)
    data_collection_.deduplicate_property_records(
        new_records=var_30,
        existing_records=1453.58,
        ignored_urls=complex(1746.7614314, 132.90374),
    )


@pytest.mark.xfail(strict=True)
def test_106():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    data_collection_.extract_property_records(raw_payload=3)
    var_10 = lambda *args, **kwargs: [728, -11.45]
    var_11 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_10)
    data_collection_.format_collection_report(result=var_11)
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
    assert var_14.html_records == []
    var_15 = "V)"
    assert var_15 == "V)"
    var_14.handle_endtag(tag=var_15)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_19.html_records == []
    var_19.handle_data(data=None)
    data_collection_.format_collection_report(result={})


@pytest.mark.xfail(strict=True)
def test_107():
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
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
    var_1 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_1)
    var_3 = "%Sk[i|1Md"
    assert var_3 == "%Sk[i|1Md"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_3,
        source_type=var_3,
        status=var_3,
        new_count=None,
    )
    assert var_4 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = data_collection_.fetch_raw_collected_data(
        manager=var_3, include_registered_csv_sources=[]
    )
    var_6 = 2787
    assert var_6 == 2787
    var_7 = -1828
    assert var_7 == -1828
    var_8 = -1597
    assert var_8 == -1597
    var_9 = 1729
    assert var_9 == 1729
    var_10 = lambda *args, **kwargs: 2753
    var_11 = data_collection_.CollectionResult(
        sources_evaluated=var_6,
        sources_processed=var_7,
        sources_succeeded=var_8,
        sources_failed=var_9,
        total_extracted=var_4,
        duplicates_skipped=var_8,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_6,
        target_csv_path=var_4,
        collected_at=var_10,
        source_statuses=var_9,
        collected_records=var_5,
    )
    assert isinstance(var_11, data_collection_.CollectionResult)
    assert var_11.sources_evaluated == 2787
    assert var_11.sources_processed == -1828
    assert var_11.sources_succeeded == -1597
    assert var_11.sources_failed == 1729
    assert var_11.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_11.duplicates_skipped == -1597
    assert var_11.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_11.records_persisted == 2787
    assert var_11.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_11.source_statuses == 1729
    assert var_11.collected_records == []
    data_collection_.collect_from_csv_source(source=var_1)


@pytest.mark.xfail(strict=True)
def test_108():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    data_collection_.deduplicate_property_records(
        new_records=complex(-651.4714, 844.833),
        existing_records=complex(-3286.0, -2516.0),
    )


@pytest.mark.xfail(strict=True)
def test_109():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.extract_property_records(raw_payload=3)
    var_3 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_4 = data_collection_.run_automated_collection()
    var_5 = data_collection_.format_collection_report(result=var_4)
    var_6 = hash
    var_7 = -609
    assert var_7 == -609
    var_8 = "condo8type"
    assert var_8 == "condo8type"
    var_9 = data_collection_.CollectionResult(
        sources_evaluated=var_6,
        sources_processed=var_3,
        sources_succeeded=var_6,
        sources_failed=var_7,
        total_extracted=var_4,
        duplicates_skipped=var_3,
        new_records_collected=1095.58,
        records_persisted=var_5,
        target_csv_path=var_6,
        collected_at=var_8,
    )
    assert isinstance(var_9, data_collection_.CollectionResult)
    assert var_9.sources_processed == []
    assert var_9.sources_failed == -609
    assert var_9.duplicates_skipped == []
    assert var_9.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_9.collected_at == "condo8type"
    assert var_9.source_statuses == []
    assert var_9.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_11 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_11)
    data_collection_.extract_property_records(raw_payload=3)
    var_14 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_15 = data_collection_.run_automated_collection()
    var_16 = data_collection_.format_collection_report(result=var_15)
    var_17 = hash
    var_18 = -609
    assert var_18 == -609
    var_19 = "condo8type"
    assert var_19 == "condo8type"
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=var_17,
        sources_processed=var_14,
        sources_succeeded=var_17,
        sources_failed=var_18,
        total_extracted=var_15,
        duplicates_skipped=var_14,
        new_records_collected=1095.58,
        records_persisted=var_16,
        target_csv_path=var_17,
        collected_at=var_19,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_processed == []
    assert var_20.sources_failed == -609
    assert var_20.duplicates_skipped == []
    assert var_20.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_20.collected_at == "condo8type"
    assert var_20.source_statuses == []
    assert var_20.collected_records == []
    var_15.__eq__(other=var_16)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_23 = lambda *args, **kwargs: [728, -11.45]
    var_24 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_23)
    data_collection_.format_collection_report(result=var_24)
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
    assert var_26.html_records == []
    var_27 = "%Sk[i|1Md"
    assert var_27 == "%Sk[i|1Md"
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_27,
        source_name=var_27,
        source_type=var_27,
        status=var_27,
        new_count=None,
    )
    assert var_28 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_27, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.format_collection_report(result=-663.57)


@pytest.mark.xfail(strict=True)
def test_110():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11 = lambda *args, **kwargs: [728, -11.45]
    var_12 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_11)
    data_collection_.format_collection_report(result=var_12)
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
    assert var_14.html_records == []
    var_15 = "%Sk[i|1Md"
    assert var_15 == "%Sk[i|1Md"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=var_15,
        source_type=var_15,
        status=var_15,
        new_count=None,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_17 = data_collection_.fetch_raw_collected_data(
        manager=var_15, include_registered_csv_sources=[]
    )
    var_18 = 2787
    assert var_18 == 2787
    var_19 = -1828
    assert var_19 == -1828
    var_20 = -1597
    assert var_20 == -1597
    var_21 = 1729
    assert var_21 == 1729
    var_22 = lambda *args, **kwargs: 2753
    var_23 = data_collection_.CollectionResult(
        sources_evaluated=var_18,
        sources_processed=var_19,
        sources_succeeded=var_20,
        sources_failed=var_21,
        total_extracted=var_16,
        duplicates_skipped=var_20,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_18,
        target_csv_path=var_16,
        collected_at=var_22,
        source_statuses=var_21,
        collected_records=var_17,
    )
    assert isinstance(var_23, data_collection_.CollectionResult)
    assert var_23.sources_evaluated == 2787
    assert var_23.sources_processed == -1828
    assert var_23.sources_succeeded == -1597
    assert var_23.sources_failed == 1729
    assert var_23.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_23.duplicates_skipped == -1597
    assert var_23.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_23.records_persisted == 2787
    assert var_23.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_23.source_statuses == 1729
    assert var_23.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.deduplicate_property_records(
        new_records=var_21, existing_records=[]
    )


@pytest.mark.xfail(strict=True)
def test_111():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_2 = lambda *args, **kwargs: [728, -11.45]
    var_3 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_2)
    data_collection_.format_collection_report(result=var_3)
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
    data_collection_.import_csv_properties(file_path=(False, -505, False))


@pytest.mark.xfail(strict=True)
def test_112():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )
    var_3 = data_collection_.fetch_raw_collected_data
    data_collection_.run_automated_collection(min_reliability=var_3, fetch_fn=set())


@pytest.mark.xfail(strict=True)
def test_113():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_5 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_5)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.extract_property_records(raw_payload=3)
    var_9 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_10 = data_collection_.run_automated_collection()
    var_11 = data_collection_.format_collection_report(result=var_10)
    var_12 = hash
    var_13 = -609
    assert var_13 == -609
    var_14 = "condo8type"
    assert var_14 == "condo8type"
    var_15 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_9,
        sources_succeeded=var_12,
        sources_failed=var_13,
        total_extracted=var_10,
        duplicates_skipped=var_9,
        new_records_collected=1095.58,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_14,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_processed == []
    assert var_15.sources_failed == -609
    assert var_15.duplicates_skipped == []
    assert var_15.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_15.collected_at == "condo8type"
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_17 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_18 = data_collection_.run_automated_collection()
    var_19 = data_collection_.format_collection_report(result=var_18)
    var_20 = hash
    var_21 = -609
    assert var_21 == -609
    var_22 = "condo8type"
    assert var_22 == "condo8type"
    var_23 = data_collection_.CollectionResult(
        sources_evaluated=var_20,
        sources_processed=var_17,
        sources_succeeded=var_20,
        sources_failed=var_21,
        total_extracted=var_18,
        duplicates_skipped=var_17,
        new_records_collected=1095.58,
        records_persisted=var_19,
        target_csv_path=var_20,
        collected_at=var_22,
    )
    assert isinstance(var_23, data_collection_.CollectionResult)
    assert var_23.sources_processed == []
    assert var_23.sources_failed == -609
    assert var_23.duplicates_skipped == []
    assert var_23.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_23.collected_at == "condo8type"
    assert var_23.source_statuses == []
    assert var_23.collected_records == []
    var_18.__eq__(other=var_19)
    var_25 = lambda *args, **kwargs: [728, -11.45]
    var_26 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_25)
    data_collection_.format_collection_report(result=var_26)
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
    data_collection_.extract_collected_property_prices()


@pytest.mark.xfail(strict=True)
def test_114():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )
    var_3 = lambda *args, **kwargs: [80, "4", False]
    var_4 = object
    var_5 = 2
    assert var_5 == 2
    var_6 = -307
    assert var_6 == -307
    var_7 = -2957
    assert var_7 == -2957
    var_8 = 154.1
    assert var_8 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_9 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_8
    )
    var_10 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_3,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_4,
        duplicates_skipped=var_5,
        new_records_collected=var_6,
        records_persisted=var_7,
        target_csv_path=var_6,
        collected_at="Source type (",
        collected_records=var_9,
    )
    assert isinstance(var_10, data_collection_.CollectionResult)
    assert var_10.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_10.sources_failed == 2
    assert var_10.duplicates_skipped == 2
    assert var_10.new_records_collected == -307
    assert var_10.records_persisted == -2957
    assert var_10.target_csv_path == -307
    assert var_10.collected_at == "Source type ("
    assert var_10.source_statuses == []
    assert var_10.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_12 = "%Sk[i|1Md"
    assert var_12 == "%Sk[i|1Md"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_12,
        source_type=var_12,
        status=var_12,
        new_count=None,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_14 = data_collection_.fetch_raw_collected_data(
        manager=var_12, include_registered_csv_sources=[]
    )
    var_15 = 2787
    assert var_15 == 2787
    var_16 = -1828
    assert var_16 == -1828
    var_17 = -1597
    assert var_17 == -1597
    var_18 = 1729
    assert var_18 == 1729
    var_19 = lambda *args, **kwargs: 2753
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=var_15,
        sources_processed=var_16,
        sources_succeeded=var_17,
        sources_failed=var_18,
        total_extracted=var_13,
        duplicates_skipped=var_17,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_15,
        target_csv_path=var_13,
        collected_at=var_19,
        source_statuses=var_18,
        collected_records=var_14,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_evaluated == 2787
    assert var_20.sources_processed == -1828
    assert var_20.sources_succeeded == -1597
    assert var_20.sources_failed == 1729
    assert var_20.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_20.duplicates_skipped == -1597
    assert var_20.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_20.records_persisted == 2787
    assert var_20.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_20.source_statuses == 1729
    assert var_20.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_22 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_23 = data_collection_.run_automated_collection()
    var_24 = data_collection_.format_collection_report(result=var_23)
    var_25 = hash
    var_26 = -609
    assert var_26 == -609
    var_27 = "condo8type"
    assert var_27 == "condo8type"
    var_28 = data_collection_.CollectionResult(
        sources_evaluated=var_25,
        sources_processed=var_22,
        sources_succeeded=var_25,
        sources_failed=var_26,
        total_extracted=var_23,
        duplicates_skipped=var_22,
        new_records_collected=1095.58,
        records_persisted=var_24,
        target_csv_path=var_25,
        collected_at=var_27,
    )
    assert isinstance(var_28, data_collection_.CollectionResult)
    assert var_28.sources_processed == []
    assert var_28.sources_failed == -609
    assert var_28.duplicates_skipped == []
    assert var_28.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_28.collected_at == "condo8type"
    assert var_28.source_statuses == []
    assert var_28.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    var_30 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_31 = data_collection_.run_automated_collection()
    var_32 = data_collection_.format_collection_report(result=var_31)
    var_33 = hash
    var_34 = -609
    assert var_34 == -609
    var_35 = "condo8type"
    assert var_35 == "condo8type"
    var_36 = data_collection_.CollectionResult(
        sources_evaluated=var_33,
        sources_processed=var_30,
        sources_succeeded=var_33,
        sources_failed=var_34,
        total_extracted=var_31,
        duplicates_skipped=var_30,
        new_records_collected=1095.58,
        records_persisted=var_32,
        target_csv_path=var_33,
        collected_at=var_35,
    )
    assert isinstance(var_36, data_collection_.CollectionResult)
    assert var_36.sources_processed == []
    assert var_36.sources_failed == -609
    assert var_36.duplicates_skipped == []
    assert var_36.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_36.collected_at == "condo8type"
    assert var_36.source_statuses == []
    assert var_36.collected_records == []
    var_31.__eq__(other=var_32)
    data_collection_.get_reliable_sources(
        min_reliability=complex(1723.63588, 4405.844794)
    )


@pytest.mark.xfail(strict=True)
def test_115():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_2 = data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )
    var_3 = 2787
    assert var_3 == 2787
    var_4 = -1828
    assert var_4 == -1828
    var_5 = -1597
    assert var_5 == -1597
    var_6 = 1729
    assert var_6 == 1729
    var_7 = lambda *args, **kwargs: 2753
    var_8 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_4,
        sources_succeeded=var_5,
        sources_failed=var_6,
        total_extracted=var_1,
        duplicates_skipped=var_5,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_3,
        target_csv_path=var_1,
        collected_at=var_7,
        source_statuses=var_6,
        collected_records=var_2,
    )
    assert isinstance(var_8, data_collection_.CollectionResult)
    assert var_8.sources_evaluated == 2787
    assert var_8.sources_processed == -1828
    assert var_8.sources_succeeded == -1597
    assert var_8.sources_failed == 1729
    assert var_8.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_8.duplicates_skipped == -1597
    assert var_8.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_8.records_persisted == 2787
    assert var_8.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_8.source_statuses == 1729
    assert var_8.collected_records == []
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_9, include_registered_csv_sources=[]
    )
    var_12 = "%Sk[i|1Md"
    assert var_12 == "%Sk[i|1Md"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_12,
        source_type=var_12,
        status=var_12,
        new_count=None,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_16 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_16, data_collection_._PropertyHtmlParser)
    assert var_16.convert_charrefs is True
    assert var_16.scripting is False
    assert var_16.rawdata == ""
    assert var_16.lasttag == "???"
    assert var_16.interesting == re.compile("[&<]")
    assert var_16.cdata_elem is None
    assert var_16.lineno == 1
    assert var_16.offset == 0
    assert var_16.json_ld_blocks == []
    assert var_16.html_records == []
    var_16.handle_data(data=None)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_19 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_19)
    data_collection_.extract_property_records(raw_payload=3)
    var_22 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_23 = data_collection_.run_automated_collection()
    var_24 = data_collection_.format_collection_report(result=var_23)
    var_25 = hash
    var_26 = -609
    assert var_26 == -609
    var_27 = "condo8type"
    assert var_27 == "condo8type"
    var_28 = data_collection_.CollectionResult(
        sources_evaluated=var_25,
        sources_processed=var_22,
        sources_succeeded=var_25,
        sources_failed=var_26,
        total_extracted=var_23,
        duplicates_skipped=var_22,
        new_records_collected=1095.58,
        records_persisted=var_24,
        target_csv_path=var_25,
        collected_at=var_27,
    )
    assert isinstance(var_28, data_collection_.CollectionResult)
    assert var_28.sources_processed == []
    assert var_28.sources_failed == -609
    assert var_28.duplicates_skipped == []
    assert var_28.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_28.collected_at == "condo8type"
    assert var_28.source_statuses == []
    assert var_28.collected_records == []
    var_29 = lambda *args, **kwargs: [728, -11.45]
    var_30 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_29)
    data_collection_.format_collection_report(result=var_30)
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
    assert var_32.html_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.generate_mock_collected_properties(manager=-224.87)


@pytest.mark.xfail(strict=True)
def test_116():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_4 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_5 = data_collection_.run_automated_collection()
    var_6 = data_collection_.format_collection_report(result=var_5)
    var_7 = hash
    var_8 = -609
    assert var_8 == -609
    var_9 = "condo8type"
    assert var_9 == "condo8type"
    var_10 = data_collection_.CollectionResult(
        sources_evaluated=var_7,
        sources_processed=var_4,
        sources_succeeded=var_7,
        sources_failed=var_8,
        total_extracted=var_5,
        duplicates_skipped=var_4,
        new_records_collected=1095.58,
        records_persisted=var_6,
        target_csv_path=var_7,
        collected_at=var_9,
    )
    assert isinstance(var_10, data_collection_.CollectionResult)
    assert var_10.sources_processed == []
    assert var_10.sources_failed == -609
    assert var_10.duplicates_skipped == []
    assert var_10.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_10.collected_at == "condo8type"
    assert var_10.source_statuses == []
    assert var_10.collected_records == []
    var_5.__eq__(other=var_6)
    data_collection_.extract_property_records(raw_payload=3)
    var_13 = lambda *args, **kwargs: [80, "4", False]
    var_14 = object
    var_15 = 2
    assert var_15 == 2
    var_16 = -307
    assert var_16 == -307
    var_17 = -2957
    assert var_17 == -2957
    var_18 = 154.1
    assert var_18 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_19 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_18
    )
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_13,
        sources_succeeded=var_14,
        sources_failed=var_15,
        total_extracted=var_14,
        duplicates_skipped=var_15,
        new_records_collected=var_16,
        records_persisted=var_17,
        target_csv_path=var_16,
        collected_at="Source type (",
        collected_records=var_19,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_20.sources_failed == 2
    assert var_20.duplicates_skipped == 2
    assert var_20.new_records_collected == -307
    assert var_20.records_persisted == -2957
    assert var_20.target_csv_path == -307
    assert var_20.collected_at == "Source type ("
    assert var_20.source_statuses == []
    assert var_20.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_22 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_22)
    var_24 = "%Sk[i|1Md"
    assert var_24 == "%Sk[i|1Md"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=var_24,
        source_type=var_24,
        status=var_24,
        new_count=None,
    )
    assert var_25 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.run_automated_collection(
        manager=var_15,
        min_reliability=var_18,
        source_type=b"\x83\xa1\xbe\xd2q\x06\x9b\x83\xbf\xab\x98\xf0\x1d8j",
        target_csv_path=var_1,
        deduplicate=var_16,
        timeout={False, "v7Y", 'nk:tV!BDhK!^+"$"r\n'},
    )


@pytest.mark.xfail(strict=True)
def test_117():
    var_0 = 0
    assert var_0 == 0
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_2 = -1233
    assert var_2 == -1233
    data_collection_.load_properties_csv(csv_path=var_2)


def test_118():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
    var_4 = data_collection_.fetch_raw_collected_data
    var_5 = "i\x0bR^2H`{}."
    assert var_5 == "i\x0bR^2H`{}."
    var_6 = "A#x\x0b\tGNak`D{MJ L"
    assert var_6 == "A#x\x0b\tGNak`D{MJ L"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id={"UNKNOWN": "];ta-`NG.W"},
        source_name=var_4,
        source_type=var_5,
        status=var_6,
        extracted_count=var_4,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == {"UNKNOWN": "];ta-`NG.W"}
    assert var_7.source_type == "i\x0bR^2H`{}."
    assert var_7.status == "A#x\x0b\tGNak`D{MJ L"
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = (
        lambda *args, **kwargs: "yes.======================================================================\n              automated property collection report              \n======================================================================\ncollected at       : 2026-12-18t17:37:16+00:00\nsources evaluated  : 0\nsources processed  : 0 (succeeded: 0, failed: 0)\nrecords extracted  : 0\nduplicates skipped : 0\nnew records added  : 0\nrecords persisted  : 0 -> c:\\users\\sasid\\.gemini\\antigravity\\brain\\a2370ca2-3536-4d71-b089-a1765fa97310\\scratch\\pynguin_proj_dc\\data\\properties.csv\n======================================================================"
    )
    var_7.__eq__(other=var_8)


@pytest.mark.xfail(strict=True)
def test_119():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    data_collection_.deduplicate_property_records(new_records=False)


@pytest.mark.xfail(strict=True)
def test_120():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = var_2.__eq__(other=var_3)
    var_9 = "%Sk[i|1Md"
    assert var_9 == "%Sk[i|1Md"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_9,
        source_type=var_9,
        status=var_9,
        new_count=None,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11 = data_collection_.fetch_raw_collected_data(
        manager=var_9, include_registered_csv_sources=[]
    )
    var_12 = 2787
    assert var_12 == 2787
    var_13 = -1828
    assert var_13 == -1828
    var_14 = -1597
    assert var_14 == -1597
    var_15 = 1729
    assert var_15 == 1729
    var_16 = lambda *args, **kwargs: 2753
    var_17 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_13,
        sources_succeeded=var_14,
        sources_failed=var_15,
        total_extracted=var_10,
        duplicates_skipped=var_14,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_12,
        target_csv_path=var_10,
        collected_at=var_16,
        source_statuses=var_15,
        collected_records=var_11,
    )
    assert isinstance(var_17, data_collection_.CollectionResult)
    assert var_17.sources_evaluated == 2787
    assert var_17.sources_processed == -1828
    assert var_17.sources_succeeded == -1597
    assert var_17.sources_failed == 1729
    assert var_17.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_17.duplicates_skipped == -1597
    assert var_17.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_17.records_persisted == 2787
    assert var_17.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_17.source_statuses == 1729
    assert var_17.collected_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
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
    var_21 = "V)"
    assert var_21 == "V)"
    var_20.handle_endtag(tag=var_21)
    var_23 = lambda *args, **kwargs: [80, "4", False]
    var_24 = object
    var_25 = 2
    assert var_25 == 2
    var_26 = -307
    assert var_26 == -307
    var_27 = -2957
    assert var_27 == -2957
    var_28 = 154.1
    assert var_28 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_29 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_28
    )
    var_30 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_23,
        sources_succeeded=var_24,
        sources_failed=var_25,
        total_extracted=var_24,
        duplicates_skipped=var_25,
        new_records_collected=var_26,
        records_persisted=var_27,
        target_csv_path=var_26,
        collected_at="Source type (",
        collected_records=var_29,
    )
    assert isinstance(var_30, data_collection_.CollectionResult)
    assert var_30.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_30.sources_failed == 2
    assert var_30.duplicates_skipped == 2
    assert var_30.new_records_collected == -307
    assert var_30.records_persisted == -2957
    assert var_30.target_csv_path == -307
    assert var_30.collected_at == "Source type ("
    assert var_30.source_statuses == []
    assert var_30.collected_records == []
    var_31 = lambda *args, **kwargs: [728, -11.45]
    var_32 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_31)
    data_collection_.format_collection_report(result=var_32)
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
    assert var_35.html_records == []
    var_36 = "%Sk[i|1Md"
    assert var_36 == "%Sk[i|1Md"
    var_37 = data_collection_.SourceCollectionStatus(
        source_id=var_36,
        source_name=var_36,
        source_type=var_36,
        status=var_36,
        new_count=None,
    )
    assert var_37 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_36, include_registered_csv_sources=[]
    )
    var_39 = lambda *args, **kwargs: [728, -11.45]
    var_40 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_39)
    data_collection_.format_collection_report(result=var_40)
    data_collection_.run_automated_collection(manager=var_34, source_type=var_8)


@pytest.mark.xfail(strict=True)
def test_121():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_2 = data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )
    var_3 = 2787
    assert var_3 == 2787
    var_4 = -1828
    assert var_4 == -1828
    var_5 = -1597
    assert var_5 == -1597
    var_6 = 1729
    assert var_6 == 1729
    var_7 = lambda *args, **kwargs: 2753
    var_8 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_4,
        sources_succeeded=var_5,
        sources_failed=var_6,
        total_extracted=var_1,
        duplicates_skipped=var_5,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_3,
        target_csv_path=var_1,
        collected_at=var_7,
        source_statuses=var_6,
        collected_records=var_2,
    )
    assert isinstance(var_8, data_collection_.CollectionResult)
    assert var_8.sources_evaluated == 2787
    assert var_8.sources_processed == -1828
    assert var_8.sources_succeeded == -1597
    assert var_8.sources_failed == 1729
    assert var_8.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_8.duplicates_skipped == -1597
    assert var_8.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_8.records_persisted == 2787
    assert var_8.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_8.source_statuses == 1729
    assert var_8.collected_records == []
    data_collection_.extract_collected_property_locations(
        records=complex(-708.4159, -823.7), target_csv_path=var_5
    )


@pytest.mark.xfail(strict=True)
def test_122():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    var_5 = "%Sk[i|1Md"
    assert var_5 == "%Sk[i|1Md"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=var_5,
        source_type=var_5,
        status=var_5,
        new_count=None,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7 = data_collection_.fetch_raw_collected_data(
        manager=var_5, include_registered_csv_sources=[]
    )
    var_8 = 2787
    assert var_8 == 2787
    var_9 = -1828
    assert var_9 == -1828
    var_10 = -1597
    assert var_10 == -1597
    var_11 = 1729
    assert var_11 == 1729
    var_12 = lambda *args, **kwargs: 2753
    var_13 = data_collection_.CollectionResult(
        sources_evaluated=var_8,
        sources_processed=var_9,
        sources_succeeded=var_10,
        sources_failed=var_11,
        total_extracted=var_6,
        duplicates_skipped=var_10,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_8,
        target_csv_path=var_6,
        collected_at=var_12,
        source_statuses=var_11,
        collected_records=var_7,
    )
    assert isinstance(var_13, data_collection_.CollectionResult)
    assert var_13.sources_evaluated == 2787
    assert var_13.sources_processed == -1828
    assert var_13.sources_succeeded == -1597
    assert var_13.sources_failed == 1729
    assert var_13.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_13.duplicates_skipped == -1597
    assert var_13.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_13.records_persisted == 2787
    assert var_13.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_13.source_statuses == 1729
    assert var_13.collected_records == []
    var_14 = "%Sk[i|1Md"
    assert var_14 == "%Sk[i|1Md"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_14,
        source_type=var_14,
        status=var_14,
        new_count=None,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_16 = lambda *args, **kwargs: [728, -11.45]
    var_17 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_16)
    data_collection_.format_collection_report(result=var_17)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_21.handle_data(data=None)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_26 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_27 = data_collection_.run_automated_collection()
    var_28 = data_collection_.format_collection_report(result=var_27)
    var_29 = hash
    var_30 = -609
    assert var_30 == -609
    var_31 = "condo8type"
    assert var_31 == "condo8type"
    var_32 = data_collection_.CollectionResult(
        sources_evaluated=var_29,
        sources_processed=var_26,
        sources_succeeded=var_29,
        sources_failed=var_30,
        total_extracted=var_27,
        duplicates_skipped=var_26,
        new_records_collected=1095.58,
        records_persisted=var_28,
        target_csv_path=var_29,
        collected_at=var_31,
    )
    assert isinstance(var_32, data_collection_.CollectionResult)
    assert var_32.sources_processed == []
    assert var_32.sources_failed == -609
    assert var_32.duplicates_skipped == []
    assert var_32.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_32.collected_at == "condo8type"
    assert var_32.source_statuses == []
    assert var_32.collected_records == []
    var_27.__eq__(other=var_28)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_35 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_35)
    data_collection_.extract_collected_property_specifications(source_csv_path=var_32)


@pytest.mark.xfail(strict=True)
def test_123():
    data_collection_.extract_collected_property_locations(
        target_csv_path={"href": False, "surrey": 2}, include_component_columns=True
    )


@pytest.mark.xfail(strict=True)
def test_124():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    var_5 = "%Sk[i|1Md"
    assert var_5 == "%Sk[i|1Md"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=var_5,
        source_type=var_5,
        status=var_5,
        new_count=None,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_7 = data_collection_.fetch_raw_collected_data(
        manager=var_5, include_registered_csv_sources=[]
    )
    var_8 = 2787
    assert var_8 == 2787
    var_9 = -1828
    assert var_9 == -1828
    var_10 = -1597
    assert var_10 == -1597
    var_11 = 1729
    assert var_11 == 1729
    var_12 = lambda *args, **kwargs: 2753
    var_13 = data_collection_.CollectionResult(
        sources_evaluated=var_8,
        sources_processed=var_9,
        sources_succeeded=var_10,
        sources_failed=var_11,
        total_extracted=var_6,
        duplicates_skipped=var_10,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_8,
        target_csv_path=var_6,
        collected_at=var_12,
        source_statuses=var_11,
        collected_records=var_7,
    )
    assert isinstance(var_13, data_collection_.CollectionResult)
    assert var_13.sources_evaluated == 2787
    assert var_13.sources_processed == -1828
    assert var_13.sources_succeeded == -1597
    assert var_13.sources_failed == 1729
    assert var_13.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_13.duplicates_skipped == -1597
    assert var_13.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_13.records_persisted == 2787
    assert var_13.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_13.source_statuses == 1729
    assert var_13.collected_records == []
    var_14 = lambda *args, **kwargs: [728, -11.45]
    var_15 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_14)
    data_collection_.format_collection_report(result=var_15)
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
    assert var_17.html_records == []
    var_18 = "%Sk[i|1Md"
    assert var_18 == "%Sk[i|1Md"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=var_18,
        source_type=var_18,
        status=var_18,
        new_count=None,
    )
    assert var_19 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_22 = "V)"
    assert var_22 == "V)"
    var_21.handle_endtag(tag=var_22)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_26.html_records == []
    var_26.handle_data(data=None)
    data_collection_.extract_property_records(raw_payload=3)
    var_29 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_30 = data_collection_.run_automated_collection()
    var_31 = data_collection_.format_collection_report(result=var_30)
    var_32 = hash
    var_33 = -609
    assert var_33 == -609
    var_34 = "condo8type"
    assert var_34 == "condo8type"
    var_35 = data_collection_.CollectionResult(
        sources_evaluated=var_32,
        sources_processed=var_29,
        sources_succeeded=var_32,
        sources_failed=var_33,
        total_extracted=var_30,
        duplicates_skipped=var_29,
        new_records_collected=1095.58,
        records_persisted=var_31,
        target_csv_path=var_32,
        collected_at=var_34,
    )
    assert isinstance(var_35, data_collection_.CollectionResult)
    assert var_35.sources_processed == []
    assert var_35.sources_failed == -609
    assert var_35.duplicates_skipped == []
    assert var_35.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_35.collected_at == "condo8type"
    assert var_35.source_statuses == []
    assert var_35.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.extract_property_records(raw_payload=3)
    var_38 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_39 = data_collection_.run_automated_collection()
    var_40 = data_collection_.format_collection_report(result=var_39)
    var_41 = hash
    var_42 = -609
    assert var_42 == -609
    var_43 = "condo8type"
    assert var_43 == "condo8type"
    var_44 = data_collection_.CollectionResult(
        sources_evaluated=var_41,
        sources_processed=var_38,
        sources_succeeded=var_41,
        sources_failed=var_42,
        total_extracted=var_39,
        duplicates_skipped=var_38,
        new_records_collected=1095.58,
        records_persisted=var_40,
        target_csv_path=var_41,
        collected_at=var_43,
    )
    assert isinstance(var_44, data_collection_.CollectionResult)
    assert var_44.sources_processed == []
    assert var_44.sources_failed == -609
    assert var_44.duplicates_skipped == []
    assert var_44.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_44.collected_at == "condo8type"
    assert var_44.source_statuses == []
    assert var_44.collected_records == []
    var_39.__eq__(other=var_40)
    data_collection_.extract_collected_property_specifications()


@pytest.mark.xfail(strict=True)
def test_125():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
    var_4 = True
    assert var_4 is True
    data_collection_.extract_collected_property_specifications(
        records=-1791.13, source_csv_path=var_2, persist=var_4
    )


@pytest.mark.xfail(strict=True)
def test_126():
    data_collection_.get_reliable_sources(source_type=True)


@pytest.mark.xfail(strict=True)
def test_127():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_2.__eq__(other=var_3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_12.html_records == []
    var_12.handle_data(data=None)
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
    assert var_14.html_records == []
    var_15 = "V)"
    assert var_15 == "V)"
    var_14.handle_endtag(tag=var_15)
    var_14.handle_endtag(tag=var_15)
    var_18 = lambda *args, **kwargs: [728, -11.45]
    var_19 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_18)
    data_collection_.format_collection_report(result=var_19)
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
    assert var_22.html_records == []
    var_23 = "%Sk[i|1Md"
    assert var_23 == "%Sk[i|1Md"
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=var_23,
        source_type=var_23,
        status=var_23,
        new_count=None,
    )
    assert var_24 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_23, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_28 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_28)
    var_30 = "%Sk[i|1Md"
    assert var_30 == "%Sk[i|1Md"
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_30,
        source_name=var_30,
        source_type=var_30,
        status=var_30,
        new_count=None,
    )
    assert var_31 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_32 = data_collection_.fetch_raw_collected_data(
        manager=var_30, include_registered_csv_sources=[]
    )
    var_33 = 2787
    assert var_33 == 2787
    var_34 = -1828
    assert var_34 == -1828
    var_35 = -1597
    assert var_35 == -1597
    var_36 = 1729
    assert var_36 == 1729
    var_37 = lambda *args, **kwargs: 2753
    var_38 = data_collection_.CollectionResult(
        sources_evaluated=var_33,
        sources_processed=var_34,
        sources_succeeded=var_35,
        sources_failed=var_36,
        total_extracted=var_31,
        duplicates_skipped=var_35,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_33,
        target_csv_path=var_31,
        collected_at=var_37,
        source_statuses=var_36,
        collected_records=var_32,
    )
    assert isinstance(var_38, data_collection_.CollectionResult)
    assert var_38.sources_evaluated == 2787
    assert var_38.sources_processed == -1828
    assert var_38.sources_succeeded == -1597
    assert var_38.sources_failed == 1729
    assert var_38.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_38.duplicates_skipped == -1597
    assert var_38.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_38.records_persisted == 2787
    assert var_38.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_38.source_statuses == 1729
    assert var_38.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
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
    assert var_41.html_records == []
    var_41.handle_data(data=None)
    data_collection_.format_collection_report(result=b"\x94]Be\xe9l%\x14G\x7fi")


@pytest.mark.xfail(strict=True)
def test_128():
    data_collection_.extract_property_records(raw_payload=-2191, source="dlZ")


@pytest.mark.xfail(strict=True)
def test_129():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_5.handle_data(data=None)
    var_7 = "%Sk[i|1Md"
    assert var_7 == "%Sk[i|1Md"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=var_7,
        source_type=var_7,
        status=var_7,
        new_count=None,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_7, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_12.html_records == []
    var_12.handle_data(data=None)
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
    assert var_14.html_records == []
    var_15 = "V)"
    assert var_15 == "V)"
    var_14.handle_endtag(tag=var_15)
    var_14.handle_endtag(tag=var_15)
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
    assert var_18.html_records == []
    var_19 = "V)"
    assert var_19 == "V)"
    var_18.handle_endtag(tag=var_19)
    data_collection_.import_csv_properties(file_path=var_0)


@pytest.mark.xfail(strict=True)
def test_130():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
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
    var_6 = "V)"
    assert var_6 == "V)"
    var_5.handle_endtag(tag=var_6)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_10 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_11 = data_collection_.run_automated_collection()
    var_12 = data_collection_.format_collection_report(result=var_11)
    var_13 = hash
    var_14 = -609
    assert var_14 == -609
    var_15 = "condo8type"
    assert var_15 == "condo8type"
    var_16 = data_collection_.CollectionResult(
        sources_evaluated=var_13,
        sources_processed=var_10,
        sources_succeeded=var_13,
        sources_failed=var_14,
        total_extracted=var_11,
        duplicates_skipped=var_10,
        new_records_collected=1095.58,
        records_persisted=var_12,
        target_csv_path=var_13,
        collected_at=var_15,
    )
    assert isinstance(var_16, data_collection_.CollectionResult)
    assert var_16.sources_processed == []
    assert var_16.sources_failed == -609
    assert var_16.duplicates_skipped == []
    assert var_16.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_16.collected_at == "condo8type"
    assert var_16.source_statuses == []
    assert var_16.collected_records == []
    var_17 = "%Sk[i|1Md"
    assert var_17 == "%Sk[i|1Md"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_17,
        source_type=var_17,
        status=var_17,
        new_count=None,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_19 = data_collection_.fetch_raw_collected_data(
        manager=var_17, include_registered_csv_sources=[]
    )
    var_20 = 2787
    assert var_20 == 2787
    var_21 = -1828
    assert var_21 == -1828
    var_22 = -1597
    assert var_22 == -1597
    var_23 = 1729
    assert var_23 == 1729
    var_24 = lambda *args, **kwargs: 2753
    var_25 = data_collection_.CollectionResult(
        sources_evaluated=var_20,
        sources_processed=var_21,
        sources_succeeded=var_22,
        sources_failed=var_23,
        total_extracted=var_18,
        duplicates_skipped=var_22,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_20,
        target_csv_path=var_18,
        collected_at=var_24,
        source_statuses=var_23,
        collected_records=var_19,
    )
    assert isinstance(var_25, data_collection_.CollectionResult)
    assert var_25.sources_evaluated == 2787
    assert var_25.sources_processed == -1828
    assert var_25.sources_succeeded == -1597
    assert var_25.sources_failed == 1729
    assert var_25.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_25.duplicates_skipped == -1597
    assert var_25.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_25.records_persisted == 2787
    assert var_25.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_25.source_statuses == 1729
    assert var_25.collected_records == []
    data_collection_.extract_collected_property_prices(records=var_14)


@pytest.mark.xfail(strict=True)
def test_131():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = lambda *args, **kwargs: [728, -11.45]
    var_9 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_8)
    data_collection_.format_collection_report(result=var_9)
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
    var_13 = lambda *args, **kwargs: [728, -11.45]
    var_14 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_13)
    data_collection_.format_collection_report(result=var_14)
    var_16 = lambda *args, **kwargs: [728, -11.45]
    var_17 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_16)
    data_collection_.format_collection_report(result=var_17)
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
    assert var_19.html_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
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
    assert var_22.html_records == []
    var_22.handle_data(data=None)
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
    assert var_24.html_records == []
    var_25 = "V)"
    assert var_25 == "V)"
    var_24.handle_endtag(tag=var_25)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_29.html_records == []
    var_29.handle_data(data=None)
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
    assert var_31.html_records == []
    var_32 = "V)"
    assert var_32 == "V)"
    var_31.handle_endtag(tag=var_32)
    var_31.handle_endtag(tag=var_32)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_36 = data_collection_.run_automated_collection()
    data_collection_.format_collection_report(result=var_36)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_40 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_40, data_collection_._PropertyHtmlParser)
    assert var_40.convert_charrefs is True
    assert var_40.scripting is False
    assert var_40.rawdata == ""
    assert var_40.lasttag == "???"
    assert var_40.interesting == re.compile("[&<]")
    assert var_40.cdata_elem is None
    assert var_40.lineno == 1
    assert var_40.offset == 0
    assert var_40.json_ld_blocks == []
    assert var_40.html_records == []
    var_40.handle_data(data=None)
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
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    data_collection_.extract_collected_property_specifications()


@pytest.mark.xfail(strict=True)
def test_132():
    var_0 = lambda *args, **kwargs: [80, "4", False]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = object
    var_2 = 2
    assert var_2 == 2
    var_3 = -307
    assert var_3 == -307
    var_4 = -2957
    assert var_4 == -2957
    var_5 = 154.1
    assert var_5 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_6 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_5
    )
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_0,
        sources_succeeded=var_1,
        sources_failed=var_2,
        total_extracted=var_1,
        duplicates_skipped=var_2,
        new_records_collected=var_3,
        records_persisted=var_4,
        target_csv_path=var_3,
        collected_at="Source type (",
        collected_records=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_7.sources_failed == 2
    assert var_7.duplicates_skipped == 2
    assert var_7.new_records_collected == -307
    assert var_7.records_persisted == -2957
    assert var_7.target_csv_path == -307
    assert var_7.collected_at == "Source type ("
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = lambda *args, **kwargs: [728, -11.45]
    var_9 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_8)
    data_collection_.format_collection_report(result=var_9)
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
    var_12 = "%Sk[i|1Md"
    assert var_12 == "%Sk[i|1Md"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_12,
        source_type=var_12,
        status=var_12,
        new_count=None,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_12, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_17.html_records == []
    var_17.handle_data(data=None)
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
    assert var_19.html_records == []
    var_20 = "V)"
    assert var_20 == "V)"
    var_19.handle_endtag(tag=var_20)
    var_19.handle_endtag(tag=var_20)
    data_collection_.collect_from_csv_source(source=set())


@pytest.mark.xfail(strict=True)
def test_133():
    var_0 = lambda *args, **kwargs: [80, "4", False]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = object
    var_2 = 2
    assert var_2 == 2
    var_3 = -307
    assert var_3 == -307
    var_4 = -2957
    assert var_4 == -2957
    var_5 = 154.1
    assert var_5 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_6 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_5
    )
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_0,
        sources_succeeded=var_1,
        sources_failed=var_2,
        total_extracted=var_1,
        duplicates_skipped=var_2,
        new_records_collected=var_3,
        records_persisted=var_4,
        target_csv_path=var_3,
        collected_at="Source type (",
        collected_records=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_7.sources_failed == 2
    assert var_7.duplicates_skipped == 2
    assert var_7.new_records_collected == -307
    assert var_7.records_persisted == -2957
    assert var_7.target_csv_path == -307
    assert var_7.collected_at == "Source type ("
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_10.html_records == []
    var_10.handle_data(data=None)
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
    var_13 = "V)"
    assert var_13 == "V)"
    var_12.handle_endtag(tag=var_13)
    var_12.handle_endtag(tag=var_13)
    var_16 = "%Sk[i|1Md"
    assert var_16 == "%Sk[i|1Md"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_16,
        source_type=var_16,
        status=var_16,
        new_count=None,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_18 = "%Sk[i|1Md"
    assert var_18 == "%Sk[i|1Md"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=var_18,
        source_type=var_18,
        status=var_18,
        new_count=None,
    )
    assert var_19 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_20 = data_collection_.fetch_raw_collected_data(
        manager=var_18, include_registered_csv_sources=[]
    )
    var_21 = 2787
    assert var_21 == 2787
    var_22 = -1828
    assert var_22 == -1828
    var_23 = -1597
    assert var_23 == -1597
    var_24 = 1729
    assert var_24 == 1729
    var_25 = lambda *args, **kwargs: 2753
    var_26 = data_collection_.CollectionResult(
        sources_evaluated=var_21,
        sources_processed=var_22,
        sources_succeeded=var_23,
        sources_failed=var_24,
        total_extracted=var_19,
        duplicates_skipped=var_23,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_21,
        target_csv_path=var_19,
        collected_at=var_25,
        source_statuses=var_24,
        collected_records=var_20,
    )
    assert isinstance(var_26, data_collection_.CollectionResult)
    assert var_26.sources_evaluated == 2787
    assert var_26.sources_processed == -1828
    assert var_26.sources_succeeded == -1597
    assert var_26.sources_failed == 1729
    assert var_26.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_26.duplicates_skipped == -1597
    assert var_26.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_26.records_persisted == 2787
    assert var_26.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_26.source_statuses == 1729
    assert var_26.collected_records == []
    var_27 = lambda *args, **kwargs: [728, -11.45]
    var_28 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_27)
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
    assert var_30.html_records == []
    var_31 = True
    assert var_31 is True
    data_collection_.extract_collected_property_locations(persist=var_31)


@pytest.mark.xfail(strict=True)
def test_134():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    data_collection_.extract_collected_property_prices(target_csv_path=var_0)


@pytest.mark.xfail(strict=True)
def test_135():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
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
    var_5 = "%Sk[i|1Md"
    assert var_5 == "%Sk[i|1Md"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=var_5,
        source_type=var_5,
        status=var_5,
        new_count=None,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_9.handle_data(data=None)
    var_11 = lambda *args, **kwargs: [728, -11.45]
    var_12 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_11)
    data_collection_.format_collection_report(result=var_12)
    var_14 = lambda *args, **kwargs: [728, -11.45]
    var_15 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_14)
    data_collection_.format_collection_report(result=var_15)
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
    assert var_17.html_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_20.handle_data(data=None)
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
    assert var_22.html_records == []
    var_23 = "V)"
    assert var_23 == "V)"
    var_22.handle_endtag(tag=var_23)
    var_22.handle_endtag(tag=var_23)
    var_26 = "%Sk[i|1Md"
    assert var_26 == "%Sk[i|1Md"
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_26,
        source_name=var_26,
        source_type=var_26,
        status=var_26,
        new_count=None,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_26, include_registered_csv_sources=[]
    )
    data_collection_.get_reliable_sources(
        manager=b"\xc3\xb0\x14\xfd\xc0OR\xce\x03eY\x04\x98\x83Bhm\x84\xf7",
        min_reliability=var_4,
        source_type=var_9,
    )


@pytest.mark.xfail(strict=True)
def test_136():
    data_collection_.get_reliable_sources(source_type=())


@pytest.mark.xfail(strict=True)
def test_137():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_4.handle_data(data=None)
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
    var_7 = "V)"
    assert var_7 == "V)"
    var_6.handle_endtag(tag=var_7)
    var_6.handle_endtag(tag=var_7)
    var_10 = lambda *args, **kwargs: [728, -11.45]
    var_11 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_10)
    data_collection_.format_collection_report(result=var_11)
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
    assert var_14.html_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_16 = "%Sk[i|1Md"
    assert var_16 == "%Sk[i|1Md"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_16,
        source_type=var_16,
        status=var_16,
        new_count=None,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    data_collection_.fetch_raw_collected_data(
        manager=var_16, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_20 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_21 = data_collection_.run_automated_collection()
    var_22 = data_collection_.format_collection_report(result=var_21)
    var_23 = hash
    var_24 = -609
    assert var_24 == -609
    var_25 = "condo8type"
    assert var_25 == "condo8type"
    var_26 = data_collection_.CollectionResult(
        sources_evaluated=var_23,
        sources_processed=var_20,
        sources_succeeded=var_23,
        sources_failed=var_24,
        total_extracted=var_21,
        duplicates_skipped=var_20,
        new_records_collected=1095.58,
        records_persisted=var_22,
        target_csv_path=var_23,
        collected_at=var_25,
    )
    assert isinstance(var_26, data_collection_.CollectionResult)
    assert var_26.sources_processed == []
    assert var_26.sources_failed == -609
    assert var_26.duplicates_skipped == []
    assert var_26.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_26.collected_at == "condo8type"
    assert var_26.source_statuses == []
    assert var_26.collected_records == []
    var_21.__eq__(other=var_22)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_30.html_records == []
    var_30.handle_data(data=None)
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
    assert var_32.html_records == []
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
    var_34 = "V)"
    assert var_34 == "V)"
    var_33.handle_endtag(tag=var_34)
    data_collection_.run_automated_collection(
        source_type=var_34, deduplicate="r[7TA-i}'>$rLyxbt", fetch_fn=[]
    )


@pytest.mark.xfail(strict=True)
def test_138():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_2 = data_collection_.run_automated_collection()
    var_3 = data_collection_.format_collection_report(result=var_2)
    var_4 = hash
    var_5 = -609
    assert var_5 == -609
    var_6 = "condo8type"
    assert var_6 == "condo8type"
    var_7 = data_collection_.CollectionResult(
        sources_evaluated=var_4,
        sources_processed=var_1,
        sources_succeeded=var_4,
        sources_failed=var_5,
        total_extracted=var_2,
        duplicates_skipped=var_1,
        new_records_collected=1095.58,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_6,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_processed == []
    assert var_7.sources_failed == -609
    assert var_7.duplicates_skipped == []
    assert var_7.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_7.collected_at == "condo8type"
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_8 = "%Sk[i|1Md"
    assert var_8 == "%Sk[i|1Md"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=var_8,
        source_type=var_8,
        status=var_8,
        new_count=None,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_8, include_registered_csv_sources=[]
    )
    var_11 = lambda *args, **kwargs: [728, -11.45]
    var_12 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_11)
    data_collection_.format_collection_report(result=var_12)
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
    assert var_14.html_records == []
    data_collection_.run_automated_collection(source_type=var_12)


@pytest.mark.xfail(strict=True)
def test_139():
    data_collection_.extract_property_records(raw_payload=3)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_2 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_3 = data_collection_.run_automated_collection()
    var_4 = data_collection_.format_collection_report(result=var_3)
    var_5 = hash
    var_6 = -609
    assert var_6 == -609
    var_7 = "condo8type"
    assert var_7 == "condo8type"
    var_8 = data_collection_.CollectionResult(
        sources_evaluated=var_5,
        sources_processed=var_2,
        sources_succeeded=var_5,
        sources_failed=var_6,
        total_extracted=var_3,
        duplicates_skipped=var_2,
        new_records_collected=1095.58,
        records_persisted=var_4,
        target_csv_path=var_5,
        collected_at=var_7,
    )
    assert isinstance(var_8, data_collection_.CollectionResult)
    assert var_8.sources_processed == []
    assert var_8.sources_failed == -609
    assert var_8.duplicates_skipped == []
    assert var_8.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_8.collected_at == "condo8type"
    assert var_8.source_statuses == []
    assert var_8.collected_records == []
    var_3.__eq__(other=var_4)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_12.html_records == []
    var_12.handle_data(data=None)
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
    assert var_14.html_records == []
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_16 = "%Sk[i|1Md"
    assert var_16 == "%Sk[i|1Md"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_16,
        source_type=var_16,
        status=var_16,
        new_count=None,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_16, include_registered_csv_sources=[]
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
    assert var_19.html_records == []
    var_20 = "V)"
    assert var_20 == "V)"
    var_19.handle_endtag(tag=var_20)
    var_22 = lambda *args, **kwargs: [728, -11.45]
    var_23 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_22)
    data_collection_.format_collection_report(result=var_23)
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
    assert var_25.html_records == []
    var_26 = lambda *args, **kwargs: [728, -11.45]
    var_27 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_26)
    data_collection_.format_collection_report(result=var_27)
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
    assert var_29.html_records == []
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
    assert var_30.html_records == []
    var_31 = "%Sk[i|1Md"
    assert var_31 == "%Sk[i|1Md"
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_31,
        source_name=var_31,
        source_type=var_31,
        status=var_31,
        new_count=None,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    var_33 = data_collection_.fetch_raw_collected_data(
        manager=var_31, include_registered_csv_sources=[]
    )
    var_34 = 2787
    assert var_34 == 2787
    var_35 = -1828
    assert var_35 == -1828
    var_36 = -1597
    assert var_36 == -1597
    var_37 = 1729
    assert var_37 == 1729
    var_38 = lambda *args, **kwargs: 2753
    var_39 = data_collection_.CollectionResult(
        sources_evaluated=var_34,
        sources_processed=var_35,
        sources_succeeded=var_36,
        sources_failed=var_37,
        total_extracted=var_32,
        duplicates_skipped=var_36,
        new_records_collected={"\nError: ": False, "Removal cancelled.": 2215.16},
        records_persisted=var_34,
        target_csv_path=var_32,
        collected_at=var_38,
        source_statuses=var_37,
        collected_records=var_33,
    )
    assert isinstance(var_39, data_collection_.CollectionResult)
    assert var_39.sources_evaluated == 2787
    assert var_39.sources_processed == -1828
    assert var_39.sources_succeeded == -1597
    assert var_39.sources_failed == 1729
    assert var_39.total_extracted == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_39.duplicates_skipped == -1597
    assert var_39.new_records_collected == {
        "\nError: ": False,
        "Removal cancelled.": 2215.16,
    }
    assert var_39.records_persisted == 2787
    assert var_39.target_csv_path == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert var_39.source_statuses == 1729
    assert var_39.collected_records == []
    data_collection_.get_reliable_sources(manager=var_12)


@pytest.mark.xfail(strict=True)
def test_140():
    var_0 = "%Sk[i|1Md"
    assert var_0 == "%Sk[i|1Md"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=var_0,
        source_type=var_0,
        status=var_0,
        new_count=None,
    )
    assert var_1 == SourceCollectionStatus(
        source_id="%Sk[i|1Md",
        source_name="%Sk[i|1Md",
        source_type="%Sk[i|1Md",
        status="%Sk[i|1Md",
        extracted_count=0,
        new_count=None,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=[]
    )
    data_collection_.extract_property_records(raw_payload=3)
    var_4 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_5 = data_collection_.run_automated_collection()
    var_6 = data_collection_.format_collection_report(result=var_5)
    var_7 = hash
    var_8 = -609
    assert var_8 == -609
    var_9 = "condo8type"
    assert var_9 == "condo8type"
    var_10 = data_collection_.CollectionResult(
        sources_evaluated=var_7,
        sources_processed=var_4,
        sources_succeeded=var_7,
        sources_failed=var_8,
        total_extracted=var_5,
        duplicates_skipped=var_4,
        new_records_collected=1095.58,
        records_persisted=var_6,
        target_csv_path=var_7,
        collected_at=var_9,
    )
    assert isinstance(var_10, data_collection_.CollectionResult)
    assert var_10.sources_processed == []
    assert var_10.sources_failed == -609
    assert var_10.duplicates_skipped == []
    assert var_10.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_10.collected_at == "condo8type"
    assert var_10.source_statuses == []
    assert var_10.collected_records == []
    var_5.__eq__(other=var_6)
    var_12 = lambda *args, **kwargs: [728, -11.45]
    var_13 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_12)
    data_collection_.format_collection_report(result=var_13)
    data_collection_.extract_property_records(raw_payload=var_12)
    data_collection_.extract_collected_property_prices(records=var_1, source_csv_path=2)


@pytest.mark.xfail(strict=True)
def test_141():
    data_collection_.extract_property_records(raw_payload=3)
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
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    var_2.handle_data(data=None)
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.extract_property_records(raw_payload=3)
    var_6 = data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_7 = data_collection_.run_automated_collection()
    var_8 = data_collection_.format_collection_report(result=var_7)
    var_9 = hash
    var_10 = -609
    assert var_10 == -609
    var_11 = "condo8type"
    assert var_11 == "condo8type"
    var_12 = data_collection_.CollectionResult(
        sources_evaluated=var_9,
        sources_processed=var_6,
        sources_succeeded=var_9,
        sources_failed=var_10,
        total_extracted=var_7,
        duplicates_skipped=var_6,
        new_records_collected=1095.58,
        records_persisted=var_8,
        target_csv_path=var_9,
        collected_at=var_11,
    )
    assert isinstance(var_12, data_collection_.CollectionResult)
    assert var_12.sources_processed == []
    assert var_12.sources_failed == -609
    assert var_12.duplicates_skipped == []
    assert var_12.new_records_collected == pytest.approx(1095.58, abs=0.01, rel=0.01)
    assert var_12.collected_at == "condo8type"
    assert var_12.source_statuses == []
    assert var_12.collected_records == []
    var_7.__eq__(other=var_8)
    data_collection_.extract_collected_property_locations(
        include_component_columns=var_1
    )


@pytest.mark.xfail(strict=True)
def test_142():
    var_0 = lambda *args, **kwargs: [728, -11.45]
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_0)
    data_collection_.format_collection_report(result=var_1)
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
    var_5 = lambda *args, **kwargs: [728, -11.45]
    var_6 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_5)
    data_collection_.format_collection_report(result=var_6)
    data_collection_.extract_property_records(raw_payload=var_5)
    var_9 = lambda *args, **kwargs: [728, -11.45]
    var_10 = data_collection_.run_automated_collection(manager=None, fetch_fn=var_9)
    data_collection_.format_collection_report(result=var_10)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
    )
    var_13 = lambda *args, **kwargs: [80, "4", False]
    var_14 = object
    var_15 = 2
    assert var_15 == 2
    var_16 = -307
    assert var_16 == -307
    var_17 = -2957
    assert var_17 == -2957
    var_18 = 154.1
    assert var_18 == pytest.approx(154.1, abs=0.01, rel=0.01)
    var_19 = data_collection_.fetch_raw_collected_data(
        manager="http://:london", min_reliability=var_18
    )
    var_20 = data_collection_.CollectionResult(
        sources_evaluated=483.82,
        sources_processed=var_13,
        sources_succeeded=var_14,
        sources_failed=var_15,
        total_extracted=var_14,
        duplicates_skipped=var_15,
        new_records_collected=var_16,
        records_persisted=var_17,
        target_csv_path=var_16,
        collected_at="Source type (",
        collected_records=var_19,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_evaluated == pytest.approx(483.82, abs=0.01, rel=0.01)
    assert var_20.sources_failed == 2
    assert var_20.duplicates_skipped == 2
    assert var_20.new_records_collected == -307
    assert var_20.records_persisted == -2957
    assert var_20.target_csv_path == -307
    assert var_20.collected_at == "Source type ("
    assert var_20.source_statuses == []
    assert var_20.collected_records == []
    data_collection_.extract_property_records(raw_payload=3)
    data_collection_.collect_from_registered_sources(
        deduplicate={
            "Source name must be a non-empty string.": True,
            "4": True,
            ".tmp": 1361.78,
        }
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
    assert var_23.html_records == []
    var_23.handle_data(data=None)
    var_23.handle_starttag(tag={-3110.83, -4195.72, "~vFkBm%`(DJH"}, attrs=var_13)
