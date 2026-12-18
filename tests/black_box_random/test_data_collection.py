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
        x = 1797611915232086600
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
from src.data_collection import SourceCollectionStatus


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(1797611915232086600)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797611915232086600)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )


def test_1():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0


def test_2():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


def test_3():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)


def test_4():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = "city_EH_MOCK_COLLECT__none"
    assert var_5 == "city_EH_MOCK_COLLECT__none"
    var_6 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=var_5,
        source_type=var_2,
        status=var_6,
        duplicates_skipped=var_0,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_7.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_7.source_type == ([], 0)
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped is False
    assert var_7.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


def test_5():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    var_4 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_3
    )
    var_5 = data_collection_.deduplicate_property_records(new_records=var_4)
    var_7 = var_5[1]
    assert var_7 == 0
    var_8 = "city_EH_MOCK_COLLECT__none"
    assert var_8 == "city_EH_MOCK_COLLECT__none"
    var_9 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=var_8,
        source_type=var_5,
        status=var_9,
        duplicates_skipped=var_3,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_10.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_10.source_type == ([], 0)
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped is False
    assert var_10.error_message == ""
    var_11 = False
    assert var_11 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_11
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


def test_6():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = False
    assert var_2 is False
    var_3 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_2
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    var_7 = "@5>6a\t';Jtp*!4gh7w"
    assert var_7 == "@5>6a\t';Jtp*!4gh7w"
    var_8 = lambda *args, **kwargs: 10000
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_7,
        source_type=var_8,
        status=var_7,
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_id == (-2268.957765 + 243.358j)
    assert var_9.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_9.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.fetch_raw_collected_data(
        csv_path=var_3,
        manager=var_1,
        include_registered_csv_sources=var_0,
        min_reliability="is_active must be a boolean.6postal_code6addressRegion",
    )


def test_7():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
    var_6 = False
    assert var_6 is False
    var_7 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_6
    )
    var_8 = data_collection_.deduplicate_property_records(new_records=var_7)
    var_9 = var_8[0]
    var_10 = var_8[1]
    assert var_10 == 0
    var_11 = "city_EH_MOCK_COLLECT__none"
    assert var_11 == "city_EH_MOCK_COLLECT__none"
    var_12 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=var_11,
        source_type=var_8,
        status=var_12,
        duplicates_skipped=var_6,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_13.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_13.source_type == ([], 0)
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped is False
    assert var_13.error_message == ""
    var_14 = "@5>6a\t';Jtp*!4gh7w"
    assert var_14 == "@5>6a\t';Jtp*!4gh7w"
    var_15 = lambda *args, **kwargs: 10000
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_14,
        source_type=var_15,
        status=var_14,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_id == (-2268.957765 + 243.358j)
    assert var_16.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped == 0
    assert var_16.error_message == ""
    var_17 = ""
    assert var_17 == ""
    var_18 = data_collection_.CollectionResult(
        sources_evaluated=var_10,
        sources_processed=var_7,
        sources_succeeded=var_1,
        sources_failed=set(),
        total_extracted=var_9,
        duplicates_skipped="7g?",
        new_records_collected=var_10,
        records_persisted=var_10,
        target_csv_path="^[Â£$â‚¬]\\s*",
        collected_at=var_17,
        source_statuses=-4102.37,
    )
    assert isinstance(var_18, data_collection_.CollectionResult)
    assert var_18.sources_evaluated == 0
    assert var_18.sources_processed == []
    assert var_18.sources_failed == set()
    assert var_18.total_extracted == []
    assert var_18.duplicates_skipped == "7g?"
    assert var_18.new_records_collected == 0
    assert var_18.records_persisted == 0
    assert var_18.target_csv_path == "^[Â£$â‚¬]\\s*"
    assert var_18.collected_at == ""
    assert var_18.source_statuses == pytest.approx(-4102.37, abs=0.01, rel=0.01)
    assert var_18.collected_records == []


def test_8():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = False
    assert var_5 is False
    var_6 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_5
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    var_10 = "city_EH_MOCK_COLLECT__none"
    assert var_10 == "city_EH_MOCK_COLLECT__none"
    var_11 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_10,
        source_type=var_7,
        status=var_11,
        duplicates_skipped=var_5,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_12.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_12.source_type == ([], 0)
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped is False
    assert var_12.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_13 = False
    assert var_13 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_13
    )
    var_15 = "@5>6a\t';Jtp*!4gh7w"
    assert var_15 == "@5>6a\t';Jtp*!4gh7w"
    var_16 = lambda *args, **kwargs: 10000
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_15,
        source_type=var_16,
        status=var_15,
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_id == (-2268.957765 + 243.358j)
    assert var_17.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_17.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_17.extracted_count == 0
    assert var_17.new_count == 0
    assert var_17.duplicates_skipped == 0
    assert var_17.error_message == ""
    var_18 = ""
    assert var_18 == ""
    var_19 = data_collection_.format_collection_report
    var_20 = "\nEditing '"
    assert var_20 == "\nEditing '"
    var_21 = "eO"
    assert var_21 == "eO"
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_18, source_name=var_19, source_type=var_20, status=var_21
    )
    assert isinstance(var_22, data_collection_.SourceCollectionStatus)
    assert var_22.source_id == ""
    assert var_22.source_type == "\nEditing '"
    assert var_22.status == "eO"
    assert var_22.extracted_count == 0
    assert var_22.new_count == 0
    assert var_22.duplicates_skipped == 0
    assert var_22.error_message == ""
    var_22.__eq__(other=var_19)
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_20, source_name=var_15, source_type=var_15, status=var_21
    )
    assert var_24 == SourceCollectionStatus(
        source_id="\nEditing '",
        source_name="@5>6a\t';Jtp*!4gh7w",
        source_type="@5>6a\t';Jtp*!4gh7w",
        status="eO",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )


def test_9():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = "city_EH_MOCK_COLLECT__none"
    assert var_5 == "city_EH_MOCK_COLLECT__none"
    var_6 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=var_5,
        source_type=var_2,
        status=var_6,
        duplicates_skipped=var_0,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_7.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_7.source_type == ([], 0)
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped is False
    assert var_7.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = False
    assert var_8 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_8
    )
    var_10 = False
    assert var_10 is False
    var_11 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_10
    )
    var_12 = data_collection_.deduplicate_property_records(new_records=var_11)
    var_14 = var_12[1]
    assert var_14 == 0
    var_15 = ""
    assert var_15 == ""
    var_16 = data_collection_.format_collection_report
    var_17 = "\nEditing '"
    assert var_17 == "\nEditing '"
    var_18 = "eO"
    assert var_18 == "eO"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_15, source_name=var_16, source_type=var_17, status=var_18
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_id == ""
    assert var_19.source_type == "\nEditing '"
    assert var_19.status == "eO"
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped == 0
    assert var_19.error_message == ""
    var_19.__eq__(other=var_16)
    var_21 = "@5>6a\t';Jtp*!4gh7w"
    assert var_21 == "@5>6a\t';Jtp*!4gh7w"
    var_22 = lambda *args, **kwargs: 10000
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_21,
        source_type=var_22,
        status=var_21,
    )
    assert isinstance(var_23, data_collection_.SourceCollectionStatus)
    assert var_23.source_id == (-2268.957765 + 243.358j)
    assert var_23.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_23.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_23.extracted_count == 0
    assert var_23.new_count == 0
    assert var_23.duplicates_skipped == 0
    assert var_23.error_message == ""
    data_collection_.extract_property_records(raw_payload=var_8)


def test_10():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []


def test_11():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = var_4.__eq__(other=var_1)
    var_6 = -1195
    assert var_6 == -1195
    var_7 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=set(),
        total_extracted=var_4,
        duplicates_skipped=var_1,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_6,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_0,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == "@a}KM2P.Ps"
    assert var_7.sources_processed == -1195
    assert var_7.sources_failed == set()
    assert isinstance(var_7.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_7.new_records_collected == (1234 + 3420.55j)
    assert var_7.records_persisted == -1195
    assert var_7.target_csv_path == (-491.949 - 546.2088j)
    assert var_7.collected_at == ""
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_7.__eq__(other=[])


def test_12():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = ""
    assert var_5 == ""
    var_6 = data_collection_.format_collection_report
    var_7 = "\nEditing '"
    assert var_7 == "\nEditing '"
    var_8 = "eO"
    assert var_8 == "eO"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_5, source_name=var_6, source_type=var_7, status=var_8
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_id == ""
    assert var_9.source_type == "\nEditing '"
    assert var_9.status == "eO"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_10 = var_9.__eq__(other=var_6)
    var_11 = False
    assert var_11 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_11
    )
    var_13 = False
    assert var_13 is False
    var_14 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_13
    )
    var_15 = data_collection_.deduplicate_property_records(new_records=var_14)
    var_17 = var_15[1]
    assert var_17 == 0
    var_18 = "city_EH_MOCK_COLLECT__none"
    assert var_18 == "city_EH_MOCK_COLLECT__none"
    var_19 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=var_18,
        source_type=var_15,
        status=var_19,
        duplicates_skipped=var_13,
    )
    assert isinstance(var_20, data_collection_.SourceCollectionStatus)
    assert var_20.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_20.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_20.source_type == ([], 0)
    assert var_20.extracted_count == 0
    assert var_20.new_count == 0
    assert var_20.duplicates_skipped is False
    assert var_20.error_message == ""
    var_21 = data_collection_.SourceCollectionStatus(
        source_id={-1746.08}, source_name=None, source_type=var_2, status=var_10
    )
    assert var_21 == SourceCollectionStatus(
        source_id={-1746.08},
        source_name=None,
        source_type=([], 0),
        status=NotImplemented,
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )


def test_13():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    var_4 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_3
    )
    var_5 = data_collection_.deduplicate_property_records(new_records=var_4)
    var_7 = var_5[1]
    assert var_7 == 0
    var_8 = False
    assert var_8 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_8
    )
    var_10 = "@5>6a\t';Jtp*!4gh7w"
    assert var_10 == "@5>6a\t';Jtp*!4gh7w"
    var_11 = lambda *args, **kwargs: 10000
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_10,
        source_type=var_11,
        status=var_10,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == (-2268.957765 + 243.358j)
    assert var_12.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""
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
    var_14 = 850
    assert var_14 == 850
    var_15 = -2439
    assert var_15 == -2439
    var_16 = data_collection_.CollectionResult(
        sources_evaluated=var_14,
        sources_processed=var_7,
        sources_succeeded=var_11,
        sources_failed=None,
        total_extracted=b"\x89\x0e\xc2\x91\x81\x1a\xa6P%\xe6\xc9\xa1",
        duplicates_skipped=var_15,
        new_records_collected={
            " must be a valid http:// or https:// URL for source_type '": 1122,
            "api": "[MYyVd+P)N\\ \na9fA\x0cs",
        },
        records_persisted=var_2,
        target_csv_path=(),
        collected_at=var_11,
    )
    assert isinstance(var_16, data_collection_.CollectionResult)
    assert var_16.sources_evaluated == 850
    assert var_16.sources_processed == 0
    assert var_16.sources_failed is None
    assert var_16.total_extracted == b"\x89\x0e\xc2\x91\x81\x1a\xa6P%\xe6\xc9\xa1"
    assert var_16.duplicates_skipped == -2439
    assert var_16.new_records_collected == {
        " must be a valid http:// or https:// URL for source_type '": 1122,
        "api": "[MYyVd+P)N\\ \na9fA\x0cs",
    }
    assert isinstance(var_16.records_persisted, data_collection_.SourceCollectionStatus)
    assert var_16.target_csv_path == ()
    assert var_16.source_statuses == []
    assert var_16.collected_records == []


def test_14():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.generate_mock_collected_properties()


def test_15():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = var_4.__eq__(other=var_1)
    var_6 = -1195
    assert var_6 == -1195
    var_7 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=set(),
        total_extracted=var_4,
        duplicates_skipped=var_1,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_6,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_0,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == "@a}KM2P.Ps"
    assert var_7.sources_processed == -1195
    assert var_7.sources_failed == set()
    assert isinstance(var_7.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_7.new_records_collected == (1234 + 3420.55j)
    assert var_7.records_persisted == -1195
    assert var_7.target_csv_path == (-491.949 - 546.2088j)
    assert var_7.collected_at == ""
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_7.__eq__(other=[])
    var_9 = False
    assert var_9 is False
    var_10 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_9
    )
    var_11 = data_collection_.deduplicate_property_records(new_records=var_10)
    var_13 = var_11[1]
    assert var_13 == 0
    var_14 = "city_EH_MOCK_COLLECT__none"
    assert var_14 == "city_EH_MOCK_COLLECT__none"
    var_15 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_14,
        source_type=var_11,
        status=var_15,
        duplicates_skipped=var_9,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_16.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_16.source_type == ([], 0)
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped is False
    assert var_16.error_message == ""
    data_collection_.get_reliable_sources()


def test_16():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_4 = "@5>6a\t';Jtp*!4gh7w"
    assert var_4 == "@5>6a\t';Jtp*!4gh7w"
    var_5 = lambda *args, **kwargs: 10000
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_4,
        source_type=var_5,
        status=var_4,
    )
    assert isinstance(var_6, data_collection_.SourceCollectionStatus)
    assert var_6.source_id == (-2268.957765 + 243.358j)
    assert var_6.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_6.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_6.extracted_count == 0
    assert var_6.new_count == 0
    assert var_6.duplicates_skipped == 0
    assert var_6.error_message == ""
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
    var_8 = "@5>6a\t';Jtp*!4gh7w"
    assert var_8 == "@5>6a\t';Jtp*!4gh7w"
    var_9 = lambda *args, **kwargs: 10000
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_8,
        source_type=var_9,
        status=var_8,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == (-2268.957765 + 243.358j)
    assert var_10.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    var_7.handle_data(data=var_7)


def test_17():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = "@5>6a\t';Jtp*!4gh7w"
    assert var_5 == "@5>6a\t';Jtp*!4gh7w"
    var_6 = lambda *args, **kwargs: 10000
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_5,
        source_type=var_6,
        status=var_5,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == (-2268.957765 + 243.358j)
    assert var_7.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = data_collection_.generate_mock_collected_properties()
    var_9 = False
    assert var_9 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_9
    )
    var_11 = False
    assert var_11 is False
    var_12 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_11
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    var_16 = "city_EH_MOCK_COLLECT__none"
    assert var_16 == "city_EH_MOCK_COLLECT__none"
    var_17 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_16,
        source_type=var_13,
        status=var_17,
        duplicates_skipped=var_11,
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_18.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_18.source_type == ([], 0)
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped is False
    assert var_18.error_message == ""
    var_19 = "@5>6a\t';Jtp*!4gh7w"
    assert var_19 == "@5>6a\t';Jtp*!4gh7w"
    var_20 = lambda *args, **kwargs: 10000
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_19,
        source_type=var_20,
        status=var_19,
    )
    assert isinstance(var_21, data_collection_.SourceCollectionStatus)
    assert var_21.source_id == (-2268.957765 + 243.358j)
    assert var_21.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_21.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_21.extracted_count == 0
    assert var_21.new_count == 0
    assert var_21.duplicates_skipped == 0
    assert var_21.error_message == ""
    var_22 = ""
    assert var_22 == ""
    var_23 = data_collection_.format_collection_report
    var_24 = "\nEditing '"
    assert var_24 == "\nEditing '"
    var_25 = "eO"
    assert var_25 == "eO"
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=var_22, source_name=var_23, source_type=var_24, status=var_25
    )
    assert isinstance(var_26, data_collection_.SourceCollectionStatus)
    assert var_26.source_id == ""
    assert var_26.source_type == "\nEditing '"
    assert var_26.status == "eO"
    assert var_26.extracted_count == 0
    assert var_26.new_count == 0
    assert var_26.duplicates_skipped == 0
    assert var_26.error_message == ""
    var_26.__eq__(other=var_23)
    var_28 = "@5>6a\t';Jtp*!4gh7w"
    assert var_28 == "@5>6a\t';Jtp*!4gh7w"
    var_29 = lambda *args, **kwargs: 10000
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_28,
        source_type=var_29,
        status=var_28,
    )
    assert isinstance(var_30, data_collection_.SourceCollectionStatus)
    assert var_30.source_id == (-2268.957765 + 243.358j)
    assert var_30.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_30.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_30.extracted_count == 0
    assert var_30.new_count == 0
    assert var_30.duplicates_skipped == 0
    assert var_30.error_message == ""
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
    var_32 = ""
    assert var_32 == ""
    var_33 = data_collection_.format_collection_report
    var_34 = "\nEditing '"
    assert var_34 == "\nEditing '"
    var_35 = "eO"
    assert var_35 == "eO"
    var_36 = data_collection_.SourceCollectionStatus(
        source_id=var_32, source_name=var_33, source_type=var_34, status=var_35
    )
    assert isinstance(var_36, data_collection_.SourceCollectionStatus)
    assert var_36.source_id == ""
    assert var_36.source_type == "\nEditing '"
    assert var_36.status == "eO"
    assert var_36.extracted_count == 0
    assert var_36.new_count == 0
    assert var_36.duplicates_skipped == 0
    assert var_36.error_message == ""
    var_37 = var_36.__eq__(other=var_33)
    var_38 = -1195
    assert var_38 == -1195
    var_39 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_38,
        sources_succeeded=var_37,
        sources_failed=set(),
        total_extracted=var_36,
        duplicates_skipped=var_33,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_38,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_32,
    )
    assert isinstance(var_39, data_collection_.CollectionResult)
    assert var_39.sources_evaluated == "@a}KM2P.Ps"
    assert var_39.sources_processed == -1195
    assert var_39.sources_failed == set()
    assert isinstance(var_39.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_39.new_records_collected == (1234 + 3420.55j)
    assert var_39.records_persisted == -1195
    assert var_39.target_csv_path == (-491.949 - 546.2088j)
    assert var_39.collected_at == ""
    assert var_39.source_statuses == []
    assert var_39.collected_records == []
    var_39.__eq__(other=[])
    var_41 = data_collection_.deduplicate_property_records(new_records=var_8)
    var_43 = var_41[1]
    assert var_43 == 2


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


def test_19():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
    var_6 = "@5>6a\t';Jtp*!4gh7w"
    assert var_6 == "@5>6a\t';Jtp*!4gh7w"
    var_7 = lambda *args, **kwargs: 10000
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_6,
        source_type=var_7,
        status=var_6,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_id == (-2268.957765 + 243.358j)
    assert var_8.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_10 = "@5>6a\t';Jtp*!4gh7w"
    assert var_10 == "@5>6a\t';Jtp*!4gh7w"
    var_11 = lambda *args, **kwargs: 10000
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_10,
        source_type=var_11,
        status=var_10,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == (-2268.957765 + 243.358j)
    assert var_12.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""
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
    var_14 = ""
    assert var_14 == ""
    var_15 = data_collection_.format_collection_report
    var_16 = "\nEditing '"
    assert var_16 == "\nEditing '"
    var_17 = "eO"
    assert var_17 == "eO"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_14, source_name=var_15, source_type=var_16, status=var_17
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_id == ""
    assert var_18.source_type == "\nEditing '"
    assert var_18.status == "eO"
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped == 0
    assert var_18.error_message == ""
    var_19 = var_18.__eq__(other=var_15)
    var_20 = -1195
    assert var_20 == -1195
    var_21 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_20,
        sources_succeeded=var_19,
        sources_failed=set(),
        total_extracted=var_18,
        duplicates_skipped=var_15,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_20,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_14,
    )
    assert isinstance(var_21, data_collection_.CollectionResult)
    assert var_21.sources_evaluated == "@a}KM2P.Ps"
    assert var_21.sources_processed == -1195
    assert var_21.sources_failed == set()
    assert isinstance(var_21.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_21.new_records_collected == (1234 + 3420.55j)
    assert var_21.records_persisted == -1195
    assert var_21.target_csv_path == (-491.949 - 546.2088j)
    assert var_21.collected_at == ""
    assert var_21.source_statuses == []
    assert var_21.collected_records == []
    var_21.__eq__(other=[])
    var_23 = "@5>6a\t';Jtp*!4gh7w"
    assert var_23 == "@5>6a\t';Jtp*!4gh7w"
    var_24 = lambda *args, **kwargs: 10000
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_23,
        source_type=var_24,
        status=var_23,
    )
    assert isinstance(var_25, data_collection_.SourceCollectionStatus)
    assert var_25.source_id == (-2268.957765 + 243.358j)
    assert var_25.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_25.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_25.extracted_count == 0
    assert var_25.new_count == 0
    assert var_25.duplicates_skipped == 0
    assert var_25.error_message == ""
    var_26 = False
    assert var_26 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_26
    )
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
    var_29 = False
    assert var_29 is False
    var_30 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_29
    )
    var_31 = data_collection_.deduplicate_property_records(new_records=var_30)
    var_33 = var_31[1]
    assert var_33 == 0
    var_34 = False
    assert var_34 is False
    var_35 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_34
    )
    var_36 = data_collection_.deduplicate_property_records(new_records=var_35)
    var_38 = var_36[1]
    assert var_38 == 0
    var_39 = "city_EH_MOCK_COLLECT__none"
    assert var_39 == "city_EH_MOCK_COLLECT__none"
    var_40 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_41 = data_collection_.SourceCollectionStatus(
        source_id=var_39,
        source_name=var_39,
        source_type=var_36,
        status=var_40,
        duplicates_skipped=var_34,
    )
    assert isinstance(var_41, data_collection_.SourceCollectionStatus)
    assert var_41.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_41.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_41.source_type == ([], 0)
    assert var_41.extracted_count == 0
    assert var_41.new_count == 0
    assert var_41.duplicates_skipped is False
    assert var_41.error_message == ""
    data_collection_.extract_property_records(raw_payload=True)


def test_20():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_3 = var_2[0]
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = "@5>6a\t';Jtp*!4gh7w"
    assert var_5 == "@5>6a\t';Jtp*!4gh7w"
    var_6 = lambda *args, **kwargs: 10000
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_5,
        source_type=var_6,
        status=var_5,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == (-2268.957765 + 243.358j)
    assert var_7.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_9 = "@5>6a\t';Jtp*!4gh7w"
    assert var_9 == "@5>6a\t';Jtp*!4gh7w"
    var_10 = lambda *args, **kwargs: 10000
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_9,
        source_type=var_10,
        status=var_9,
    )
    assert isinstance(var_11, data_collection_.SourceCollectionStatus)
    assert var_11.source_id == (-2268.957765 + 243.358j)
    assert var_11.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_11.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_11.extracted_count == 0
    assert var_11.new_count == 0
    assert var_11.duplicates_skipped == 0
    assert var_11.error_message == ""
    var_12 = -988
    assert var_12 == -988
    var_13 = 2502
    assert var_13 == 2502
    var_14 = -1922
    assert var_14 == -1922
    var_15 = 463
    assert var_15 == 463
    var_16 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_10,
        sources_succeeded=var_13,
        sources_failed=var_14,
        total_extracted=(),
        duplicates_skipped=complex(-862.25, 2574.958),
        new_records_collected=var_13,
        records_persisted=var_15,
        target_csv_path=b"\xc8-\xa2\x8bQ\xba\x90p\x94<\xdf\xa7\xa9G\xe2",
        collected_at=var_9,
        source_statuses=var_1,
        collected_records=var_3,
    )
    assert isinstance(var_16, data_collection_.CollectionResult)
    assert var_16.sources_evaluated == -988
    assert var_16.sources_succeeded == 2502
    assert var_16.sources_failed == -1922
    assert var_16.total_extracted == ()
    assert var_16.duplicates_skipped == (-862.25 + 2574.958j)
    assert var_16.new_records_collected == 2502
    assert var_16.records_persisted == 463
    assert var_16.target_csv_path == b"\xc8-\xa2\x8bQ\xba\x90p\x94<\xdf\xa7\xa9G\xe2"
    assert var_16.collected_at == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.source_statuses == []
    assert var_16.collected_records == []
    data_collection_.format_collection_report(result=var_16)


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
    var_1 = "@5>6a\t';Jtp*!4gh7w"
    assert var_1 == "@5>6a\t';Jtp*!4gh7w"
    var_2 = lambda *args, **kwargs: 10000
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_1,
        source_type=var_2,
        status=var_1,
    )
    assert isinstance(var_3, data_collection_.SourceCollectionStatus)
    assert var_3.source_id == (-2268.957765 + 243.358j)
    assert var_3.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_3.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_3.extracted_count == 0
    assert var_3.new_count == 0
    assert var_3.duplicates_skipped == 0
    assert var_3.error_message == ""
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
    assert var_4.html_records == []
    var_5 = False
    assert var_5 is False
    var_6 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_5
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    var_10 = "city_EH_MOCK_COLLECT__none"
    assert var_10 == "city_EH_MOCK_COLLECT__none"
    var_11 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=var_10,
        source_type=var_7,
        status=var_11,
        duplicates_skipped=var_5,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_12.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_12.source_type == ([], 0)
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped is False
    assert var_12.error_message == ""
    var_13 = "@5>6a\t';Jtp*!4gh7w"
    assert var_13 == "@5>6a\t';Jtp*!4gh7w"
    var_14 = lambda *args, **kwargs: 10000
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_13,
        source_type=var_14,
        status=var_13,
    )
    assert isinstance(var_15, data_collection_.SourceCollectionStatus)
    assert var_15.source_id == (-2268.957765 + 243.358j)
    assert var_15.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_15.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_15.extracted_count == 0
    assert var_15.new_count == 0
    assert var_15.duplicates_skipped == 0
    assert var_15.error_message == ""
    var_16 = ""
    assert var_16 == ""
    var_17 = data_collection_.format_collection_report
    var_18 = "\nEditing '"
    assert var_18 == "\nEditing '"
    var_19 = "eO"
    assert var_19 == "eO"
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_16, source_name=var_17, source_type=var_18, status=var_19
    )
    assert isinstance(var_20, data_collection_.SourceCollectionStatus)
    assert var_20.source_id == ""
    assert var_20.source_type == "\nEditing '"
    assert var_20.status == "eO"
    assert var_20.extracted_count == 0
    assert var_20.new_count == 0
    assert var_20.duplicates_skipped == 0
    assert var_20.error_message == ""
    var_20.__eq__(other=var_17)
    var_22 = -765
    assert var_22 == -765
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=complex(-1820.74841, 1542.0),
        source_name=var_17,
        source_type=var_17,
        status=2,
        extracted_count=var_22,
        duplicates_skipped=var_9,
    )
    assert isinstance(var_23, data_collection_.SourceCollectionStatus)
    assert var_23.source_id == (-1820.74841 + 1542j)
    assert var_23.status == 2
    assert var_23.extracted_count == -765
    assert var_23.new_count == 0
    assert var_23.duplicates_skipped == 0
    assert var_23.error_message == ""


def test_22():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    var_4 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_3
    )
    var_5 = data_collection_.deduplicate_property_records(new_records=var_4)
    var_7 = var_5[1]
    assert var_7 == 0
    var_8 = "@5>6a\t';Jtp*!4gh7w"
    assert var_8 == "@5>6a\t';Jtp*!4gh7w"
    var_9 = lambda *args, **kwargs: 10000
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_8,
        source_type=var_9,
        status=var_8,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == (-2268.957765 + 243.358j)
    assert var_10.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    data_collection_.generate_mock_collected_properties()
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
    var_13 = "@5>6a\t';Jtp*!4gh7w"
    assert var_13 == "@5>6a\t';Jtp*!4gh7w"
    var_14 = lambda *args, **kwargs: 10000
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_13,
        source_type=var_14,
        status=var_13,
    )
    assert isinstance(var_15, data_collection_.SourceCollectionStatus)
    assert var_15.source_id == (-2268.957765 + 243.358j)
    assert var_15.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_15.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_15.extracted_count == 0
    assert var_15.new_count == 0
    assert var_15.duplicates_skipped == 0
    assert var_15.error_message == ""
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
    var_17 = ""
    assert var_17 == ""
    var_18 = data_collection_.format_collection_report
    var_19 = "\nEditing '"
    assert var_19 == "\nEditing '"
    var_20 = "eO"
    assert var_20 == "eO"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_17, source_name=var_18, source_type=var_19, status=var_20
    )
    assert isinstance(var_21, data_collection_.SourceCollectionStatus)
    assert var_21.source_id == ""
    assert var_21.source_type == "\nEditing '"
    assert var_21.status == "eO"
    assert var_21.extracted_count == 0
    assert var_21.new_count == 0
    assert var_21.duplicates_skipped == 0
    assert var_21.error_message == ""
    var_22 = var_21.__eq__(other=var_18)
    var_23 = -1195
    assert var_23 == -1195
    var_24 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_23,
        sources_succeeded=var_22,
        sources_failed=set(),
        total_extracted=var_21,
        duplicates_skipped=var_18,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_23,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_17,
    )
    assert isinstance(var_24, data_collection_.CollectionResult)
    assert var_24.sources_evaluated == "@a}KM2P.Ps"
    assert var_24.sources_processed == -1195
    assert var_24.sources_failed == set()
    assert isinstance(var_24.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_24.new_records_collected == (1234 + 3420.55j)
    assert var_24.records_persisted == -1195
    assert var_24.target_csv_path == (-491.949 - 546.2088j)
    assert var_24.collected_at == ""
    assert var_24.source_statuses == []
    assert var_24.collected_records == []
    var_24.__eq__(other=[])
    var_26 = False
    assert var_26 is False
    var_27 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_26
    )
    var_28 = data_collection_.deduplicate_property_records(new_records=var_27)
    var_30 = var_28[1]
    assert var_30 == 0
    var_31 = "city_EH_MOCK_COLLECT__none"
    assert var_31 == "city_EH_MOCK_COLLECT__none"
    var_32 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_33 = data_collection_.SourceCollectionStatus(
        source_id=var_31,
        source_name=var_31,
        source_type=var_28,
        status=var_32,
        duplicates_skipped=var_26,
    )
    assert isinstance(var_33, data_collection_.SourceCollectionStatus)
    assert var_33.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_33.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_33.source_type == ([], 0)
    assert var_33.extracted_count == 0
    assert var_33.new_count == 0
    assert var_33.duplicates_skipped is False
    assert var_33.error_message == ""
    var_34 = ""
    assert var_34 == ""
    var_35 = data_collection_.format_collection_report
    var_36 = "\nEditing '"
    assert var_36 == "\nEditing '"
    var_37 = "eO"
    assert var_37 == "eO"
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=var_34, source_name=var_35, source_type=var_36, status=var_37
    )
    assert isinstance(var_38, data_collection_.SourceCollectionStatus)
    assert var_38.source_id == ""
    assert var_38.source_type == "\nEditing '"
    assert var_38.status == "eO"
    assert var_38.extracted_count == 0
    assert var_38.new_count == 0
    assert var_38.duplicates_skipped == 0
    assert var_38.error_message == ""
    var_38.__eq__(other=var_35)
    var_40 = 2820
    assert var_40 == 2820
    var_41 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_12,
        sources_succeeded=var_14,
        sources_failed=var_40,
        total_extracted=[1000.0, 3528.54, 10.0],
        duplicates_skipped=var_24,
        new_records_collected=var_30,
        records_persisted=var_18,
        target_csv_path=var_31,
        collected_at=var_34,
        source_statuses=var_4,
    )
    assert isinstance(var_41, data_collection_.CollectionResult)
    assert var_41.sources_evaluated is False
    assert isinstance(var_41.sources_processed, data_collection_._PropertyHtmlParser)
    assert var_41.sources_failed == 2820
    assert var_41.total_extracted == [1000.0, 3528.54, 10.0]
    assert isinstance(var_41.duplicates_skipped, data_collection_.CollectionResult)
    assert var_41.new_records_collected == 0
    assert var_41.target_csv_path == "city_EH_MOCK_COLLECT__none"
    assert var_41.collected_at == ""
    assert var_41.source_statuses == []
    assert var_41.collected_records == []


def test_23():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = var_4.__eq__(other=var_1)
    var_6 = -1195
    assert var_6 == -1195
    var_7 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=set(),
        total_extracted=var_4,
        duplicates_skipped=var_1,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_6,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_0,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == "@a}KM2P.Ps"
    assert var_7.sources_processed == -1195
    assert var_7.sources_failed == set()
    assert isinstance(var_7.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_7.new_records_collected == (1234 + 3420.55j)
    assert var_7.records_persisted == -1195
    assert var_7.target_csv_path == (-491.949 - 546.2088j)
    assert var_7.collected_at == ""
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_7.__eq__(other=[])
    var_9 = False
    assert var_9 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_9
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
    var_12 = "@5>6a\t';Jtp*!4gh7w"
    assert var_12 == "@5>6a\t';Jtp*!4gh7w"
    var_13 = lambda *args, **kwargs: 10000
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_12,
        source_type=var_13,
        status=var_12,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert var_14.source_id == (-2268.957765 + 243.358j)
    assert var_14.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_14.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    assert var_14.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_16 = ""
    assert var_16 == ""
    var_17 = data_collection_.format_collection_report
    var_18 = "\nEditing '"
    assert var_18 == "\nEditing '"
    var_19 = "eO"
    assert var_19 == "eO"
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_16, source_name=var_17, source_type=var_18, status=var_19
    )
    assert isinstance(var_20, data_collection_.SourceCollectionStatus)
    assert var_20.source_id == ""
    assert var_20.source_type == "\nEditing '"
    assert var_20.status == "eO"
    assert var_20.extracted_count == 0
    assert var_20.new_count == 0
    assert var_20.duplicates_skipped == 0
    assert var_20.error_message == ""
    var_20.__eq__(other=var_17)
    var_22 = False
    assert var_22 is False
    var_23 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_22
    )
    var_24 = data_collection_.deduplicate_property_records(new_records=var_23)
    var_26 = var_24[1]
    assert var_26 == 0
    var_27 = data_collection_.deduplicate_property_records(new_records=var_16)
    var_29 = var_27[1]
    assert var_29 == 0


def test_24():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = var_4.__eq__(other=var_1)
    var_6 = -1195
    assert var_6 == -1195
    var_7 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=set(),
        total_extracted=var_4,
        duplicates_skipped=var_1,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_6,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_0,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == "@a}KM2P.Ps"
    assert var_7.sources_processed == -1195
    assert var_7.sources_failed == set()
    assert isinstance(var_7.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_7.new_records_collected == (1234 + 3420.55j)
    assert var_7.records_persisted == -1195
    assert var_7.target_csv_path == (-491.949 - 546.2088j)
    assert var_7.collected_at == ""
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_7.__eq__(other=[])
    var_9 = False
    assert var_9 is False
    var_10 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_9
    )
    var_11 = data_collection_.deduplicate_property_records(new_records=var_10)
    var_13 = var_11[1]
    assert var_13 == 0
    var_14 = "city_EH_MOCK_COLLECT__none"
    assert var_14 == "city_EH_MOCK_COLLECT__none"
    var_15 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_14,
        source_type=var_11,
        status=var_15,
        duplicates_skipped=var_9,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_16.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_16.source_type == ([], 0)
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped is False
    assert var_16.error_message == ""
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
    var_16.__eq__(
        other={
            ")6Target CSV path for collected properties (default: 6townhouse6k",
            -5005,
            1009,
        }
    )


def test_25():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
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
    var_4.__eq__(other=complex(3789.7071, 479.52))


def test_26():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = ""
    assert var_3 == ""
    var_4 = data_collection_.format_collection_report
    var_5 = "\nEditing '"
    assert var_5 == "\nEditing '"
    var_6 = "eO"
    assert var_6 == "eO"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_3, source_name=var_4, source_type=var_5, status=var_6
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == ""
    assert var_7.source_type == "\nEditing '"
    assert var_7.status == "eO"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    var_7.__eq__(other=var_4)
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
    var_7.__eq__(other=complex(3789.7071, 479.52))
    var_11 = False
    assert var_11 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_11
    )
    var_13 = False
    assert var_13 is False
    var_14 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_13
    )
    var_15 = data_collection_.deduplicate_property_records(new_records=var_14)
    var_17 = var_15[1]
    assert var_17 == 0
    var_18 = "city_EH_MOCK_COLLECT__none"
    assert var_18 == "city_EH_MOCK_COLLECT__none"
    var_19 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=var_18,
        source_type=var_15,
        status=var_19,
        duplicates_skipped=var_13,
    )
    assert isinstance(var_20, data_collection_.SourceCollectionStatus)
    assert var_20.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_20.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_20.source_type == ([], 0)
    assert var_20.extracted_count == 0
    assert var_20.new_count == 0
    assert var_20.duplicates_skipped is False
    assert var_20.error_message == ""
    var_21 = ""
    assert var_21 == ""
    var_22 = data_collection_.format_collection_report
    var_23 = "\nEditing '"
    assert var_23 == "\nEditing '"
    var_24 = "eO"
    assert var_24 == "eO"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_21, source_name=var_22, source_type=var_23, status=var_24
    )
    assert isinstance(var_25, data_collection_.SourceCollectionStatus)
    assert var_25.source_id == ""
    assert var_25.source_type == "\nEditing '"
    assert var_25.status == "eO"
    assert var_25.extracted_count == 0
    assert var_25.new_count == 0
    assert var_25.duplicates_skipped == 0
    assert var_25.error_message == ""
    var_25.__eq__(other=var_22)
    var_27 = "@5>6a\t';Jtp*!4gh7w"
    assert var_27 == "@5>6a\t';Jtp*!4gh7w"
    var_28 = lambda *args, **kwargs: 10000
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_27,
        source_type=var_28,
        status=var_27,
    )
    assert isinstance(var_29, data_collection_.SourceCollectionStatus)
    assert var_29.source_id == (-2268.957765 + 243.358j)
    assert var_29.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_29.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_29.extracted_count == 0
    assert var_29.new_count == 0
    assert var_29.duplicates_skipped == 0
    assert var_29.error_message == ""
    data_collection_.generate_mock_collected_properties()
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
    var_31.handle_data(data=var_6)


def test_27():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []
    var_4 = "!>"
    assert var_4 == "!>"
    var_3.handle_data(data=var_4)


def test_28():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = ""
    assert var_3 == ""
    var_4 = data_collection_.format_collection_report
    var_5 = "\nEditing '"
    assert var_5 == "\nEditing '"
    var_6 = "eO"
    assert var_6 == "eO"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_3, source_name=var_4, source_type=var_5, status=var_6
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == ""
    assert var_7.source_type == "\nEditing '"
    assert var_7.status == "eO"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    var_7.__eq__(other=var_4)
    var_9 = ""
    assert var_9 == ""
    var_10 = data_collection_.format_collection_report
    var_11 = "\nEditing '"
    assert var_11 == "\nEditing '"
    var_12 = "eO"
    assert var_12 == "eO"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_9, source_name=var_10, source_type=var_11, status=var_12
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_id == ""
    assert var_13.source_type == "\nEditing '"
    assert var_13.status == "eO"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    assert var_13.error_message == ""
    var_14 = var_13.__eq__(other=var_10)
    var_15 = -1195
    assert var_15 == -1195
    var_16 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_15,
        sources_succeeded=var_14,
        sources_failed=set(),
        total_extracted=var_13,
        duplicates_skipped=var_10,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_15,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_9,
    )
    assert isinstance(var_16, data_collection_.CollectionResult)
    assert var_16.sources_evaluated == "@a}KM2P.Ps"
    assert var_16.sources_processed == -1195
    assert var_16.sources_failed == set()
    assert isinstance(var_16.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_16.new_records_collected == (1234 + 3420.55j)
    assert var_16.records_persisted == -1195
    assert var_16.target_csv_path == (-491.949 - 546.2088j)
    assert var_16.collected_at == ""
    assert var_16.source_statuses == []
    assert var_16.collected_records == []
    var_16.__eq__(other=[])
    var_18 = False
    assert var_18 is False
    var_19 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_18
    )
    var_20 = data_collection_.deduplicate_property_records(new_records=var_19)
    var_22 = var_20[1]
    assert var_22 == 0
    var_23 = False
    assert var_23 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_23
    )
    var_25 = False
    assert var_25 is False
    var_26 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_25
    )
    var_27 = data_collection_.deduplicate_property_records(new_records=var_26)
    var_29 = var_27[1]
    assert var_29 == 0
    var_30 = "city_EH_MOCK_COLLECT__none"
    assert var_30 == "city_EH_MOCK_COLLECT__none"
    var_31 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_30,
        source_name=var_30,
        source_type=var_27,
        status=var_31,
        duplicates_skipped=var_25,
    )
    assert isinstance(var_32, data_collection_.SourceCollectionStatus)
    assert var_32.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_32.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_32.source_type == ([], 0)
    assert var_32.extracted_count == 0
    assert var_32.new_count == 0
    assert var_32.duplicates_skipped is False
    assert var_32.error_message == ""
    var_33 = "@5>6a\t';Jtp*!4gh7w"
    assert var_33 == "@5>6a\t';Jtp*!4gh7w"
    var_34 = lambda *args, **kwargs: 10000
    var_35 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_33,
        source_type=var_34,
        status=var_33,
    )
    assert isinstance(var_35, data_collection_.SourceCollectionStatus)
    assert var_35.source_id == (-2268.957765 + 243.358j)
    assert var_35.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_35.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_35.extracted_count == 0
    assert var_35.new_count == 0
    assert var_35.duplicates_skipped == 0
    assert var_35.error_message == ""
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
    var_37 = "!>"
    assert var_37 == "!>"
    var_36.handle_data(data=var_37)
    var_39 = ""
    assert var_39 == ""
    var_40 = data_collection_.format_collection_report
    var_41 = "\nEditing '"
    assert var_41 == "\nEditing '"
    var_42 = "eO"
    assert var_42 == "eO"
    var_43 = data_collection_.SourceCollectionStatus(
        source_id=var_39, source_name=var_40, source_type=var_41, status=var_42
    )
    assert isinstance(var_43, data_collection_.SourceCollectionStatus)
    assert var_43.source_id == ""
    assert var_43.source_type == "\nEditing '"
    assert var_43.status == "eO"
    assert var_43.extracted_count == 0
    assert var_43.new_count == 0
    assert var_43.duplicates_skipped == 0
    assert var_43.error_message == ""
    var_43.__eq__(other=var_40)
    var_45 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_45, data_collection_._PropertyHtmlParser)
    assert var_45.convert_charrefs is True
    assert var_45.scripting is False
    assert var_45.rawdata == ""
    assert var_45.lasttag == "???"
    assert var_45.interesting == re.compile("[&<]")
    assert var_45.cdata_elem is None
    assert var_45.lineno == 1
    assert var_45.offset == 0
    assert var_45.json_ld_blocks == []
    assert var_45.html_records == []
    var_43.__eq__(other=complex(3789.7071, 479.52))
    var_47 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_47, data_collection_._PropertyHtmlParser)
    assert var_47.convert_charrefs is True
    assert var_47.scripting is False
    assert var_47.rawdata == ""
    assert var_47.lasttag == "???"
    assert var_47.interesting == re.compile("[&<]")
    assert var_47.cdata_elem is None
    assert var_47.lineno == 1
    assert var_47.offset == 0
    assert var_47.json_ld_blocks == []
    assert var_47.html_records == []


def test_29():
    var_0 = data_collection_.get_reliable_sources
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_0)


def test_30():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    data_collection_.run_automated_collection(
        manager=None, deduplicate=var_3, fetch_fn=var_2
    )


def test_31():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []
    var_4 = "!>"
    assert var_4 == "!>"
    var_3.handle_data(data=var_4)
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
    var_7 = False
    assert var_7 is False
    data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=var_7
    )


def test_32():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    data_collection_.run_automated_collection(
        manager=None, deduplicate=var_3, fetch_fn=var_2
    )
    var_5 = ""
    assert var_5 == ""
    var_6 = data_collection_.format_collection_report
    var_7 = "\nEditing '"
    assert var_7 == "\nEditing '"
    var_8 = "eO"
    assert var_8 == "eO"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_5, source_name=var_6, source_type=var_7, status=var_8
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_id == ""
    assert var_9.source_type == "\nEditing '"
    assert var_9.status == "eO"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
    var_9.__eq__(other=var_6)
    var_11 = "@5>6a\t';Jtp*!4gh7w"
    assert var_11 == "@5>6a\t';Jtp*!4gh7w"
    var_12 = lambda *args, **kwargs: 10000
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_11,
        source_type=var_12,
        status=var_11,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_id == (-2268.957765 + 243.358j)
    assert var_13.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    assert var_13.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_15 = "@5>6a\t';Jtp*!4gh7w"
    assert var_15 == "@5>6a\t';Jtp*!4gh7w"
    var_16 = lambda *args, **kwargs: 10000
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_15,
        source_type=var_16,
        status=var_15,
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_id == (-2268.957765 + 243.358j)
    assert var_17.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_17.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_17.extracted_count == 0
    assert var_17.new_count == 0
    assert var_17.duplicates_skipped == 0
    assert var_17.error_message == ""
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
    var_19 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_19)
    data_collection_.run_automated_collection(deduplicate=var_3)


def test_33():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = "city_EH_MOCK_COLLECT__none"
    assert var_5 == "city_EH_MOCK_COLLECT__none"
    var_6 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=var_5,
        source_type=var_2,
        status=var_6,
        duplicates_skipped=var_0,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_7.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_7.source_type == ([], 0)
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped is False
    assert var_7.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = ""
    assert var_8 == ""
    var_9 = data_collection_.format_collection_report
    var_10 = "\nEditing '"
    assert var_10 == "\nEditing '"
    var_11 = "eO"
    assert var_11 == "eO"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_8, source_name=var_9, source_type=var_10, status=var_11
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == ""
    assert var_12.source_type == "\nEditing '"
    assert var_12.status == "eO"
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""
    var_13 = var_12.__eq__(other=var_9)
    var_14 = -1195
    assert var_14 == -1195
    var_15 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_14,
        sources_succeeded=var_13,
        sources_failed=set(),
        total_extracted=var_12,
        duplicates_skipped=var_9,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_14,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_8,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_evaluated == "@a}KM2P.Ps"
    assert var_15.sources_processed == -1195
    assert var_15.sources_failed == set()
    assert isinstance(var_15.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_15.new_records_collected == (1234 + 3420.55j)
    assert var_15.records_persisted == -1195
    assert var_15.target_csv_path == (-491.949 - 546.2088j)
    assert var_15.collected_at == ""
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_15.__eq__(other=[])
    var_17 = "@5>6a\t';Jtp*!4gh7w"
    assert var_17 == "@5>6a\t';Jtp*!4gh7w"
    var_18 = lambda *args, **kwargs: 10000
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_17,
        source_type=var_18,
        status=var_17,
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_id == (-2268.957765 + 243.358j)
    assert var_19.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_19.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped == 0
    assert var_19.error_message == ""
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
    var_21 = "!>"
    assert var_21 == "!>"
    var_20.handle_data(data=var_21)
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
    var_24 = False
    assert var_24 is False
    data_collection_.fetch_raw_collected_data(
        manager=var_17, include_registered_csv_sources=var_24
    )
    var_26 = False
    assert var_26 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_26
    )
    var_28 = ""
    assert var_28 == ""
    var_29 = data_collection_.format_collection_report
    var_30 = "\nEditing '"
    assert var_30 == "\nEditing '"
    var_31 = "eO"
    assert var_31 == "eO"
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_28, source_name=var_29, source_type=var_30, status=var_31
    )
    assert isinstance(var_32, data_collection_.SourceCollectionStatus)
    assert var_32.source_id == ""
    assert var_32.source_type == "\nEditing '"
    assert var_32.status == "eO"
    assert var_32.extracted_count == 0
    assert var_32.new_count == 0
    assert var_32.duplicates_skipped == 0
    assert var_32.error_message == ""
    var_32.__eq__(other=var_29)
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
    var_32.__eq__(other=complex(3789.7071, 479.52))
    var_36 = "@5>6a\t';Jtp*!4gh7w"
    assert var_36 == "@5>6a\t';Jtp*!4gh7w"
    var_37 = lambda *args, **kwargs: 10000
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_36,
        source_type=var_37,
        status=var_36,
    )
    assert isinstance(var_38, data_collection_.SourceCollectionStatus)
    assert var_38.source_id == (-2268.957765 + 243.358j)
    assert var_38.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_38.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_38.extracted_count == 0
    assert var_38.new_count == 0
    assert var_38.duplicates_skipped == 0
    assert var_38.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_40 = ""
    assert var_40 == ""
    var_41 = data_collection_.format_collection_report
    var_42 = "\nEditing '"
    assert var_42 == "\nEditing '"
    var_43 = "eO"
    assert var_43 == "eO"
    var_44 = data_collection_.SourceCollectionStatus(
        source_id=var_40, source_name=var_41, source_type=var_42, status=var_43
    )
    assert isinstance(var_44, data_collection_.SourceCollectionStatus)
    assert var_44.source_id == ""
    assert var_44.source_type == "\nEditing '"
    assert var_44.status == "eO"
    assert var_44.extracted_count == 0
    assert var_44.new_count == 0
    assert var_44.duplicates_skipped == 0
    assert var_44.error_message == ""
    var_44.__eq__(other=var_41)
    var_46 = "@5>6a\t';Jtp*!4gh7w"
    assert var_46 == "@5>6a\t';Jtp*!4gh7w"
    var_47 = lambda *args, **kwargs: 10000
    var_48 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_46,
        source_type=var_47,
        status=var_46,
    )
    assert isinstance(var_48, data_collection_.SourceCollectionStatus)
    assert var_48.source_id == (-2268.957765 + 243.358j)
    assert var_48.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_48.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_48.extracted_count == 0
    assert var_48.new_count == 0
    assert var_48.duplicates_skipped == 0
    assert var_48.error_message == ""
    var_49 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_49, data_collection_._PropertyHtmlParser)
    assert var_49.convert_charrefs is True
    assert var_49.scripting is False
    assert var_49.rawdata == ""
    assert var_49.lasttag == "???"
    assert var_49.interesting == re.compile("[&<]")
    assert var_49.cdata_elem is None
    assert var_49.lineno == 1
    assert var_49.offset == 0
    assert var_49.json_ld_blocks == []
    assert var_49.html_records == []
    var_15.__eq__(other=var_29)


def test_34():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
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
    var_4.__eq__(other=complex(3789.7071, 479.52))
    var_8 = ""
    assert var_8 == ""
    var_9 = data_collection_.format_collection_report
    var_10 = "\nEditing '"
    assert var_10 == "\nEditing '"
    var_11 = "eO"
    assert var_11 == "eO"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_8, source_name=var_9, source_type=var_10, status=var_11
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == ""
    assert var_12.source_type == "\nEditing '"
    assert var_12.status == "eO"
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""
    var_13 = var_12.__eq__(other=var_9)
    var_14 = -1195
    assert var_14 == -1195
    var_15 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_14,
        sources_succeeded=var_13,
        sources_failed=set(),
        total_extracted=var_12,
        duplicates_skipped=var_9,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_14,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_8,
    )
    assert isinstance(var_15, data_collection_.CollectionResult)
    assert var_15.sources_evaluated == "@a}KM2P.Ps"
    assert var_15.sources_processed == -1195
    assert var_15.sources_failed == set()
    assert isinstance(var_15.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_15.new_records_collected == (1234 + 3420.55j)
    assert var_15.records_persisted == -1195
    assert var_15.target_csv_path == (-491.949 - 546.2088j)
    assert var_15.collected_at == ""
    assert var_15.source_statuses == []
    assert var_15.collected_records == []
    var_15.__eq__(other=[])
    var_17 = "@5>6a\t';Jtp*!4gh7w"
    assert var_17 == "@5>6a\t';Jtp*!4gh7w"
    var_18 = lambda *args, **kwargs: 10000
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_17,
        source_type=var_18,
        status=var_17,
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_id == (-2268.957765 + 243.358j)
    assert var_19.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_19.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped == 0
    assert var_19.error_message == ""
    var_20 = "@5>6a\t';Jtp*!4gh7w"
    assert var_20 == "@5>6a\t';Jtp*!4gh7w"
    var_21 = lambda *args, **kwargs: 10000
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_20,
        source_type=var_21,
        status=var_20,
    )
    assert isinstance(var_22, data_collection_.SourceCollectionStatus)
    assert var_22.source_id == (-2268.957765 + 243.358j)
    assert var_22.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_22.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_22.extracted_count == 0
    assert var_22.new_count == 0
    assert var_22.duplicates_skipped == 0
    assert var_22.error_message == ""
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
    var_24 = "!>"
    assert var_24 == "!>"
    var_23.handle_data(data=var_24)
    var_26 = "@5>6a\t';Jtp*!4gh7w"
    assert var_26 == "@5>6a\t';Jtp*!4gh7w"
    var_27 = lambda *args, **kwargs: 10000
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_26,
        source_type=var_27,
        status=var_26,
    )
    assert isinstance(var_28, data_collection_.SourceCollectionStatus)
    assert var_28.source_id == (-2268.957765 + 243.358j)
    assert var_28.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_28.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_28.extracted_count == 0
    assert var_28.new_count == 0
    assert var_28.duplicates_skipped == 0
    assert var_28.error_message == ""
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
    var_30 = "!>"
    assert var_30 == "!>"
    var_29.handle_data(data=var_30)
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
    var_33 = False
    assert var_33 is False
    data_collection_.fetch_raw_collected_data(
        manager=var_26, include_registered_csv_sources=var_33
    )
    var_35 = False
    assert var_35 is False
    var_36 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_35
    )
    var_37 = data_collection_.deduplicate_property_records(new_records=var_36)
    var_38 = var_37[0]
    var_39 = var_37[1]
    assert var_39 == 0
    var_40 = "city_EH_MOCK_COLLECT__none"
    assert var_40 == "city_EH_MOCK_COLLECT__none"
    var_41 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_42 = data_collection_.SourceCollectionStatus(
        source_id=var_40,
        source_name=var_40,
        source_type=var_37,
        status=var_41,
        duplicates_skipped=var_35,
    )
    assert isinstance(var_42, data_collection_.SourceCollectionStatus)
    assert var_42.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_42.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_42.source_type == ([], 0)
    assert var_42.extracted_count == 0
    assert var_42.new_count == 0
    assert var_42.duplicates_skipped is False
    assert var_42.error_message == ""
    var_43 = data_collection_.deduplicate_property_records(
        new_records=var_38, ignored_urls=var_36
    )
    var_45 = var_43[1]
    assert var_45 == 0


def test_35():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = var_4.__eq__(other=var_1)
    var_6 = -1195
    assert var_6 == -1195
    var_7 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=set(),
        total_extracted=var_4,
        duplicates_skipped=var_1,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_6,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_0,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == "@a}KM2P.Ps"
    assert var_7.sources_processed == -1195
    assert var_7.sources_failed == set()
    assert isinstance(var_7.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_7.new_records_collected == (1234 + 3420.55j)
    assert var_7.records_persisted == -1195
    assert var_7.target_csv_path == (-491.949 - 546.2088j)
    assert var_7.collected_at == ""
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_7.__eq__(other=[])
    var_9 = "@5>6a\t';Jtp*!4gh7w"
    assert var_9 == "@5>6a\t';Jtp*!4gh7w"
    var_10 = lambda *args, **kwargs: 10000
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_9,
        source_type=var_10,
        status=var_9,
    )
    assert isinstance(var_11, data_collection_.SourceCollectionStatus)
    assert var_11.source_id == (-2268.957765 + 243.358j)
    assert var_11.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_11.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_11.extracted_count == 0
    assert var_11.new_count == 0
    assert var_11.duplicates_skipped == 0
    assert var_11.error_message == ""
    var_12 = "@5>6a\t';Jtp*!4gh7w"
    assert var_12 == "@5>6a\t';Jtp*!4gh7w"
    var_13 = lambda *args, **kwargs: 10000
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_12,
        source_type=var_13,
        status=var_12,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert var_14.source_id == (-2268.957765 + 243.358j)
    assert var_14.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_14.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    assert var_14.error_message == ""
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
    var_16 = "@5>6a\t';Jtp*!4gh7w"
    assert var_16 == "@5>6a\t';Jtp*!4gh7w"
    var_17 = lambda *args, **kwargs: 10000
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_16,
        source_type=var_17,
        status=var_16,
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_id == (-2268.957765 + 243.358j)
    assert var_18.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_18.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped == 0
    assert var_18.error_message == ""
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
    var_20 = "!>"
    assert var_20 == "!>"
    var_19.handle_data(data=var_20)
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
    var_23 = False
    assert var_23 is False
    data_collection_.fetch_raw_collected_data(
        manager=var_16, include_registered_csv_sources=var_23
    )
    var_25 = ""
    assert var_25 == ""
    var_26 = data_collection_.format_collection_report
    var_27 = "\nEditing '"
    assert var_27 == "\nEditing '"
    var_28 = "eO"
    assert var_28 == "eO"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_25, source_name=var_26, source_type=var_27, status=var_28
    )
    assert isinstance(var_29, data_collection_.SourceCollectionStatus)
    assert var_29.source_id == ""
    assert var_29.source_type == "\nEditing '"
    assert var_29.status == "eO"
    assert var_29.extracted_count == 0
    assert var_29.new_count == 0
    assert var_29.duplicates_skipped == 0
    assert var_29.error_message == ""
    var_29.__eq__(other=var_26)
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
    var_29.__eq__(other=complex(3789.7071, 479.52))
    var_33 = False
    assert var_33 is False
    var_34 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_33
    )
    var_35 = data_collection_.deduplicate_property_records(new_records=var_34)
    var_37 = var_35[1]
    assert var_37 == 0
    var_38 = "city_EH_MOCK_COLLECT__none"
    assert var_38 == "city_EH_MOCK_COLLECT__none"
    var_39 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=var_38,
        source_name=var_38,
        source_type=var_35,
        status=var_39,
        duplicates_skipped=var_33,
    )
    assert isinstance(var_40, data_collection_.SourceCollectionStatus)
    assert var_40.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_40.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_40.source_type == ([], 0)
    assert var_40.extracted_count == 0
    assert var_40.new_count == 0
    assert var_40.duplicates_skipped is False
    assert var_40.error_message == ""
    var_41 = ""
    assert var_41 == ""
    var_42 = data_collection_.format_collection_report
    var_43 = "\nEditing '"
    assert var_43 == "\nEditing '"
    var_44 = "eO"
    assert var_44 == "eO"
    var_45 = data_collection_.SourceCollectionStatus(
        source_id=var_41, source_name=var_42, source_type=var_43, status=var_44
    )
    assert isinstance(var_45, data_collection_.SourceCollectionStatus)
    assert var_45.source_id == ""
    assert var_45.source_type == "\nEditing '"
    assert var_45.status == "eO"
    assert var_45.extracted_count == 0
    assert var_45.new_count == 0
    assert var_45.duplicates_skipped == 0
    assert var_45.error_message == ""
    var_45.__eq__(other=var_42)
    var_47 = "@5>6a\t';Jtp*!4gh7w"
    assert var_47 == "@5>6a\t';Jtp*!4gh7w"
    var_48 = lambda *args, **kwargs: 10000
    var_49 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_47,
        source_type=var_48,
        status=var_47,
    )
    assert isinstance(var_49, data_collection_.SourceCollectionStatus)
    assert var_49.source_id == (-2268.957765 + 243.358j)
    assert var_49.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_49.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_49.extracted_count == 0
    assert var_49.new_count == 0
    assert var_49.duplicates_skipped == 0
    assert var_49.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_51 = False
    assert var_51 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_51
    )
    var_53 = "@5>6a\t';Jtp*!4gh7w"
    assert var_53 == "@5>6a\t';Jtp*!4gh7w"
    var_54 = lambda *args, **kwargs: 10000
    var_55 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_53,
        source_type=var_54,
        status=var_53,
    )
    assert isinstance(var_55, data_collection_.SourceCollectionStatus)
    assert var_55.source_id == (-2268.957765 + 243.358j)
    assert var_55.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_55.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_55.extracted_count == 0
    assert var_55.new_count == 0
    assert var_55.duplicates_skipped == 0
    assert var_55.error_message == ""
    var_56 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_56, data_collection_._PropertyHtmlParser)
    assert var_56.convert_charrefs is True
    assert var_56.scripting is False
    assert var_56.rawdata == ""
    assert var_56.lasttag == "???"
    assert var_56.interesting == re.compile("[&<]")
    assert var_56.cdata_elem is None
    assert var_56.lineno == 1
    assert var_56.offset == 0
    assert var_56.json_ld_blocks == []
    assert var_56.html_records == []
    var_57 = "!>"
    assert var_57 == "!>"
    var_56.handle_data(data=var_57)
    var_59 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_59, data_collection_._PropertyHtmlParser)
    assert var_59.convert_charrefs is True
    assert var_59.scripting is False
    assert var_59.rawdata == ""
    assert var_59.lasttag == "???"
    assert var_59.interesting == re.compile("[&<]")
    assert var_59.cdata_elem is None
    assert var_59.lineno == 1
    assert var_59.offset == 0
    assert var_59.json_ld_blocks == []
    assert var_59.html_records == []


def test_36():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []
    var_4 = False
    assert var_4 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_4
    )
    var_6 = "@5>6a\t';Jtp*!4gh7w"
    assert var_6 == "@5>6a\t';Jtp*!4gh7w"
    var_7 = lambda *args, **kwargs: 10000
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_6,
        source_type=var_7,
        status=var_6,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_id == (-2268.957765 + 243.358j)
    assert var_8.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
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
    var_10 = "!>"
    assert var_10 == "!>"
    var_9.handle_data(data=var_10)
    var_12 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_12)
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
    var_15 = ""
    assert var_15 == ""
    var_16 = data_collection_.format_collection_report
    var_17 = "\nEditing '"
    assert var_17 == "\nEditing '"
    var_18 = "eO"
    assert var_18 == "eO"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_15, source_name=var_16, source_type=var_17, status=var_18
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_id == ""
    assert var_19.source_type == "\nEditing '"
    assert var_19.status == "eO"
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped == 0
    assert var_19.error_message == ""
    var_19.__eq__(other=var_16)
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
    var_19.__eq__(other=complex(3789.7071, 479.52))
    var_23 = False
    assert var_23 is False
    var_24 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_23
    )
    var_25 = data_collection_.deduplicate_property_records(new_records=var_24)
    var_27 = var_25[1]
    assert var_27 == 0
    var_28 = "city_EH_MOCK_COLLECT__none"
    assert var_28 == "city_EH_MOCK_COLLECT__none"
    var_29 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name=var_28,
        source_type=var_25,
        status=var_29,
        duplicates_skipped=var_23,
    )
    assert isinstance(var_30, data_collection_.SourceCollectionStatus)
    assert var_30.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_30.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_30.source_type == ([], 0)
    assert var_30.extracted_count == 0
    assert var_30.new_count == 0
    assert var_30.duplicates_skipped is False
    assert var_30.error_message == ""
    var_31 = False
    assert var_31 is False
    var_32 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_31
    )
    var_33 = data_collection_.deduplicate_property_records(new_records=var_32)
    var_35 = var_33[1]
    assert var_35 == 0
    var_36 = "@5>6a\t';Jtp*!4gh7w"
    assert var_36 == "@5>6a\t';Jtp*!4gh7w"
    var_37 = lambda *args, **kwargs: 10000
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_36,
        source_type=var_37,
        status=var_36,
    )
    assert isinstance(var_38, data_collection_.SourceCollectionStatus)
    assert var_38.source_id == (-2268.957765 + 243.358j)
    assert var_38.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_38.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_38.extracted_count == 0
    assert var_38.new_count == 0
    assert var_38.duplicates_skipped == 0
    assert var_38.error_message == ""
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
    var_40 = "!>"
    assert var_40 == "!>"
    var_39.handle_data(data=var_40)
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
    var_43 = False
    assert var_43 is False
    var_44 = data_collection_.fetch_raw_collected_data(
        manager=var_36, include_registered_csv_sources=var_43
    )
    var_45 = data_collection_.deduplicate_property_records(new_records=var_44)
    var_47 = var_45[1]
    assert var_47 == 0


def test_37():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []
    var_4 = "!>"
    assert var_4 == "!>"
    var_3.handle_data(data=var_4)
    var_6 = "@5>6a\t';Jtp*!4gh7w"
    assert var_6 == "@5>6a\t';Jtp*!4gh7w"
    var_7 = lambda *args, **kwargs: 10000
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_6,
        source_type=var_7,
        status=var_6,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_id == (-2268.957765 + 243.358j)
    assert var_8.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_10 = "@5>6a\t';Jtp*!4gh7w"
    assert var_10 == "@5>6a\t';Jtp*!4gh7w"
    var_11 = lambda *args, **kwargs: 10000
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_10,
        source_type=var_11,
        status=var_10,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == (-2268.957765 + 243.358j)
    assert var_12.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""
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
    var_14 = "@5>6a\t';Jtp*!4gh7w"
    assert var_14 == "@5>6a\t';Jtp*!4gh7w"
    var_15 = lambda *args, **kwargs: 10000
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_14,
        source_type=var_15,
        status=var_14,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_id == (-2268.957765 + 243.358j)
    assert var_16.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped == 0
    assert var_16.error_message == ""
    var_17 = ""
    assert var_17 == ""
    var_18 = data_collection_.format_collection_report
    var_19 = "\nEditing '"
    assert var_19 == "\nEditing '"
    var_20 = "eO"
    assert var_20 == "eO"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_17, source_name=var_18, source_type=var_19, status=var_20
    )
    assert isinstance(var_21, data_collection_.SourceCollectionStatus)
    assert var_21.source_id == ""
    assert var_21.source_type == "\nEditing '"
    assert var_21.status == "eO"
    assert var_21.extracted_count == 0
    assert var_21.new_count == 0
    assert var_21.duplicates_skipped == 0
    assert var_21.error_message == ""
    var_21.__eq__(other=var_18)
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
    var_21.__eq__(other=complex(3789.7071, 479.52))
    var_25 = ""
    assert var_25 == ""
    var_26 = data_collection_.format_collection_report
    var_27 = "\nEditing '"
    assert var_27 == "\nEditing '"
    var_28 = "eO"
    assert var_28 == "eO"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_25, source_name=var_26, source_type=var_27, status=var_28
    )
    assert isinstance(var_29, data_collection_.SourceCollectionStatus)
    assert var_29.source_id == ""
    assert var_29.source_type == "\nEditing '"
    assert var_29.status == "eO"
    assert var_29.extracted_count == 0
    assert var_29.new_count == 0
    assert var_29.duplicates_skipped == 0
    assert var_29.error_message == ""
    var_30 = var_29.__eq__(other=var_26)
    var_31 = -1195
    assert var_31 == -1195
    var_32 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_31,
        sources_succeeded=var_30,
        sources_failed=set(),
        total_extracted=var_29,
        duplicates_skipped=var_26,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_31,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_25,
    )
    assert isinstance(var_32, data_collection_.CollectionResult)
    assert var_32.sources_evaluated == "@a}KM2P.Ps"
    assert var_32.sources_processed == -1195
    assert var_32.sources_failed == set()
    assert isinstance(var_32.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_32.new_records_collected == (1234 + 3420.55j)
    assert var_32.records_persisted == -1195
    assert var_32.target_csv_path == (-491.949 - 546.2088j)
    assert var_32.collected_at == ""
    assert var_32.source_statuses == []
    assert var_32.collected_records == []
    var_32.__eq__(other=[])
    var_34 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_34)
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
    var_37 = "k`vfe_itw;~A/bR'"
    assert var_37 == "k`vfe_itw;~A/bR'"
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=var_34, source_name=True, source_type=-1, status=var_37
    )
    assert isinstance(var_38, data_collection_.SourceCollectionStatus)
    assert var_38.source_name is True
    assert var_38.source_type == -1
    assert var_38.status == "k`vfe_itw;~A/bR'"
    assert var_38.extracted_count == 0
    assert var_38.new_count == 0
    assert var_38.duplicates_skipped == 0
    assert var_38.error_message == ""


def test_38():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    data_collection_.run_automated_collection(
        manager=None, deduplicate=var_3, fetch_fn=var_2
    )
    var_5 = "@5>6a\t';Jtp*!4gh7w"
    assert var_5 == "@5>6a\t';Jtp*!4gh7w"
    var_6 = lambda *args, **kwargs: 10000
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_5,
        source_type=var_6,
        status=var_5,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == (-2268.957765 + 243.358j)
    assert var_7.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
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
    var_9 = "!>"
    assert var_9 == "!>"
    var_8.handle_data(data=var_9)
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
    var_12 = False
    assert var_12 is False
    data_collection_.fetch_raw_collected_data(
        manager=var_5, include_registered_csv_sources=var_12
    )
    var_14 = ""
    assert var_14 == ""
    var_15 = data_collection_.format_collection_report
    var_16 = "\nEditing '"
    assert var_16 == "\nEditing '"
    var_17 = "eO"
    assert var_17 == "eO"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_14, source_name=var_15, source_type=var_16, status=var_17
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_id == ""
    assert var_18.source_type == "\nEditing '"
    assert var_18.status == "eO"
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped == 0
    assert var_18.error_message == ""
    var_19 = var_18.__eq__(other=var_15)
    var_20 = -1195
    assert var_20 == -1195
    var_21 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_20,
        sources_succeeded=var_19,
        sources_failed=set(),
        total_extracted=var_18,
        duplicates_skipped=var_15,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_20,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_14,
    )
    assert isinstance(var_21, data_collection_.CollectionResult)
    assert var_21.sources_evaluated == "@a}KM2P.Ps"
    assert var_21.sources_processed == -1195
    assert var_21.sources_failed == set()
    assert isinstance(var_21.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_21.new_records_collected == (1234 + 3420.55j)
    assert var_21.records_persisted == -1195
    assert var_21.target_csv_path == (-491.949 - 546.2088j)
    assert var_21.collected_at == ""
    assert var_21.source_statuses == []
    assert var_21.collected_records == []
    var_21.__eq__(other=[])
    var_23 = False
    assert var_23 is False
    var_24 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_23
    )
    var_25 = data_collection_.deduplicate_property_records(new_records=var_24)
    var_27 = var_25[1]
    assert var_27 == 0
    var_28 = "city_EH_MOCK_COLLECT__none"
    assert var_28 == "city_EH_MOCK_COLLECT__none"
    var_29 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name=var_28,
        source_type=var_25,
        status=var_29,
        duplicates_skipped=var_23,
    )
    assert isinstance(var_30, data_collection_.SourceCollectionStatus)
    assert var_30.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_30.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_30.source_type == ([], 0)
    assert var_30.extracted_count == 0
    assert var_30.new_count == 0
    assert var_30.duplicates_skipped is False
    assert var_30.error_message == ""
    var_18.__eq__(other=var_29)


def test_39():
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
    var_1 = lambda *args, **kwargs: -1911
    data_collection_.fetch_raw_collected_data(
        csv_path=None, manager={1000, 1000.0, -4336.57}, min_reliability=var_1
    )


def test_40():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []
    var_4 = "!>"
    assert var_4 == "!>"
    var_3.handle_data(data=var_4)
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
    var_7 = False
    assert var_7 is False
    data_collection_.fetch_raw_collected_data(
        manager=var_0, include_registered_csv_sources=var_7
    )
    var_9 = ""
    assert var_9 == ""
    var_10 = data_collection_.format_collection_report
    var_11 = "\nEditing '"
    assert var_11 == "\nEditing '"
    var_12 = "eO"
    assert var_12 == "eO"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_9, source_name=var_10, source_type=var_11, status=var_12
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_id == ""
    assert var_13.source_type == "\nEditing '"
    assert var_13.status == "eO"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    assert var_13.error_message == ""
    var_14 = var_13.__eq__(other=var_10)
    var_15 = -1195
    assert var_15 == -1195
    var_16 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_15,
        sources_succeeded=var_14,
        sources_failed=set(),
        total_extracted=var_13,
        duplicates_skipped=var_10,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_15,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_9,
    )
    assert isinstance(var_16, data_collection_.CollectionResult)
    assert var_16.sources_evaluated == "@a}KM2P.Ps"
    assert var_16.sources_processed == -1195
    assert var_16.sources_failed == set()
    assert isinstance(var_16.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_16.new_records_collected == (1234 + 3420.55j)
    assert var_16.records_persisted == -1195
    assert var_16.target_csv_path == (-491.949 - 546.2088j)
    assert var_16.collected_at == ""
    assert var_16.source_statuses == []
    assert var_16.collected_records == []
    var_16.__eq__(other=[])
    var_18 = ""
    assert var_18 == ""
    var_19 = data_collection_.format_collection_report
    var_20 = "\nEditing '"
    assert var_20 == "\nEditing '"
    var_21 = "eO"
    assert var_21 == "eO"
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_18, source_name=var_19, source_type=var_20, status=var_21
    )
    assert isinstance(var_22, data_collection_.SourceCollectionStatus)
    assert var_22.source_id == ""
    assert var_22.source_type == "\nEditing '"
    assert var_22.status == "eO"
    assert var_22.extracted_count == 0
    assert var_22.new_count == 0
    assert var_22.duplicates_skipped == 0
    assert var_22.error_message == ""
    var_22.__eq__(other=var_19)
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
    var_22.__eq__(other=complex(3789.7071, 479.52))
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
    var_27 = lambda *args, **kwargs: -1911
    data_collection_.fetch_raw_collected_data(
        csv_path=None, manager={1000, 1000.0, -4336.57}, min_reliability=var_27
    )
    var_29 = False
    assert var_29 is False
    var_30 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_29
    )
    var_31 = data_collection_.deduplicate_property_records(new_records=var_30)
    var_33 = var_31[1]
    assert var_33 == 0
    var_34 = False
    assert var_34 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_34
    )
    var_36 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_36)
    var_38 = "@5>6a\t';Jtp*!4gh7w"
    assert var_38 == "@5>6a\t';Jtp*!4gh7w"
    var_39 = lambda *args, **kwargs: 10000
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_38,
        source_type=var_39,
        status=var_38,
    )
    assert isinstance(var_40, data_collection_.SourceCollectionStatus)
    assert var_40.source_id == (-2268.957765 + 243.358j)
    assert var_40.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_40.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_40.extracted_count == 0
    assert var_40.new_count == 0
    assert var_40.duplicates_skipped == 0
    assert var_40.error_message == ""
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
    var_42 = 1219.6
    assert var_42 == pytest.approx(1219.6, abs=0.01, rel=0.01)
    data_collection_.fetch_raw_collected_data(min_reliability=var_42)


def test_41():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    data_collection_.get_reliable_sources()


def test_42():
    var_0 = data_collection_.get_reliable_sources
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_0)
    data_collection_.get_reliable_sources()


def test_43():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.generate_mock_collected_properties()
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
    var_5 = lambda *args, **kwargs: -1911
    data_collection_.fetch_raw_collected_data(
        csv_path=None, manager={1000, 1000.0, -4336.57}, min_reliability=var_5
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
    var_8 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_8)
    data_collection_.get_reliable_sources()
    var_11 = ""
    assert var_11 == ""
    var_12 = data_collection_.format_collection_report
    var_13 = "\nEditing '"
    assert var_13 == "\nEditing '"
    var_14 = "eO"
    assert var_14 == "eO"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_11, source_name=var_12, source_type=var_13, status=var_14
    )
    assert isinstance(var_15, data_collection_.SourceCollectionStatus)
    assert var_15.source_id == ""
    assert var_15.source_type == "\nEditing '"
    assert var_15.status == "eO"
    assert var_15.extracted_count == 0
    assert var_15.new_count == 0
    assert var_15.duplicates_skipped == 0
    assert var_15.error_message == ""
    var_15.__eq__(other=var_12)
    var_4.handle_data(data=var_1)


def test_44():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = ""
    assert var_2 == ""
    var_3 = data_collection_.format_collection_report
    var_4 = "\nEditing '"
    assert var_4 == "\nEditing '"
    var_5 = "eO"
    assert var_5 == "eO"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_2, source_name=var_3, source_type=var_4, status=var_5
    )
    assert isinstance(var_6, data_collection_.SourceCollectionStatus)
    assert var_6.source_id == ""
    assert var_6.source_type == "\nEditing '"
    assert var_6.status == "eO"
    assert var_6.extracted_count == 0
    assert var_6.new_count == 0
    assert var_6.duplicates_skipped == 0
    assert var_6.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6.__eq__(other=var_3)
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
    var_6.__eq__(other=complex(3789.7071, 479.52))
    var_10 = "@5>6a\t';Jtp*!4gh7w"
    assert var_10 == "@5>6a\t';Jtp*!4gh7w"
    var_11 = lambda *args, **kwargs: 10000
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_10,
        source_type=var_11,
        status=var_10,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == (-2268.957765 + 243.358j)
    assert var_12.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""
    var_13 = False
    assert var_13 is False
    var_14 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_13
    )
    var_15 = data_collection_.deduplicate_property_records(new_records=var_14)
    var_17 = var_15[1]
    assert var_17 == 0
    var_18 = "@5>6a\t';Jtp*!4gh7w"
    assert var_18 == "@5>6a\t';Jtp*!4gh7w"
    var_19 = lambda *args, **kwargs: 10000
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_18,
        source_type=var_19,
        status=var_18,
    )
    assert isinstance(var_20, data_collection_.SourceCollectionStatus)
    assert var_20.source_id == (-2268.957765 + 243.358j)
    assert var_20.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_20.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_20.extracted_count == 0
    assert var_20.new_count == 0
    assert var_20.duplicates_skipped == 0
    assert var_20.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_22 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_22)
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
    var_25 = lambda *args, **kwargs: -1911
    data_collection_.fetch_raw_collected_data(
        csv_path=None, manager={1000, 1000.0, -4336.57}, min_reliability=var_25
    )
    var_27 = "@5>6a\t';Jtp*!4gh7w"
    assert var_27 == "@5>6a\t';Jtp*!4gh7w"
    var_28 = lambda *args, **kwargs: 10000
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_27,
        source_type=var_28,
        status=var_27,
    )
    assert isinstance(var_29, data_collection_.SourceCollectionStatus)
    assert var_29.source_id == (-2268.957765 + 243.358j)
    assert var_29.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_29.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_29.extracted_count == 0
    assert var_29.new_count == 0
    assert var_29.duplicates_skipped == 0
    assert var_29.error_message == ""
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
    data_collection_.collect_from_registered_sources()


def test_45():
    var_0 = "B3;>aGA"
    assert var_0 == "B3;>aGA"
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
        source_name=b'\xb90\xc9$Id\xc4\xe8"\xf2\xd5\x02\x9d\xaaj.D\xc0\xf7',
        source_type=var_0,
        status=complex(2799.33, -2267.23),
    )
    assert var_1 == SourceCollectionStatus(
        source_id="B3;>aGA",
        source_name=b'\xb90\xc9$Id\xc4\xe8"\xf2\xd5\x02\x9d\xaaj.D\xc0\xf7',
        source_type="B3;>aGA",
        status=(2799.33 - 2267.23j),
        extracted_count=0,
        new_count=0,
        duplicates_skipped=0,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


def test_46():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    data_collection_.get_reliable_sources()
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
    var_4 = lambda *args, **kwargs: -1911
    var_5 = data_collection_.fetch_raw_collected_data(
        csv_path=None, manager={1000, 1000.0, -4336.57}, min_reliability=var_4
    )
    var_6 = ""
    assert var_6 == ""
    var_7 = data_collection_.format_collection_report
    var_8 = "\nEditing '"
    assert var_8 == "\nEditing '"
    var_9 = "eO"
    assert var_9 == "eO"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_6, source_name=var_7, source_type=var_8, status=var_9
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == ""
    assert var_10.source_type == "\nEditing '"
    assert var_10.status == "eO"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11 = var_10.__eq__(other=var_7)
    var_12 = -1195
    assert var_12 == -1195
    var_13 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_12,
        sources_succeeded=var_11,
        sources_failed=set(),
        total_extracted=var_10,
        duplicates_skipped=var_7,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_12,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_6,
    )
    assert isinstance(var_13, data_collection_.CollectionResult)
    assert var_13.sources_evaluated == "@a}KM2P.Ps"
    assert var_13.sources_processed == -1195
    assert var_13.sources_failed == set()
    assert isinstance(var_13.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_13.new_records_collected == (1234 + 3420.55j)
    assert var_13.records_persisted == -1195
    assert var_13.target_csv_path == (-491.949 - 546.2088j)
    assert var_13.collected_at == ""
    assert var_13.source_statuses == []
    assert var_13.collected_records == []
    var_13.__eq__(other=[])
    var_15 = False
    assert var_15 is False
    var_16 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_15
    )
    var_17 = data_collection_.deduplicate_property_records(new_records=var_16)
    var_19 = var_17[1]
    assert var_19 == 0
    var_20 = False
    assert var_20 is False
    var_21 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_20
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    var_25 = "city_EH_MOCK_COLLECT__none"
    assert var_25 == "city_EH_MOCK_COLLECT__none"
    var_26 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name=var_25,
        source_type=var_22,
        status=var_26,
        duplicates_skipped=var_20,
    )
    assert isinstance(var_27, data_collection_.SourceCollectionStatus)
    assert var_27.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_27.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_27.source_type == ([], 0)
    assert var_27.extracted_count == 0
    assert var_27.new_count == 0
    assert var_27.duplicates_skipped is False
    assert var_27.error_message == ""
    var_28 = "townhousenensuitentownhousentownhouse"
    assert var_28 == "townhousenensuitentownhousentownhouse"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=[True, True, False],
        source_type=var_5,
        status=var_28,
        extracted_count={
            "Identified Missing / Invalid Prices:": ",C\\N @",
            "condo": -4009.33,
        },
        error_message=var_25,
    )
    assert var_29 == SourceCollectionStatus(
        source_id="eO",
        source_name=[True, True, False],
        source_type=[],
        status="townhousenensuitentownhousentownhouse",
        extracted_count={
            "Identified Missing / Invalid Prices:": ",C\\N @",
            "condo": -4009.33,
        },
        new_count=0,
        duplicates_skipped=0,
        error_message="city_EH_MOCK_COLLECT__none",
    )


@pytest.mark.xfail(strict=True)
def test_47():
    var_0 = data_collection_.extract_property_records(raw_payload=set())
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
        new_records=var_0, existing_records=629.22
    )


@pytest.mark.xfail(strict=True)
def test_48():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = "@5>6a\t';Jtp*!4gh7w"
    assert var_5 == "@5>6a\t';Jtp*!4gh7w"
    var_6 = lambda *args, **kwargs: 10000
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_5,
        source_type=var_6,
        status=var_5,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == (-2268.957765 + 243.358j)
    assert var_7.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = False
    assert var_8 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_8
    )
    var_10 = 409.45
    assert var_10 == pytest.approx(409.45, abs=0.01, rel=0.01)
    var_11 = True
    assert var_11 is True
    data_collection_.run_automated_collection(
        min_reliability=var_10,
        source_type=var_10,
        persist_to_properties_csv=var_11,
        target_csv_path=var_10,
    )


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
    var_6 = False
    assert var_6 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_6
    )
    var_8 = "@5>6a\t';Jtp*!4gh7w"
    assert var_8 == "@5>6a\t';Jtp*!4gh7w"
    var_9 = lambda *args, **kwargs: 10000
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_8,
        source_type=var_9,
        status=var_8,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == (-2268.957765 + 243.358j)
    assert var_10.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    var_11 = False
    assert var_11 is False
    var_12 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_11
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    data_collection_.extract_collected_property_prices(target_csv_path=var_15)


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
    var_6 = "@5>6a\t';Jtp*!4gh7w"
    assert var_6 == "@5>6a\t';Jtp*!4gh7w"
    var_7 = lambda *args, **kwargs: 10000
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_6,
        source_type=var_7,
        status=var_6,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_id == (-2268.957765 + 243.358j)
    assert var_8.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    var_9 = False
    assert var_9 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_9
    )
    var_11 = False
    assert var_11 is False
    var_12 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_11
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    var_16 = "city_EH_MOCK_COLLECT__none"
    assert var_16 == "city_EH_MOCK_COLLECT__none"
    var_17 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=var_16,
        source_type=var_13,
        status=var_17,
        duplicates_skipped=var_11,
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_18.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_18.source_type == ([], 0)
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped is False
    assert var_18.error_message == ""
    var_19 = False
    assert var_19 is False
    var_20 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_19
    )
    var_21 = data_collection_.deduplicate_property_records(new_records=var_20)
    var_23 = var_21[1]
    assert var_23 == 0
    data_collection_.extract_collected_property_prices(source_csv_path=var_7)


@pytest.mark.xfail(strict=True)
def test_51():
    data_collection_.fetch_raw_collected_data(csv_path={"glasgow"})


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = 748
    assert var_0 == 748
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: False
    var_2 = ";{fi(;"
    assert var_2 == ";{fi(;"
    data_collection_.StreamReaderWriter(
        stream={
            "\\b([A-Za-z]{1,2}\\d{1,2}[A-Za-z]?)\\b": 3555.98,
            "m": "wj6\rZ={\nYlDKQz/y/",
        },
        Reader=var_1,
        Writer=None,
        errors=[],
    )


@pytest.mark.xfail(strict=True)
def test_53():
    data_collection_.collect_from_registered_sources(min_reliability=None)


@pytest.mark.xfail(strict=True)
def test_54():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
    var_6 = "@5>6a\t';Jtp*!4gh7w"
    assert var_6 == "@5>6a\t';Jtp*!4gh7w"
    var_7 = lambda *args, **kwargs: 10000
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_6,
        source_type=var_7,
        status=var_6,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_id == (-2268.957765 + 243.358j)
    assert var_8.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    var_9 = False
    assert var_9 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_9
    )
    var_11 = False
    assert var_11 is False
    var_12 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_11
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    data_collection_.get_reliable_sources(min_reliability=var_13)


@pytest.mark.xfail(strict=True)
def test_55():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_3
    )
    var_5 = False
    assert var_5 is False
    var_6 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_5
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    data_collection_.deduplicate_property_records(
        new_records=complex(-469.06, 1257.3883)
    )


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = var_4.__eq__(other=var_1)
    var_6 = -1195
    assert var_6 == -1195
    var_7 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=set(),
        total_extracted=var_4,
        duplicates_skipped=var_1,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_6,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_0,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == "@a}KM2P.Ps"
    assert var_7.sources_processed == -1195
    assert var_7.sources_failed == set()
    assert isinstance(var_7.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_7.new_records_collected == (1234 + 3420.55j)
    assert var_7.records_persisted == -1195
    assert var_7.target_csv_path == (-491.949 - 546.2088j)
    assert var_7.collected_at == ""
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_7.__eq__(other=[])
    var_9 = False
    assert var_9 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_9
    )
    var_11 = "@5>6a\t';Jtp*!4gh7w"
    assert var_11 == "@5>6a\t';Jtp*!4gh7w"
    var_12 = lambda *args, **kwargs: 10000
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_11,
        source_type=var_12,
        status=var_11,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_id == (-2268.957765 + 243.358j)
    assert var_13.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    assert var_13.error_message == ""
    var_14 = ""
    assert var_14 == ""
    var_15 = data_collection_.format_collection_report
    var_16 = "\nEditing '"
    assert var_16 == "\nEditing '"
    var_17 = "eO"
    assert var_17 == "eO"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_14, source_name=var_15, source_type=var_16, status=var_17
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_id == ""
    assert var_18.source_type == "\nEditing '"
    assert var_18.status == "eO"
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped == 0
    assert var_18.error_message == ""
    var_18.__eq__(other=var_15)
    data_collection_.extract_property_records(raw_payload=var_3)


@pytest.mark.xfail(strict=True)
def test_57():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    var_4 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_3
    )
    var_5 = data_collection_.deduplicate_property_records(new_records=var_4)
    var_7 = var_5[1]
    assert var_7 == 0
    var_8 = "city_EH_MOCK_COLLECT__none"
    assert var_8 == "city_EH_MOCK_COLLECT__none"
    var_9 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=var_8,
        source_type=var_5,
        status=var_9,
        duplicates_skipped=var_3,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_10.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_10.source_type == ([], 0)
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped is False
    assert var_10.error_message == ""
    var_11 = False
    assert var_11 is False
    var_12 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_11
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    var_16 = "@5>6a\t';Jtp*!4gh7w"
    assert var_16 == "@5>6a\t';Jtp*!4gh7w"
    var_17 = lambda *args, **kwargs: 10000
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_16,
        source_type=var_17,
        status=var_16,
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_id == (-2268.957765 + 243.358j)
    assert var_18.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_18.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped == 0
    assert var_18.error_message == ""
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
    var_20 = False
    assert var_20 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_20
    )
    data_collection_.collect_from_registered_sources(target_csv_path=var_9)


def test_58():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
    var_6 = False
    assert var_6 is False
    var_7 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_6
    )
    var_8 = data_collection_.deduplicate_property_records(new_records=var_7)
    var_10 = var_8[1]
    assert var_10 == 0
    var_11 = "city_EH_MOCK_COLLECT__none"
    assert var_11 == "city_EH_MOCK_COLLECT__none"
    var_12 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=var_11,
        source_type=var_8,
        status=var_12,
        duplicates_skipped=var_6,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_13.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_13.source_type == ([], 0)
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped is False
    assert var_13.error_message == ""
    var_14 = ""
    assert var_14 == ""
    var_15 = data_collection_.format_collection_report
    var_16 = "\nEditing '"
    assert var_16 == "\nEditing '"
    var_17 = "eO"
    assert var_17 == "eO"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_14, source_name=var_15, source_type=var_16, status=var_17
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_id == ""
    assert var_18.source_type == "\nEditing '"
    assert var_18.status == "eO"
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped == 0
    assert var_18.error_message == ""
    var_19 = var_18.__eq__(other=var_15)
    var_20 = -1195
    assert var_20 == -1195
    var_21 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_20,
        sources_succeeded=var_19,
        sources_failed=set(),
        total_extracted=var_18,
        duplicates_skipped=var_15,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_20,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_14,
    )
    assert isinstance(var_21, data_collection_.CollectionResult)
    assert var_21.sources_evaluated == "@a}KM2P.Ps"
    assert var_21.sources_processed == -1195
    assert var_21.sources_failed == set()
    assert isinstance(var_21.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_21.new_records_collected == (1234 + 3420.55j)
    assert var_21.records_persisted == -1195
    assert var_21.target_csv_path == (-491.949 - 546.2088j)
    assert var_21.collected_at == ""
    assert var_21.source_statuses == []
    assert var_21.collected_records == []
    var_21.__eq__(other=[])
    var_23 = "@5>6a\t';Jtp*!4gh7w"
    assert var_23 == "@5>6a\t';Jtp*!4gh7w"
    var_24 = lambda *args, **kwargs: 10000
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_23,
        source_type=var_24,
        status=var_23,
    )
    assert isinstance(var_25, data_collection_.SourceCollectionStatus)
    assert var_25.source_id == (-2268.957765 + 243.358j)
    assert var_25.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_25.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_25.extracted_count == 0
    assert var_25.new_count == 0
    assert var_25.duplicates_skipped == 0
    assert var_25.error_message == ""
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
    var_27 = False
    assert var_27 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_27
    )
    var_29 = "@5>6a\t';Jtp*!4gh7w"
    assert var_29 == "@5>6a\t';Jtp*!4gh7w"
    var_30 = lambda *args, **kwargs: 10000
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_29,
        source_type=var_30,
        status=var_29,
    )
    assert isinstance(var_31, data_collection_.SourceCollectionStatus)
    assert var_31.source_id == (-2268.957765 + 243.358j)
    assert var_31.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_31.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_31.extracted_count == 0
    assert var_31.new_count == 0
    assert var_31.duplicates_skipped == 0
    assert var_31.error_message == ""
    var_32 = False
    assert var_32 is False
    var_33 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_32
    )
    var_34 = data_collection_.deduplicate_property_records(new_records=var_33)
    var_36 = var_34[1]
    assert var_36 == 0
    var_31.__eq__(other=3155.15)


@pytest.mark.xfail(strict=True)
def test_59():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_3 = var_2[0]
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = "@5>6a\t';Jtp*!4gh7w"
    assert var_5 == "@5>6a\t';Jtp*!4gh7w"
    var_6 = lambda *args, **kwargs: 10000
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_5,
        source_type=var_6,
        status=var_5,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == (-2268.957765 + 243.358j)
    assert var_7.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = "@5>6a\t';Jtp*!4gh7w"
    assert var_8 == "@5>6a\t';Jtp*!4gh7w"
    var_9 = lambda *args, **kwargs: 10000
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_8,
        source_type=var_9,
        status=var_8,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == (-2268.957765 + 243.358j)
    assert var_10.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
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
    var_12 = False
    assert var_12 is False
    var_13 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_12
    )
    var_14 = data_collection_.deduplicate_property_records(new_records=var_13)
    var_16 = var_14[1]
    assert var_16 == 0
    var_17 = "city_EH_MOCK_COLLECT__none"
    assert var_17 == "city_EH_MOCK_COLLECT__none"
    var_18 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=var_17,
        source_type=var_14,
        status=var_18,
        duplicates_skipped=var_12,
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_19.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_19.source_type == ([], 0)
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped is False
    assert var_19.error_message == ""
    var_20 = False
    assert var_20 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_20
    )
    var_22 = ""
    assert var_22 == ""
    var_23 = data_collection_.format_collection_report
    var_24 = "\nEditing '"
    assert var_24 == "\nEditing '"
    var_25 = "eO"
    assert var_25 == "eO"
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=var_22, source_name=var_23, source_type=var_24, status=var_25
    )
    assert isinstance(var_26, data_collection_.SourceCollectionStatus)
    assert var_26.source_id == ""
    assert var_26.source_type == "\nEditing '"
    assert var_26.status == "eO"
    assert var_26.extracted_count == 0
    assert var_26.new_count == 0
    assert var_26.duplicates_skipped == 0
    assert var_26.error_message == ""
    var_27 = var_26.__eq__(other=var_23)
    var_28 = -1195
    assert var_28 == -1195
    var_29 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_28,
        sources_succeeded=var_27,
        sources_failed=set(),
        total_extracted=var_26,
        duplicates_skipped=var_23,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_28,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_22,
    )
    assert isinstance(var_29, data_collection_.CollectionResult)
    assert var_29.sources_evaluated == "@a}KM2P.Ps"
    assert var_29.sources_processed == -1195
    assert var_29.sources_failed == set()
    assert isinstance(var_29.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_29.new_records_collected == (1234 + 3420.55j)
    assert var_29.records_persisted == -1195
    assert var_29.target_csv_path == (-491.949 - 546.2088j)
    assert var_29.collected_at == ""
    assert var_29.source_statuses == []
    assert var_29.collected_records == []
    var_29.__eq__(other=[])
    data_collection_.import_csv_properties(
        file_path=var_6, target_csv_path=var_3, persist=var_16
    )


@pytest.mark.xfail(strict=True)
def test_60():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = "@5>6a\t';Jtp*!4gh7w"
    assert var_2 == "@5>6a\t';Jtp*!4gh7w"
    var_3 = lambda *args, **kwargs: 10000
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_2,
        source_type=var_3,
        status=var_2,
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == (-2268.957765 + 243.358j)
    assert var_4.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_4.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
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
    var_6 = ""
    assert var_6 == ""
    var_7 = data_collection_.format_collection_report
    var_8 = "\nEditing '"
    assert var_8 == "\nEditing '"
    var_9 = "eO"
    assert var_9 == "eO"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_6, source_name=var_7, source_type=var_8, status=var_9
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == ""
    assert var_10.source_type == "\nEditing '"
    assert var_10.status == "eO"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    var_10.__eq__(other=var_7)
    var_12 = "@5>6a\t';Jtp*!4gh7w"
    assert var_12 == "@5>6a\t';Jtp*!4gh7w"
    var_13 = lambda *args, **kwargs: 10000
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_12,
        source_type=var_13,
        status=var_12,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert var_14.source_id == (-2268.957765 + 243.358j)
    assert var_14.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_14.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    assert var_14.error_message == ""
    var_15 = False
    assert var_15 is False
    var_16 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_15
    )
    var_17 = data_collection_.deduplicate_property_records(new_records=var_16)
    var_19 = var_17[1]
    assert var_19 == 0
    data_collection_.import_csv_properties(
        file_path=complex(-385.3609, -3756.0), persist=complex(2717.9046, -524.3566477)
    )


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_3
    )
    var_5 = ""
    assert var_5 == ""
    var_6 = data_collection_.format_collection_report
    var_7 = "\nEditing '"
    assert var_7 == "\nEditing '"
    var_8 = "eO"
    assert var_8 == "eO"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_5, source_name=var_6, source_type=var_7, status=var_8
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_id == ""
    assert var_9.source_type == "\nEditing '"
    assert var_9.status == "eO"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
    var_10 = var_9.__eq__(other=var_6)
    var_11 = -1195
    assert var_11 == -1195
    var_12 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_11,
        sources_succeeded=var_10,
        sources_failed=set(),
        total_extracted=var_9,
        duplicates_skipped=var_6,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_11,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_5,
    )
    assert isinstance(var_12, data_collection_.CollectionResult)
    assert var_12.sources_evaluated == "@a}KM2P.Ps"
    assert var_12.sources_processed == -1195
    assert var_12.sources_failed == set()
    assert isinstance(var_12.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_12.new_records_collected == (1234 + 3420.55j)
    assert var_12.records_persisted == -1195
    assert var_12.target_csv_path == (-491.949 - 546.2088j)
    assert var_12.collected_at == ""
    assert var_12.source_statuses == []
    assert var_12.collected_records == []
    var_12.__eq__(other=[])
    var_14 = False
    assert var_14 is False
    var_15 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_14
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    var_19 = False
    assert var_19 is False
    var_20 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_19
    )
    var_21 = data_collection_.deduplicate_property_records(new_records=var_20)
    var_23 = var_21[1]
    assert var_23 == 0
    var_24 = "city_EH_MOCK_COLLECT__none"
    assert var_24 == "city_EH_MOCK_COLLECT__none"
    var_25 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=var_24,
        source_type=var_21,
        status=var_25,
        duplicates_skipped=var_19,
    )
    assert isinstance(var_26, data_collection_.SourceCollectionStatus)
    assert var_26.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_26.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_26.source_type == ([], 0)
    assert var_26.extracted_count == 0
    assert var_26.new_count == 0
    assert var_26.duplicates_skipped is False
    assert var_26.error_message == ""
    data_collection_.generate_mock_collected_properties(count=var_10)


@pytest.mark.xfail(strict=True)
def test_62():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = var_4.__eq__(other=var_1)
    var_6 = -1195
    assert var_6 == -1195
    var_7 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=set(),
        total_extracted=var_4,
        duplicates_skipped=var_1,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_6,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_0,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == "@a}KM2P.Ps"
    assert var_7.sources_processed == -1195
    assert var_7.sources_failed == set()
    assert isinstance(var_7.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_7.new_records_collected == (1234 + 3420.55j)
    assert var_7.records_persisted == -1195
    assert var_7.target_csv_path == (-491.949 - 546.2088j)
    assert var_7.collected_at == ""
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_7.__eq__(other=[])
    var_9 = False
    assert var_9 is False
    var_10 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_9
    )
    var_11 = data_collection_.deduplicate_property_records(new_records=var_10)
    var_13 = var_11[1]
    assert var_13 == 0
    var_14 = False
    assert var_14 is False
    var_15 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_14
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    var_19 = "city_EH_MOCK_COLLECT__none"
    assert var_19 == "city_EH_MOCK_COLLECT__none"
    var_20 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=var_19,
        source_type=var_16,
        status=var_20,
        duplicates_skipped=var_14,
    )
    assert isinstance(var_21, data_collection_.SourceCollectionStatus)
    assert var_21.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_21.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_21.source_type == ([], 0)
    assert var_21.extracted_count == 0
    assert var_21.new_count == 0
    assert var_21.duplicates_skipped is False
    assert var_21.error_message == ""
    var_22 = False
    assert var_22 is False
    data_collection_.run_automated_collection(
        manager=[21],
        persist_to_properties_csv=var_22,
        deduplicate=var_14,
        fetch_fn=True,
        timeout=var_22,
    )


@pytest.mark.xfail(strict=True)
def test_63():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = "city_EH_MOCK_COLLECT__none"
    assert var_5 == "city_EH_MOCK_COLLECT__none"
    var_6 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=var_5,
        source_type=var_2,
        status=var_6,
        duplicates_skipped=var_0,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_7.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_7.source_type == ([], 0)
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped is False
    assert var_7.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = False
    assert var_8 is False
    var_9 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_8
    )
    var_10 = data_collection_.deduplicate_property_records(new_records=var_9)
    var_12 = var_10[1]
    assert var_12 == 0
    var_13 = False
    assert var_13 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_13
    )
    var_15 = ""
    assert var_15 == ""
    var_16 = data_collection_.format_collection_report
    var_17 = "\nEditing '"
    assert var_17 == "\nEditing '"
    var_18 = "eO"
    assert var_18 == "eO"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_15, source_name=var_16, source_type=var_17, status=var_18
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_id == ""
    assert var_19.source_type == "\nEditing '"
    assert var_19.status == "eO"
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped == 0
    assert var_19.error_message == ""
    var_20 = var_19.__eq__(other=var_16)
    var_21 = -1195
    assert var_21 == -1195
    var_22 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_21,
        sources_succeeded=var_20,
        sources_failed=set(),
        total_extracted=var_19,
        duplicates_skipped=var_16,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_21,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_15,
    )
    assert isinstance(var_22, data_collection_.CollectionResult)
    assert var_22.sources_evaluated == "@a}KM2P.Ps"
    assert var_22.sources_processed == -1195
    assert var_22.sources_failed == set()
    assert isinstance(var_22.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_22.new_records_collected == (1234 + 3420.55j)
    assert var_22.records_persisted == -1195
    assert var_22.target_csv_path == (-491.949 - 546.2088j)
    assert var_22.collected_at == ""
    assert var_22.source_statuses == []
    assert var_22.collected_records == []
    var_22.__eq__(other=[])
    var_24 = "@5>6a\t';Jtp*!4gh7w"
    assert var_24 == "@5>6a\t';Jtp*!4gh7w"
    var_25 = lambda *args, **kwargs: 10000
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_24,
        source_type=var_25,
        status=var_24,
    )
    assert isinstance(var_26, data_collection_.SourceCollectionStatus)
    assert var_26.source_id == (-2268.957765 + 243.358j)
    assert var_26.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_26.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_26.extracted_count == 0
    assert var_26.new_count == 0
    assert var_26.duplicates_skipped == 0
    assert var_26.error_message == ""
    var_27 = 3480.45
    assert var_27 == pytest.approx(3480.45, abs=0.01, rel=0.01)
    var_28 = False
    assert var_28 is False
    data_collection_.collect_from_registered_sources(
        manager=[-313.99, -1089, "}mh{0P]<od*6pY'$1|"],
        min_reliability=var_27,
        deduplicate=var_28,
    )


def test_64():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = ""
    assert var_5 == ""
    var_6 = data_collection_.format_collection_report
    var_7 = "\nEditing '"
    assert var_7 == "\nEditing '"
    var_8 = "eO"
    assert var_8 == "eO"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_5, source_name=var_6, source_type=var_7, status=var_8
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_id == ""
    assert var_9.source_type == "\nEditing '"
    assert var_9.status == "eO"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_9.__eq__(other=var_6)
    var_11 = ""
    assert var_11 == ""
    var_12 = data_collection_.format_collection_report
    var_13 = "\nEditing '"
    assert var_13 == "\nEditing '"
    var_14 = "eO"
    assert var_14 == "eO"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_11, source_name=var_12, source_type=var_13, status=var_14
    )
    assert isinstance(var_15, data_collection_.SourceCollectionStatus)
    assert var_15.source_id == ""
    assert var_15.source_type == "\nEditing '"
    assert var_15.status == "eO"
    assert var_15.extracted_count == 0
    assert var_15.new_count == 0
    assert var_15.duplicates_skipped == 0
    assert var_15.error_message == ""
    var_16 = var_15.__eq__(other=var_12)
    var_17 = -1195
    assert var_17 == -1195
    var_18 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_17,
        sources_succeeded=var_16,
        sources_failed=set(),
        total_extracted=var_15,
        duplicates_skipped=var_12,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_17,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_11,
    )
    assert isinstance(var_18, data_collection_.CollectionResult)
    assert var_18.sources_evaluated == "@a}KM2P.Ps"
    assert var_18.sources_processed == -1195
    assert var_18.sources_failed == set()
    assert isinstance(var_18.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_18.new_records_collected == (1234 + 3420.55j)
    assert var_18.records_persisted == -1195
    assert var_18.target_csv_path == (-491.949 - 546.2088j)
    assert var_18.collected_at == ""
    assert var_18.source_statuses == []
    assert var_18.collected_records == []
    var_18.__eq__(other=[])
    var_20 = False
    assert var_20 is False
    var_21 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_20
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    var_25 = "city_EH_MOCK_COLLECT__none"
    assert var_25 == "city_EH_MOCK_COLLECT__none"
    var_26 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name=var_25,
        source_type=var_22,
        status=var_26,
        duplicates_skipped=var_20,
    )
    assert isinstance(var_27, data_collection_.SourceCollectionStatus)
    assert var_27.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_27.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_27.source_type == ([], 0)
    assert var_27.extracted_count == 0
    assert var_27.new_count == 0
    assert var_27.duplicates_skipped is False
    assert var_27.error_message == ""
    var_28 = "@5>6a\t';Jtp*!4gh7w"
    assert var_28 == "@5>6a\t';Jtp*!4gh7w"
    var_29 = lambda *args, **kwargs: 10000
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_28,
        source_type=var_29,
        status=var_28,
    )
    assert isinstance(var_30, data_collection_.SourceCollectionStatus)
    assert var_30.source_id == (-2268.957765 + 243.358j)
    assert var_30.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_30.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_30.extracted_count == 0
    assert var_30.new_count == 0
    assert var_30.duplicates_skipped == 0
    assert var_30.error_message == ""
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
    var_30.__eq__(other=2607)


@pytest.mark.xfail(strict=True)
def test_65():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = ""
    assert var_3 == ""
    var_4 = data_collection_.format_collection_report
    var_5 = "\nEditing '"
    assert var_5 == "\nEditing '"
    var_6 = "eO"
    assert var_6 == "eO"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_3, source_name=var_4, source_type=var_5, status=var_6
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == ""
    assert var_7.source_type == "\nEditing '"
    assert var_7.status == "eO"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    var_8 = var_7.__eq__(other=var_4)
    var_9 = -1195
    assert var_9 == -1195
    var_10 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_9,
        sources_succeeded=var_8,
        sources_failed=set(),
        total_extracted=var_7,
        duplicates_skipped=var_4,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_9,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_3,
    )
    assert isinstance(var_10, data_collection_.CollectionResult)
    assert var_10.sources_evaluated == "@a}KM2P.Ps"
    assert var_10.sources_processed == -1195
    assert var_10.sources_failed == set()
    assert isinstance(var_10.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_10.new_records_collected == (1234 + 3420.55j)
    assert var_10.records_persisted == -1195
    assert var_10.target_csv_path == (-491.949 - 546.2088j)
    assert var_10.collected_at == ""
    assert var_10.source_statuses == []
    assert var_10.collected_records == []
    var_10.__eq__(other=[])
    var_12 = ""
    assert var_12 == ""
    var_13 = data_collection_.format_collection_report
    var_14 = "\nEditing '"
    assert var_14 == "\nEditing '"
    var_15 = "eO"
    assert var_15 == "eO"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_12, source_name=var_13, source_type=var_14, status=var_15
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_id == ""
    assert var_16.source_type == "\nEditing '"
    assert var_16.status == "eO"
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped == 0
    assert var_16.error_message == ""
    var_17 = var_16.__eq__(other=var_13)
    var_18 = "@5>6a\t';Jtp*!4gh7w"
    assert var_18 == "@5>6a\t';Jtp*!4gh7w"
    var_19 = lambda *args, **kwargs: 10000
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_18,
        source_type=var_19,
        status=var_18,
    )
    assert isinstance(var_20, data_collection_.SourceCollectionStatus)
    assert var_20.source_id == (-2268.957765 + 243.358j)
    assert var_20.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_20.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_20.extracted_count == 0
    assert var_20.new_count == 0
    assert var_20.duplicates_skipped == 0
    assert var_20.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_22 = "@5>6a\t';Jtp*!4gh7w"
    assert var_22 == "@5>6a\t';Jtp*!4gh7w"
    var_23 = lambda *args, **kwargs: 10000
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_22,
        source_type=var_23,
        status=var_22,
    )
    assert isinstance(var_24, data_collection_.SourceCollectionStatus)
    assert var_24.source_id == (-2268.957765 + 243.358j)
    assert var_24.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_24.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_24.extracted_count == 0
    assert var_24.new_count == 0
    assert var_24.duplicates_skipped == 0
    assert var_24.error_message == ""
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
    data_collection_.get_reliable_sources(source_type=var_17)


@pytest.mark.xfail(strict=True)
def test_66():
    var_0 = int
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
        new_records=var_0, existing_records={"w(U:Y%+_J4", False}
    )


@pytest.mark.xfail(strict=True)
def test_67():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
    var_6 = False
    assert var_6 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_6
    )
    var_8 = "@5>6a\t';Jtp*!4gh7w"
    assert var_8 == "@5>6a\t';Jtp*!4gh7w"
    var_9 = lambda *args, **kwargs: 10000
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_8,
        source_type=var_9,
        status=var_8,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == (-2268.957765 + 243.358j)
    assert var_10.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    var_11 = "@5>6a\t';Jtp*!4gh7w"
    assert var_11 == "@5>6a\t';Jtp*!4gh7w"
    var_12 = lambda *args, **kwargs: 10000
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_11,
        source_type=var_12,
        status=var_11,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_id == (-2268.957765 + 243.358j)
    assert var_13.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    assert var_13.error_message == ""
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
    data_collection_.collect_from_registered_sources(min_reliability=var_12)


@pytest.mark.xfail(strict=True)
def test_68():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = ""
    assert var_2 == ""
    var_3 = data_collection_.format_collection_report
    var_4 = "\nEditing '"
    assert var_4 == "\nEditing '"
    var_5 = "eO"
    assert var_5 == "eO"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_2, source_name=var_3, source_type=var_4, status=var_5
    )
    assert isinstance(var_6, data_collection_.SourceCollectionStatus)
    assert var_6.source_id == ""
    assert var_6.source_type == "\nEditing '"
    assert var_6.status == "eO"
    assert var_6.extracted_count == 0
    assert var_6.new_count == 0
    assert var_6.duplicates_skipped == 0
    assert var_6.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6.__eq__(other=var_3)
    var_8 = "@5>6a\t';Jtp*!4gh7w"
    assert var_8 == "@5>6a\t';Jtp*!4gh7w"
    var_9 = lambda *args, **kwargs: 10000
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_8,
        source_type=var_9,
        status=var_8,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == (-2268.957765 + 243.358j)
    assert var_10.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    var_11 = False
    assert var_11 is False
    var_12 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_11
    )
    var_13 = data_collection_.deduplicate_property_records(new_records=var_12)
    var_15 = var_13[1]
    assert var_15 == 0
    var_16 = False
    assert var_16 is False
    var_17 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_16
    )
    var_18 = data_collection_.deduplicate_property_records(new_records=var_17)
    var_20 = var_18[1]
    assert var_20 == 0
    var_21 = "city_EH_MOCK_COLLECT__none"
    assert var_21 == "city_EH_MOCK_COLLECT__none"
    var_22 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_21,
        source_name=var_21,
        source_type=var_18,
        status=var_22,
        duplicates_skipped=var_16,
    )
    assert isinstance(var_23, data_collection_.SourceCollectionStatus)
    assert var_23.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_23.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_23.source_type == ([], 0)
    assert var_23.extracted_count == 0
    assert var_23.new_count == 0
    assert var_23.duplicates_skipped is False
    assert var_23.error_message == ""
    var_24 = "@5>6a\t';Jtp*!4gh7w"
    assert var_24 == "@5>6a\t';Jtp*!4gh7w"
    var_25 = lambda *args, **kwargs: 10000
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_24,
        source_type=var_25,
        status=var_24,
    )
    assert isinstance(var_26, data_collection_.SourceCollectionStatus)
    assert var_26.source_id == (-2268.957765 + 243.358j)
    assert var_26.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_26.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_26.extracted_count == 0
    assert var_26.new_count == 0
    assert var_26.duplicates_skipped == 0
    assert var_26.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_28 = "@5>6a\t';Jtp*!4gh7w"
    assert var_28 == "@5>6a\t';Jtp*!4gh7w"
    var_29 = lambda *args, **kwargs: 10000
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_28,
        source_type=var_29,
        status=var_28,
    )
    assert isinstance(var_30, data_collection_.SourceCollectionStatus)
    assert var_30.source_id == (-2268.957765 + 243.358j)
    assert var_30.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_30.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_30.extracted_count == 0
    assert var_30.new_count == 0
    assert var_30.duplicates_skipped == 0
    assert var_30.error_message == ""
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
    var_32 = ""
    assert var_32 == ""
    var_33 = data_collection_.format_collection_report
    var_34 = "\nEditing '"
    assert var_34 == "\nEditing '"
    var_35 = "eO"
    assert var_35 == "eO"
    var_36 = data_collection_.SourceCollectionStatus(
        source_id=var_32, source_name=var_33, source_type=var_34, status=var_35
    )
    assert isinstance(var_36, data_collection_.SourceCollectionStatus)
    assert var_36.source_id == ""
    assert var_36.source_type == "\nEditing '"
    assert var_36.status == "eO"
    assert var_36.extracted_count == 0
    assert var_36.new_count == 0
    assert var_36.duplicates_skipped == 0
    assert var_36.error_message == ""
    var_37 = var_36.__eq__(other=var_33)
    var_38 = -1195
    assert var_38 == -1195
    var_39 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_38,
        sources_succeeded=var_37,
        sources_failed=set(),
        total_extracted=var_36,
        duplicates_skipped=var_33,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_38,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_32,
    )
    assert isinstance(var_39, data_collection_.CollectionResult)
    assert var_39.sources_evaluated == "@a}KM2P.Ps"
    assert var_39.sources_processed == -1195
    assert var_39.sources_failed == set()
    assert isinstance(var_39.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_39.new_records_collected == (1234 + 3420.55j)
    assert var_39.records_persisted == -1195
    assert var_39.target_csv_path == (-491.949 - 546.2088j)
    assert var_39.collected_at == ""
    assert var_39.source_statuses == []
    assert var_39.collected_records == []
    var_39.__eq__(other=[])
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
    data_collection_.import_csv_properties(file_path=var_34)


@pytest.mark.xfail(strict=True)
def test_69():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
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
    var_3 = ""
    assert var_3 == ""
    var_4 = data_collection_.format_collection_report
    var_5 = "\nEditing '"
    assert var_5 == "\nEditing '"
    var_6 = "eO"
    assert var_6 == "eO"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_3, source_name=var_4, source_type=var_5, status=var_6
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == ""
    assert var_7.source_type == "\nEditing '"
    assert var_7.status == "eO"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8 = var_7.__eq__(other=var_4)
    var_9 = -1195
    assert var_9 == -1195
    var_10 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_9,
        sources_succeeded=var_8,
        sources_failed=set(),
        total_extracted=var_7,
        duplicates_skipped=var_4,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_9,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_3,
    )
    assert isinstance(var_10, data_collection_.CollectionResult)
    assert var_10.sources_evaluated == "@a}KM2P.Ps"
    assert var_10.sources_processed == -1195
    assert var_10.sources_failed == set()
    assert isinstance(var_10.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_10.new_records_collected == (1234 + 3420.55j)
    assert var_10.records_persisted == -1195
    assert var_10.target_csv_path == (-491.949 - 546.2088j)
    assert var_10.collected_at == ""
    assert var_10.source_statuses == []
    assert var_10.collected_records == []
    var_10.__eq__(other=[])
    var_12 = "@5>6a\t';Jtp*!4gh7w"
    assert var_12 == "@5>6a\t';Jtp*!4gh7w"
    var_13 = lambda *args, **kwargs: 10000
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_12,
        source_type=var_13,
        status=var_12,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert var_14.source_id == (-2268.957765 + 243.358j)
    assert var_14.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_14.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    assert var_14.error_message == ""
    data_collection_.collect_from_registered_sources(target_csv_path={})


@pytest.mark.xfail(strict=True)
def test_70():
    data_collection_.generate_mock_collected_properties(manager={4, 1})


@pytest.mark.xfail(strict=True)
def test_71():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    var_4 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_3
    )
    var_5 = data_collection_.deduplicate_property_records(new_records=var_4)
    var_7 = var_5[1]
    assert var_7 == 0
    var_8 = "city_EH_MOCK_COLLECT__none"
    assert var_8 == "city_EH_MOCK_COLLECT__none"
    var_9 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=var_8,
        source_type=var_5,
        status=var_9,
        duplicates_skipped=var_3,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_10.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_10.source_type == ([], 0)
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped is False
    assert var_10.error_message == ""
    var_11 = "@5>6a\t';Jtp*!4gh7w"
    assert var_11 == "@5>6a\t';Jtp*!4gh7w"
    var_12 = lambda *args, **kwargs: 10000
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_11,
        source_type=var_12,
        status=var_11,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_id == (-2268.957765 + 243.358j)
    assert var_13.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    assert var_13.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_15 = ""
    assert var_15 == ""
    var_16 = data_collection_.format_collection_report
    var_17 = "\nEditing '"
    assert var_17 == "\nEditing '"
    var_18 = "eO"
    assert var_18 == "eO"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_15, source_name=var_16, source_type=var_17, status=var_18
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_id == ""
    assert var_19.source_type == "\nEditing '"
    assert var_19.status == "eO"
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped == 0
    assert var_19.error_message == ""
    var_20 = var_19.__eq__(other=var_16)
    var_21 = -1195
    assert var_21 == -1195
    var_22 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_21,
        sources_succeeded=var_20,
        sources_failed=set(),
        total_extracted=var_19,
        duplicates_skipped=var_16,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_21,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_15,
    )
    assert isinstance(var_22, data_collection_.CollectionResult)
    assert var_22.sources_evaluated == "@a}KM2P.Ps"
    assert var_22.sources_processed == -1195
    assert var_22.sources_failed == set()
    assert isinstance(var_22.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_22.new_records_collected == (1234 + 3420.55j)
    assert var_22.records_persisted == -1195
    assert var_22.target_csv_path == (-491.949 - 546.2088j)
    assert var_22.collected_at == ""
    assert var_22.source_statuses == []
    assert var_22.collected_records == []
    var_22.__eq__(other=[])
    data_collection_.format_collection_report(
        result={
            "york": "(\rb{.B8:-mwg?k0r+",
            "9": "n,|**M^r\\ziHc!np",
            "region": "https://amberstudent.com/places/search/leeds-1811055811329",
        }
    )


@pytest.mark.xfail(strict=True)
def test_72():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []
    var_4 = ""
    assert var_4 == ""
    var_5 = data_collection_.format_collection_report
    var_6 = "\nEditing '"
    assert var_6 == "\nEditing '"
    var_7 = "eO"
    assert var_7 == "eO"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_4, source_name=var_5, source_type=var_6, status=var_7
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_id == ""
    assert var_8.source_type == "\nEditing '"
    assert var_8.status == "eO"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    var_9 = var_8.__eq__(other=var_5)
    var_10 = -1195
    assert var_10 == -1195
    var_11 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_10,
        sources_succeeded=var_9,
        sources_failed=set(),
        total_extracted=var_8,
        duplicates_skipped=var_5,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_10,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_4,
    )
    assert isinstance(var_11, data_collection_.CollectionResult)
    assert var_11.sources_evaluated == "@a}KM2P.Ps"
    assert var_11.sources_processed == -1195
    assert var_11.sources_failed == set()
    assert isinstance(var_11.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_11.new_records_collected == (1234 + 3420.55j)
    assert var_11.records_persisted == -1195
    assert var_11.target_csv_path == (-491.949 - 546.2088j)
    assert var_11.collected_at == ""
    assert var_11.source_statuses == []
    assert var_11.collected_records == []
    var_11.__eq__(other=[])
    var_13 = ""
    assert var_13 == ""
    var_14 = data_collection_.format_collection_report
    var_15 = "\nEditing '"
    assert var_15 == "\nEditing '"
    var_16 = "eO"
    assert var_16 == "eO"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_13, source_name=var_14, source_type=var_15, status=var_16
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_id == ""
    assert var_17.source_type == "\nEditing '"
    assert var_17.status == "eO"
    assert var_17.extracted_count == 0
    assert var_17.new_count == 0
    assert var_17.duplicates_skipped == 0
    assert var_17.error_message == ""
    var_17.__eq__(other=var_14)
    var_19 = False
    assert var_19 is False
    var_20 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_19
    )
    var_21 = data_collection_.deduplicate_property_records(new_records=var_20)
    var_23 = var_21[1]
    assert var_23 == 0
    var_24 = False
    assert var_24 is False
    var_25 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_24
    )
    var_26 = data_collection_.deduplicate_property_records(new_records=var_25)
    var_28 = var_26[1]
    assert var_28 == 0
    var_29 = "city_EH_MOCK_COLLECT__none"
    assert var_29 == "city_EH_MOCK_COLLECT__none"
    var_30 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=var_29,
        source_type=var_26,
        status=var_30,
        duplicates_skipped=var_24,
    )
    assert isinstance(var_31, data_collection_.SourceCollectionStatus)
    assert var_31.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_31.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_31.source_type == ([], 0)
    assert var_31.extracted_count == 0
    assert var_31.new_count == 0
    assert var_31.duplicates_skipped is False
    assert var_31.error_message == ""
    var_32 = "@5>6a\t';Jtp*!4gh7w"
    assert var_32 == "@5>6a\t';Jtp*!4gh7w"
    var_33 = lambda *args, **kwargs: 10000
    var_34 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_32,
        source_type=var_33,
        status=var_32,
    )
    assert isinstance(var_34, data_collection_.SourceCollectionStatus)
    assert var_34.source_id == (-2268.957765 + 243.358j)
    assert var_34.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_34.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_34.extracted_count == 0
    assert var_34.new_count == 0
    assert var_34.duplicates_skipped == 0
    assert var_34.error_message == ""
    var_35 = False
    assert var_35 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_35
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
    assert var_37.html_records == []
    var_38 = "@5>6a\t';Jtp*!4gh7w"
    assert var_38 == "@5>6a\t';Jtp*!4gh7w"
    var_39 = lambda *args, **kwargs: 10000
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_38,
        source_type=var_39,
        status=var_38,
    )
    assert isinstance(var_40, data_collection_.SourceCollectionStatus)
    assert var_40.source_id == (-2268.957765 + 243.358j)
    assert var_40.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_40.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_40.extracted_count == 0
    assert var_40.new_count == 0
    assert var_40.duplicates_skipped == 0
    assert var_40.error_message == ""
    data_collection_.generate_mock_collected_properties()
    data_collection_.import_csv_properties(file_path=var_38)


@pytest.mark.xfail(strict=True)
def test_73():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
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
    var_6 = False
    assert var_6 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_6
    )
    var_8 = ""
    assert var_8 == ""
    var_9 = data_collection_.format_collection_report
    var_10 = "\nEditing '"
    assert var_10 == "\nEditing '"
    var_11 = "eO"
    assert var_11 == "eO"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_8, source_name=var_9, source_type=var_10, status=var_11
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == ""
    assert var_12.source_type == "\nEditing '"
    assert var_12.status == "eO"
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_12.__eq__(other=var_9)
    var_14 = "@5>6a\t';Jtp*!4gh7w"
    assert var_14 == "@5>6a\t';Jtp*!4gh7w"
    var_15 = lambda *args, **kwargs: 10000
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_14,
        source_type=var_15,
        status=var_14,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_id == (-2268.957765 + 243.358j)
    assert var_16.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped == 0
    assert var_16.error_message == ""
    var_17 = "@5>6a\t';Jtp*!4gh7w"
    assert var_17 == "@5>6a\t';Jtp*!4gh7w"
    var_18 = lambda *args, **kwargs: 10000
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_17,
        source_type=var_18,
        status=var_17,
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_id == (-2268.957765 + 243.358j)
    assert var_19.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_19.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped == 0
    assert var_19.error_message == ""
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
    var_21 = False
    assert var_21 is False
    var_22 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_21
    )
    var_23 = data_collection_.deduplicate_property_records(new_records=var_22)
    var_25 = var_23[1]
    assert var_25 == 0
    var_26 = "city_EH_MOCK_COLLECT__none"
    assert var_26 == "city_EH_MOCK_COLLECT__none"
    var_27 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_26,
        source_name=var_26,
        source_type=var_23,
        status=var_27,
        duplicates_skipped=var_21,
    )
    assert isinstance(var_28, data_collection_.SourceCollectionStatus)
    assert var_28.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_28.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_28.source_type == ([], 0)
    assert var_28.extracted_count == 0
    assert var_28.new_count == 0
    assert var_28.duplicates_skipped is False
    assert var_28.error_message == ""
    var_29 = ""
    assert var_29 == ""
    var_30 = data_collection_.format_collection_report
    var_31 = "\nEditing '"
    assert var_31 == "\nEditing '"
    var_32 = "eO"
    assert var_32 == "eO"
    var_33 = data_collection_.SourceCollectionStatus(
        source_id=var_29, source_name=var_30, source_type=var_31, status=var_32
    )
    assert isinstance(var_33, data_collection_.SourceCollectionStatus)
    assert var_33.source_id == ""
    assert var_33.source_type == "\nEditing '"
    assert var_33.status == "eO"
    assert var_33.extracted_count == 0
    assert var_33.new_count == 0
    assert var_33.duplicates_skipped == 0
    assert var_33.error_message == ""
    var_34 = var_33.__eq__(other=var_30)
    var_35 = -1195
    assert var_35 == -1195
    var_36 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_35,
        sources_succeeded=var_34,
        sources_failed=set(),
        total_extracted=var_33,
        duplicates_skipped=var_30,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_35,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_29,
    )
    assert isinstance(var_36, data_collection_.CollectionResult)
    assert var_36.sources_evaluated == "@a}KM2P.Ps"
    assert var_36.sources_processed == -1195
    assert var_36.sources_failed == set()
    assert isinstance(var_36.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_36.new_records_collected == (1234 + 3420.55j)
    assert var_36.records_persisted == -1195
    assert var_36.target_csv_path == (-491.949 - 546.2088j)
    assert var_36.collected_at == ""
    assert var_36.source_statuses == []
    assert var_36.collected_records == []
    var_36.__eq__(other=[])
    data_collection_.deduplicate_property_records(
        new_records=["studio.studio"], existing_records={False}, ignored_urls=()
    )


def test_74():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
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
    var_3 = "@5>6a\t';Jtp*!4gh7w"
    assert var_3 == "@5>6a\t';Jtp*!4gh7w"
    var_4 = lambda *args, **kwargs: 10000
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_3,
        source_type=var_4,
        status=var_3,
    )
    assert isinstance(var_5, data_collection_.SourceCollectionStatus)
    assert var_5.source_id == (-2268.957765 + 243.358j)
    assert var_5.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_5.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_5.extracted_count == 0
    assert var_5.new_count == 0
    assert var_5.duplicates_skipped == 0
    assert var_5.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_2.handle_data(data=True)


@pytest.mark.xfail(strict=True)
def test_75():
    data_collection_.run_automated_collection(
        min_reliability=4,
        source_type="studio.ensuite",
        fetch_fn=False,
        timeout=(
            "townhousenAutomatically collect property records from configured data sources.n0",
        ),
    )


@pytest.mark.xfail(strict=True)
def test_76():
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
    var_1 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.deduplicate_property_records(new_records=var_1)
    var_4 = var_2[1]
    assert var_4 == 0
    var_5 = ""
    assert var_5 == ""
    var_6 = data_collection_.format_collection_report
    var_7 = "\nEditing '"
    assert var_7 == "\nEditing '"
    var_8 = "eO"
    assert var_8 == "eO"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_5, source_name=var_6, source_type=var_7, status=var_8
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_id == ""
    assert var_9.source_type == "\nEditing '"
    assert var_9.status == "eO"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_10 = var_9.__eq__(other=var_6)
    var_11 = -1195
    assert var_11 == -1195
    var_12 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_11,
        sources_succeeded=var_10,
        sources_failed=set(),
        total_extracted=var_9,
        duplicates_skipped=var_6,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_11,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_5,
    )
    assert isinstance(var_12, data_collection_.CollectionResult)
    assert var_12.sources_evaluated == "@a}KM2P.Ps"
    assert var_12.sources_processed == -1195
    assert var_12.sources_failed == set()
    assert isinstance(var_12.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_12.new_records_collected == (1234 + 3420.55j)
    assert var_12.records_persisted == -1195
    assert var_12.target_csv_path == (-491.949 - 546.2088j)
    assert var_12.collected_at == ""
    assert var_12.source_statuses == []
    assert var_12.collected_records == []
    var_12.__eq__(other=[])
    var_14 = False
    assert var_14 is False
    var_15 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_14
    )
    var_16 = data_collection_.deduplicate_property_records(new_records=var_15)
    var_18 = var_16[1]
    assert var_18 == 0
    var_19 = "city_EH_MOCK_COLLECT__none"
    assert var_19 == "city_EH_MOCK_COLLECT__none"
    var_20 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=var_19,
        source_type=var_16,
        status=var_20,
        duplicates_skipped=var_14,
    )
    assert isinstance(var_21, data_collection_.SourceCollectionStatus)
    assert var_21.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_21.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_21.source_type == ([], 0)
    assert var_21.extracted_count == 0
    assert var_21.new_count == 0
    assert var_21.duplicates_skipped is False
    assert var_21.error_message == ""
    var_22 = False
    assert var_22 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_22
    )
    data_collection_.extract_collected_property_prices()


@pytest.mark.xfail(strict=True)
def test_77():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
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
    var_4.__eq__(other=complex(3789.7071, 479.52))
    var_8 = False
    assert var_8 is False
    data_collection_.extract_collected_property_locations(persist=var_8)


@pytest.mark.xfail(strict=True)
def test_78():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []
    var_4 = "!>"
    assert var_4 == "!>"
    var_3.handle_data(data=var_4)
    var_6 = ""
    assert var_6 == ""
    var_7 = data_collection_.format_collection_report
    var_8 = "\nEditing '"
    assert var_8 == "\nEditing '"
    var_9 = "eO"
    assert var_9 == "eO"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_6, source_name=var_7, source_type=var_8, status=var_9
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == ""
    assert var_10.source_type == "\nEditing '"
    assert var_10.status == "eO"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    var_11 = var_10.__eq__(other=var_7)
    var_12 = -1195
    assert var_12 == -1195
    var_13 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_12,
        sources_succeeded=var_11,
        sources_failed=set(),
        total_extracted=var_10,
        duplicates_skipped=var_7,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_12,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_6,
    )
    assert isinstance(var_13, data_collection_.CollectionResult)
    assert var_13.sources_evaluated == "@a}KM2P.Ps"
    assert var_13.sources_processed == -1195
    assert var_13.sources_failed == set()
    assert isinstance(var_13.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_13.new_records_collected == (1234 + 3420.55j)
    assert var_13.records_persisted == -1195
    assert var_13.target_csv_path == (-491.949 - 546.2088j)
    assert var_13.collected_at == ""
    assert var_13.source_statuses == []
    assert var_13.collected_records == []
    var_13.__eq__(other=[])
    var_15 = "@5>6a\t';Jtp*!4gh7w"
    assert var_15 == "@5>6a\t';Jtp*!4gh7w"
    var_16 = lambda *args, **kwargs: 10000
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_15,
        source_type=var_16,
        status=var_15,
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_id == (-2268.957765 + 243.358j)
    assert var_17.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_17.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_17.extracted_count == 0
    assert var_17.new_count == 0
    assert var_17.duplicates_skipped == 0
    assert var_17.error_message == ""
    var_18 = "@5>6a\t';Jtp*!4gh7w"
    assert var_18 == "@5>6a\t';Jtp*!4gh7w"
    var_19 = lambda *args, **kwargs: 10000
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_18,
        source_type=var_19,
        status=var_18,
    )
    assert isinstance(var_20, data_collection_.SourceCollectionStatus)
    assert var_20.source_id == (-2268.957765 + 243.358j)
    assert var_20.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_20.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_20.extracted_count == 0
    assert var_20.new_count == 0
    assert var_20.duplicates_skipped == 0
    assert var_20.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_22 = False
    assert var_22 is False
    var_23 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_22
    )
    var_24 = data_collection_.deduplicate_property_records(new_records=var_23)
    var_26 = var_24[1]
    assert var_26 == 0
    var_27 = "city_EH_MOCK_COLLECT__none"
    assert var_27 == "city_EH_MOCK_COLLECT__none"
    var_28 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_27,
        source_name=var_27,
        source_type=var_24,
        status=var_28,
        duplicates_skipped=var_22,
    )
    assert isinstance(var_29, data_collection_.SourceCollectionStatus)
    assert var_29.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_29.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_29.source_type == ([], 0)
    assert var_29.extracted_count == 0
    assert var_29.new_count == 0
    assert var_29.duplicates_skipped is False
    assert var_29.error_message == ""
    data_collection_.run_automated_collection(target_csv_path=var_26)


def test_79():
    var_0 = 3547
    assert var_0 == 3547
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 723
    assert var_1 == 723
    var_2 = 4
    assert var_2 == 4
    with pytest.raises(InvalidSourceDataError):
        data_collection_.DataSource.from_dict(data=None)


@pytest.mark.xfail(strict=True)
def test_80():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=var_1)
    var_6 = ""
    assert var_6 == ""
    var_7 = data_collection_.format_collection_report
    var_8 = "\nEditing '"
    assert var_8 == "\nEditing '"
    var_9 = "eO"
    assert var_9 == "eO"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_6, source_name=var_7, source_type=var_8, status=var_9
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == ""
    assert var_10.source_type == "\nEditing '"
    assert var_10.status == "eO"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    var_11 = var_10.__eq__(other=var_7)
    var_12 = -1195
    assert var_12 == -1195
    var_13 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_12,
        sources_succeeded=var_11,
        sources_failed=set(),
        total_extracted=var_10,
        duplicates_skipped=var_7,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_12,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_6,
    )
    assert isinstance(var_13, data_collection_.CollectionResult)
    assert var_13.sources_evaluated == "@a}KM2P.Ps"
    assert var_13.sources_processed == -1195
    assert var_13.sources_failed == set()
    assert isinstance(var_13.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_13.new_records_collected == (1234 + 3420.55j)
    assert var_13.records_persisted == -1195
    assert var_13.target_csv_path == (-491.949 - 546.2088j)
    assert var_13.collected_at == ""
    assert var_13.source_statuses == []
    assert var_13.collected_records == []
    var_13.__eq__(other=[])
    var_15 = "@5>6a\t';Jtp*!4gh7w"
    assert var_15 == "@5>6a\t';Jtp*!4gh7w"
    var_16 = lambda *args, **kwargs: 10000
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_15,
        source_type=var_16,
        status=var_15,
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_id == (-2268.957765 + 243.358j)
    assert var_17.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_17.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_17.extracted_count == 0
    assert var_17.new_count == 0
    assert var_17.duplicates_skipped == 0
    assert var_17.error_message == ""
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
    var_19 = "!>"
    assert var_19 == "!>"
    var_18.handle_data(data=var_19)
    data_collection_.format_collection_report(result=var_0)


def test_81():
    var_0 = data_collection_.get_reliable_sources
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_0)
    var_2 = ""
    assert var_2 == ""
    var_3 = data_collection_.format_collection_report
    var_4 = "\nEditing '"
    assert var_4 == "\nEditing '"
    var_5 = "eO"
    assert var_5 == "eO"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_2, source_name=var_3, source_type=var_4, status=var_5
    )
    assert isinstance(var_6, data_collection_.SourceCollectionStatus)
    assert var_6.source_id == ""
    assert var_6.source_type == "\nEditing '"
    assert var_6.status == "eO"
    assert var_6.extracted_count == 0
    assert var_6.new_count == 0
    assert var_6.duplicates_skipped == 0
    assert var_6.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6.__eq__(other=var_3)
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
    var_6.__eq__(other=complex(3789.7071, 479.52))
    var_10 = "@5>6a\t';Jtp*!4gh7w"
    assert var_10 == "@5>6a\t';Jtp*!4gh7w"
    var_11 = lambda *args, **kwargs: 10000
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_10,
        source_type=var_11,
        status=var_10,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == (-2268.957765 + 243.358j)
    assert var_12.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""
    var_13 = ""
    assert var_13 == ""
    var_14 = data_collection_.format_collection_report
    var_15 = "\nEditing '"
    assert var_15 == "\nEditing '"
    var_16 = "eO"
    assert var_16 == "eO"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_13, source_name=var_14, source_type=var_15, status=var_16
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_id == ""
    assert var_17.source_type == "\nEditing '"
    assert var_17.status == "eO"
    assert var_17.extracted_count == 0
    assert var_17.new_count == 0
    assert var_17.duplicates_skipped == 0
    assert var_17.error_message == ""
    var_18 = var_17.__eq__(other=var_14)
    var_19 = -1195
    assert var_19 == -1195
    var_20 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_19,
        sources_succeeded=var_18,
        sources_failed=set(),
        total_extracted=var_17,
        duplicates_skipped=var_14,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_19,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_13,
    )
    assert isinstance(var_20, data_collection_.CollectionResult)
    assert var_20.sources_evaluated == "@a}KM2P.Ps"
    assert var_20.sources_processed == -1195
    assert var_20.sources_failed == set()
    assert isinstance(var_20.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_20.new_records_collected == (1234 + 3420.55j)
    assert var_20.records_persisted == -1195
    assert var_20.target_csv_path == (-491.949 - 546.2088j)
    assert var_20.collected_at == ""
    assert var_20.source_statuses == []
    assert var_20.collected_records == []
    var_20.__eq__(other=[])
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
    var_20.__eq__(
        other={"  [MISSING] Row #": -95, "New source type (": 2, " in '": False}
    )


@pytest.mark.xfail(strict=True)
def test_82():
    data_collection_.collect_from_csv_source(source=-5629)


@pytest.mark.xfail(strict=True)
def test_83():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = False
    assert var_2 is False
    var_3 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_2
    )
    var_4 = data_collection_.deduplicate_property_records(new_records=var_3)
    var_6 = var_4[1]
    assert var_6 == 0
    var_7 = "@5>6a\t';Jtp*!4gh7w"
    assert var_7 == "@5>6a\t';Jtp*!4gh7w"
    var_8 = lambda *args, **kwargs: 10000
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_7,
        source_type=var_8,
        status=var_7,
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_id == (-2268.957765 + 243.358j)
    assert var_9.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_9.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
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
    var_11 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_11)
    var_13 = "@5>6a\t';Jtp*!4gh7w"
    assert var_13 == "@5>6a\t';Jtp*!4gh7w"
    var_14 = lambda *args, **kwargs: 10000
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_13,
        source_type=var_14,
        status=var_13,
    )
    assert isinstance(var_15, data_collection_.SourceCollectionStatus)
    assert var_15.source_id == (-2268.957765 + 243.358j)
    assert var_15.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_15.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_15.extracted_count == 0
    assert var_15.new_count == 0
    assert var_15.duplicates_skipped == 0
    assert var_15.error_message == ""
    var_16 = False
    assert var_16 is False
    data_collection_.run_automated_collection(
        manager=None, deduplicate=var_16, fetch_fn=var_15
    )
    var_18 = ""
    assert var_18 == ""
    var_19 = data_collection_.format_collection_report
    var_20 = "\nEditing '"
    assert var_20 == "\nEditing '"
    var_21 = "eO"
    assert var_21 == "eO"
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_18, source_name=var_19, source_type=var_20, status=var_21
    )
    assert isinstance(var_22, data_collection_.SourceCollectionStatus)
    assert var_22.source_id == ""
    assert var_22.source_type == "\nEditing '"
    assert var_22.status == "eO"
    assert var_22.extracted_count == 0
    assert var_22.new_count == 0
    assert var_22.duplicates_skipped == 0
    assert var_22.error_message == ""
    var_22.__eq__(other=var_19)
    var_24 = "@5>6a\t';Jtp*!4gh7w"
    assert var_24 == "@5>6a\t';Jtp*!4gh7w"
    var_25 = lambda *args, **kwargs: 10000
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_24,
        source_type=var_25,
        status=var_24,
    )
    assert isinstance(var_26, data_collection_.SourceCollectionStatus)
    assert var_26.source_id == (-2268.957765 + 243.358j)
    assert var_26.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_26.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_26.extracted_count == 0
    assert var_26.new_count == 0
    assert var_26.duplicates_skipped == 0
    assert var_26.error_message == ""
    data_collection_.generate_mock_collected_properties()
    data_collection_.collect_from_registered_sources(
        min_reliability=[], target_csv_path=None
    )


@pytest.mark.xfail(strict=True)
def test_84():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = False
    assert var_3 is False
    var_4 = data_collection_.run_automated_collection(
        manager=None, deduplicate=var_3, fetch_fn=var_2
    )
    var_5 = "@5>6a\t';Jtp*!4gh7w"
    assert var_5 == "@5>6a\t';Jtp*!4gh7w"
    var_6 = lambda *args, **kwargs: 10000
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_5,
        source_type=var_6,
        status=var_5,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_id == (-2268.957765 + 243.358j)
    assert var_7.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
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
    var_9 = "!>"
    assert var_9 == "!>"
    var_8.handle_data(data=var_9)
    var_11 = "@5>6a\t';Jtp*!4gh7w"
    assert var_11 == "@5>6a\t';Jtp*!4gh7w"
    var_12 = lambda *args, **kwargs: 10000
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_11,
        source_type=var_12,
        status=var_11,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_id == (-2268.957765 + 243.358j)
    assert var_13.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    assert var_13.error_message == ""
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
    var_15 = ""
    assert var_15 == ""
    var_16 = data_collection_.format_collection_report
    var_17 = "\nEditing '"
    assert var_17 == "\nEditing '"
    var_18 = "eO"
    assert var_18 == "eO"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_15, source_name=var_16, source_type=var_17, status=var_18
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_id == ""
    assert var_19.source_type == "\nEditing '"
    assert var_19.status == "eO"
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped == 0
    assert var_19.error_message == ""
    var_19.__eq__(other=var_16)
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
    var_19.__eq__(other=complex(3789.7071, 479.52))
    data_collection_.deduplicate_property_records(
        new_records=var_4, existing_records=None
    )


@pytest.mark.xfail(strict=True)
def test_85():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = "@5>6a\t';Jtp*!4gh7w"
    assert var_2 == "@5>6a\t';Jtp*!4gh7w"
    var_3 = lambda *args, **kwargs: 10000
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_2,
        source_type=var_3,
        status=var_2,
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == (-2268.957765 + 243.358j)
    assert var_4.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_4.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = False
    assert var_5 is False
    var_6 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_5
    )
    var_7 = data_collection_.deduplicate_property_records(new_records=var_6)
    var_9 = var_7[1]
    assert var_9 == 0
    var_10 = "@5>6a\t';Jtp*!4gh7w"
    assert var_10 == "@5>6a\t';Jtp*!4gh7w"
    var_11 = lambda *args, **kwargs: 10000
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_10,
        source_type=var_11,
        status=var_10,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == (-2268.957765 + 243.358j)
    assert var_12.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""
    data_collection_.generate_mock_collected_properties()
    var_14 = ""
    assert var_14 == ""
    var_15 = data_collection_.format_collection_report
    var_16 = "\nEditing '"
    assert var_16 == "\nEditing '"
    var_17 = "eO"
    assert var_17 == "eO"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_14, source_name=var_15, source_type=var_16, status=var_17
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_id == ""
    assert var_18.source_type == "\nEditing '"
    assert var_18.status == "eO"
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped == 0
    assert var_18.error_message == ""
    var_18.__eq__(other=var_15)
    var_20 = ""
    assert var_20 == ""
    var_21 = data_collection_.format_collection_report
    var_22 = "\nEditing '"
    assert var_22 == "\nEditing '"
    var_23 = "eO"
    assert var_23 == "eO"
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_20, source_name=var_21, source_type=var_22, status=var_23
    )
    assert isinstance(var_24, data_collection_.SourceCollectionStatus)
    assert var_24.source_id == ""
    assert var_24.source_type == "\nEditing '"
    assert var_24.status == "eO"
    assert var_24.extracted_count == 0
    assert var_24.new_count == 0
    assert var_24.duplicates_skipped == 0
    assert var_24.error_message == ""
    var_24.__eq__(other=var_21)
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
    var_24.__eq__(other=complex(3789.7071, 479.52))
    var_28 = "@5>6a\t';Jtp*!4gh7w"
    assert var_28 == "@5>6a\t';Jtp*!4gh7w"
    var_29 = lambda *args, **kwargs: 10000
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_28,
        source_type=var_29,
        status=var_28,
    )
    assert isinstance(var_30, data_collection_.SourceCollectionStatus)
    assert var_30.source_id == (-2268.957765 + 243.358j)
    assert var_30.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_30.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_30.extracted_count == 0
    assert var_30.new_count == 0
    assert var_30.duplicates_skipped == 0
    assert var_30.error_message == ""
    var_31 = False
    assert var_31 is False
    data_collection_.run_automated_collection(
        manager=None, deduplicate=var_31, fetch_fn=var_30
    )
    var_33 = "@5>6a\t';Jtp*!4gh7w"
    assert var_33 == "@5>6a\t';Jtp*!4gh7w"
    var_34 = lambda *args, **kwargs: 10000
    var_35 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_33,
        source_type=var_34,
        status=var_33,
    )
    assert isinstance(var_35, data_collection_.SourceCollectionStatus)
    assert var_35.source_id == (-2268.957765 + 243.358j)
    assert var_35.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_35.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_35.extracted_count == 0
    assert var_35.new_count == 0
    assert var_35.duplicates_skipped == 0
    assert var_35.error_message == ""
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
    var_38 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_38)
    var_26.handle_endtag(tag=var_38)


@pytest.mark.xfail(strict=True)
def test_86():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = "@5>6a\t';Jtp*!4gh7w"
    assert var_2 == "@5>6a\t';Jtp*!4gh7w"
    var_3 = lambda *args, **kwargs: 10000
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_2,
        source_type=var_3,
        status=var_2,
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == (-2268.957765 + 243.358j)
    assert var_4.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_4.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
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
    var_6 = "!>"
    assert var_6 == "!>"
    var_5.handle_data(data=var_6)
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
    var_9 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_9)
    var_11 = "@5>6a\t';Jtp*!4gh7w"
    assert var_11 == "@5>6a\t';Jtp*!4gh7w"
    var_12 = lambda *args, **kwargs: 10000
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_11,
        source_type=var_12,
        status=var_11,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_id == (-2268.957765 + 243.358j)
    assert var_13.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    assert var_13.error_message == ""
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
    var_15 = "!>"
    assert var_15 == "!>"
    var_14.handle_data(data=var_15)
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
    var_18 = False
    assert var_18 is False
    data_collection_.fetch_raw_collected_data(
        manager=var_11, include_registered_csv_sources=var_18
    )
    var_20 = False
    assert var_20 is False
    var_21 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_20
    )
    var_22 = data_collection_.deduplicate_property_records(new_records=var_21)
    var_24 = var_22[1]
    assert var_24 == 0
    var_25 = "city_EH_MOCK_COLLECT__none"
    assert var_25 == "city_EH_MOCK_COLLECT__none"
    var_26 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name=var_25,
        source_type=var_22,
        status=var_26,
        duplicates_skipped=var_20,
    )
    assert isinstance(var_27, data_collection_.SourceCollectionStatus)
    assert var_27.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_27.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_27.source_type == ([], 0)
    assert var_27.extracted_count == 0
    assert var_27.new_count == 0
    assert var_27.duplicates_skipped is False
    assert var_27.error_message == ""
    var_28 = ""
    assert var_28 == ""
    var_29 = data_collection_.format_collection_report
    var_30 = "\nEditing '"
    assert var_30 == "\nEditing '"
    var_31 = "eO"
    assert var_31 == "eO"
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_28, source_name=var_29, source_type=var_30, status=var_31
    )
    assert isinstance(var_32, data_collection_.SourceCollectionStatus)
    assert var_32.source_id == ""
    assert var_32.source_type == "\nEditing '"
    assert var_32.status == "eO"
    assert var_32.extracted_count == 0
    assert var_32.new_count == 0
    assert var_32.duplicates_skipped == 0
    assert var_32.error_message == ""
    var_32.__eq__(other=var_29)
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
    var_32.__eq__(other=complex(3789.7071, 479.52))
    var_36 = ""
    assert var_36 == ""
    var_37 = data_collection_.format_collection_report
    var_38 = "\nEditing '"
    assert var_38 == "\nEditing '"
    var_39 = "eO"
    assert var_39 == "eO"
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=var_36, source_name=var_37, source_type=var_38, status=var_39
    )
    assert isinstance(var_40, data_collection_.SourceCollectionStatus)
    assert var_40.source_id == ""
    assert var_40.source_type == "\nEditing '"
    assert var_40.status == "eO"
    assert var_40.extracted_count == 0
    assert var_40.new_count == 0
    assert var_40.duplicates_skipped == 0
    assert var_40.error_message == ""
    var_40.__eq__(other=var_37)
    data_collection_.collect_from_csv_source(source=var_20)


@pytest.mark.xfail(strict=True)
def test_87():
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
    var_1 = False
    assert var_1 is False
    var_2 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_1
    )
    var_3 = data_collection_.deduplicate_property_records(new_records=var_2)
    var_5 = var_3[1]
    assert var_5 == 0
    var_6 = ""
    assert var_6 == ""
    var_7 = data_collection_.format_collection_report
    var_8 = "\nEditing '"
    assert var_8 == "\nEditing '"
    var_9 = "eO"
    assert var_9 == "eO"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_6, source_name=var_7, source_type=var_8, status=var_9
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == ""
    assert var_10.source_type == "\nEditing '"
    assert var_10.status == "eO"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_10.__eq__(other=var_7)
    var_12 = False
    assert var_12 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_12
    )
    var_14 = "@5>6a\t';Jtp*!4gh7w"
    assert var_14 == "@5>6a\t';Jtp*!4gh7w"
    var_15 = lambda *args, **kwargs: 10000
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_14,
        source_type=var_15,
        status=var_14,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_id == (-2268.957765 + 243.358j)
    assert var_16.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped == 0
    assert var_16.error_message == ""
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
    var_18 = "!>"
    assert var_18 == "!>"
    var_17.handle_data(data=var_18)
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
    var_21 = False
    assert var_21 is False
    data_collection_.fetch_raw_collected_data(
        manager=var_14, include_registered_csv_sources=var_21
    )
    var_23 = ""
    assert var_23 == ""
    var_24 = data_collection_.format_collection_report
    var_25 = "\nEditing '"
    assert var_25 == "\nEditing '"
    var_26 = "eO"
    assert var_26 == "eO"
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_23, source_name=var_24, source_type=var_25, status=var_26
    )
    assert isinstance(var_27, data_collection_.SourceCollectionStatus)
    assert var_27.source_id == ""
    assert var_27.source_type == "\nEditing '"
    assert var_27.status == "eO"
    assert var_27.extracted_count == 0
    assert var_27.new_count == 0
    assert var_27.duplicates_skipped == 0
    assert var_27.error_message == ""
    var_27.__eq__(other=var_24)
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
    var_27.__eq__(other=complex(3789.7071, 479.52))
    data_collection_.run_automated_collection(
        manager=(True, 'Zd"JDxP8~5URJG'), source_type=b"\x1c\xa51\xf2r\xd2"
    )


@pytest.mark.xfail(strict=True)
def test_88():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []
    var_4 = "!>"
    assert var_4 == "!>"
    var_3.handle_data(data=var_4)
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
    var_7 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_7)
    var_9 = "@5>6a\t';Jtp*!4gh7w"
    assert var_9 == "@5>6a\t';Jtp*!4gh7w"
    var_10 = lambda *args, **kwargs: 10000
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_9,
        source_type=var_10,
        status=var_9,
    )
    assert isinstance(var_11, data_collection_.SourceCollectionStatus)
    assert var_11.source_id == (-2268.957765 + 243.358j)
    assert var_11.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_11.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_11.extracted_count == 0
    assert var_11.new_count == 0
    assert var_11.duplicates_skipped == 0
    assert var_11.error_message == ""
    var_12 = False
    assert var_12 is False
    data_collection_.run_automated_collection(
        manager=None, deduplicate=var_12, fetch_fn=var_11
    )
    var_14 = "@5>6a\t';Jtp*!4gh7w"
    assert var_14 == "@5>6a\t';Jtp*!4gh7w"
    var_15 = lambda *args, **kwargs: 10000
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_14,
        source_type=var_15,
        status=var_14,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_id == (-2268.957765 + 243.358j)
    assert var_16.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped == 0
    assert var_16.error_message == ""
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
    var_18 = "!>"
    assert var_18 == "!>"
    var_17.handle_data(data=var_18)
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
    var_21 = False
    assert var_21 is False
    data_collection_.fetch_raw_collected_data(
        manager=var_14, include_registered_csv_sources=var_21
    )
    var_23 = False
    assert var_23 is False
    var_24 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_23
    )
    var_25 = data_collection_.deduplicate_property_records(new_records=var_24)
    var_27 = var_25[1]
    assert var_27 == 0
    var_28 = "city_EH_MOCK_COLLECT__none"
    assert var_28 == "city_EH_MOCK_COLLECT__none"
    var_29 = lambda *args, **kwargs: [
        True,
        ")...data_sources_.Type [.Property records must be provided as a list of mappings.",
        -2316,
    ]
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name=var_28,
        source_type=var_25,
        status=var_29,
        duplicates_skipped=var_23,
    )
    assert isinstance(var_30, data_collection_.SourceCollectionStatus)
    assert var_30.source_id == "city_EH_MOCK_COLLECT__none"
    assert var_30.source_name == "city_EH_MOCK_COLLECT__none"
    assert var_30.source_type == ([], 0)
    assert var_30.extracted_count == 0
    assert var_30.new_count == 0
    assert var_30.duplicates_skipped is False
    assert var_30.error_message == ""
    var_31 = False
    assert var_31 is False
    var_32 = data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_31
    )
    var_33 = data_collection_.deduplicate_property_records(new_records=var_32)
    var_35 = var_33[1]
    assert var_35 == 0
    var_36 = "@5>6a\t';Jtp*!4gh7w"
    assert var_36 == "@5>6a\t';Jtp*!4gh7w"
    var_37 = lambda *args, **kwargs: 10000
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_36,
        source_type=var_37,
        status=var_36,
    )
    assert isinstance(var_38, data_collection_.SourceCollectionStatus)
    assert var_38.source_id == (-2268.957765 + 243.358j)
    assert var_38.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_38.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_38.extracted_count == 0
    assert var_38.new_count == 0
    assert var_38.duplicates_skipped == 0
    assert var_38.error_message == ""
    var_39 = ""
    assert var_39 == ""
    var_40 = data_collection_.format_collection_report
    var_41 = "\nEditing '"
    assert var_41 == "\nEditing '"
    var_42 = "eO"
    assert var_42 == "eO"
    var_43 = data_collection_.SourceCollectionStatus(
        source_id=var_39, source_name=var_40, source_type=var_41, status=var_42
    )
    assert isinstance(var_43, data_collection_.SourceCollectionStatus)
    assert var_43.source_id == ""
    assert var_43.source_type == "\nEditing '"
    assert var_43.status == "eO"
    assert var_43.extracted_count == 0
    assert var_43.new_count == 0
    assert var_43.duplicates_skipped == 0
    assert var_43.error_message == ""
    var_43.__eq__(other=var_40)
    var_45 = data_collection_._PropertyHtmlParser()
    assert isinstance(var_45, data_collection_._PropertyHtmlParser)
    assert var_45.convert_charrefs is True
    assert var_45.scripting is False
    assert var_45.rawdata == ""
    assert var_45.lasttag == "???"
    assert var_45.interesting == re.compile("[&<]")
    assert var_45.cdata_elem is None
    assert var_45.lineno == 1
    assert var_45.offset == 0
    assert var_45.json_ld_blocks == []
    assert var_45.html_records == []
    var_43.__eq__(other=complex(3789.7071, 479.52))
    var_47 = ""
    assert var_47 == ""
    var_48 = data_collection_.format_collection_report
    var_49 = "\nEditing '"
    assert var_49 == "\nEditing '"
    var_50 = "eO"
    assert var_50 == "eO"
    var_51 = data_collection_.SourceCollectionStatus(
        source_id=var_47, source_name=var_48, source_type=var_49, status=var_50
    )
    assert isinstance(var_51, data_collection_.SourceCollectionStatus)
    assert var_51.source_id == ""
    assert var_51.source_type == "\nEditing '"
    assert var_51.status == "eO"
    assert var_51.extracted_count == 0
    assert var_51.new_count == 0
    assert var_51.duplicates_skipped == 0
    assert var_51.error_message == ""
    var_52 = var_51.__eq__(other=var_48)
    var_53 = -1195
    assert var_53 == -1195
    var_54 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_53,
        sources_succeeded=var_52,
        sources_failed=set(),
        total_extracted=var_51,
        duplicates_skipped=var_48,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_53,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_47,
    )
    assert isinstance(var_54, data_collection_.CollectionResult)
    assert var_54.sources_evaluated == "@a}KM2P.Ps"
    assert var_54.sources_processed == -1195
    assert var_54.sources_failed == set()
    assert isinstance(var_54.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_54.new_records_collected == (1234 + 3420.55j)
    assert var_54.records_persisted == -1195
    assert var_54.target_csv_path == (-491.949 - 546.2088j)
    assert var_54.collected_at == ""
    assert var_54.source_statuses == []
    assert var_54.collected_records == []
    var_54.__eq__(other=[])
    data_collection_.run_automated_collection(
        min_reliability=var_10,
        source_type=set(),
        target_csv_path=complex(1046.0, -626.805365),
    )


@pytest.mark.xfail(strict=True)
def test_89():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []
    var_4 = False
    assert var_4 is False
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_4
    )
    var_6 = ""
    assert var_6 == ""
    var_7 = data_collection_.format_collection_report
    var_8 = "\nEditing '"
    assert var_8 == "\nEditing '"
    var_9 = "eO"
    assert var_9 == "eO"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_6, source_name=var_7, source_type=var_8, status=var_9
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_id == ""
    assert var_10.source_type == "\nEditing '"
    assert var_10.status == "eO"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    var_10.__eq__(other=var_7)
    data_collection_.extract_collected_property_locations()


@pytest.mark.xfail(strict=True)
def test_90():
    var_0 = "@5>6a\t';Jtp*!4gh7w"
    assert var_0 == "@5>6a\t';Jtp*!4gh7w"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = lambda *args, **kwargs: 10000
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_0,
        source_type=var_1,
        status=var_0,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_id == (-2268.957765 + 243.358j)
    assert var_2.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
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
    assert var_3.html_records == []
    var_4 = "!>"
    assert var_4 == "!>"
    var_3.handle_data(data=var_4)
    var_6 = "@5>6a\t';Jtp*!4gh7w"
    assert var_6 == "@5>6a\t';Jtp*!4gh7w"
    var_7 = lambda *args, **kwargs: 10000
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_6,
        source_type=var_7,
        status=var_6,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_id == (-2268.957765 + 243.358j)
    assert var_8.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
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
    var_10 = True
    assert var_10 is True
    data_collection_.extract_collected_property_locations(persist=var_10)


@pytest.mark.xfail(strict=True)
def test_91():
    var_0 = ""
    assert var_0 == ""
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.format_collection_report
    var_2 = "\nEditing '"
    assert var_2 == "\nEditing '"
    var_3 = "eO"
    assert var_3 == "eO"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_0, source_name=var_1, source_type=var_2, status=var_3
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_id == ""
    assert var_4.source_type == "\nEditing '"
    assert var_4.status == "eO"
    assert var_4.extracted_count == 0
    assert var_4.new_count == 0
    assert var_4.duplicates_skipped == 0
    assert var_4.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5 = var_4.__eq__(other=var_1)
    var_6 = -1195
    assert var_6 == -1195
    var_7 = data_collection_.CollectionResult(
        sources_evaluated="@a}KM2P.Ps",
        sources_processed=var_6,
        sources_succeeded=var_5,
        sources_failed=set(),
        total_extracted=var_4,
        duplicates_skipped=var_1,
        new_records_collected=complex(1234.0, 3420.55),
        records_persisted=var_6,
        target_csv_path=complex(-491.949, -546.2088),
        collected_at=var_0,
    )
    assert isinstance(var_7, data_collection_.CollectionResult)
    assert var_7.sources_evaluated == "@a}KM2P.Ps"
    assert var_7.sources_processed == -1195
    assert var_7.sources_failed == set()
    assert isinstance(var_7.total_extracted, data_collection_.SourceCollectionStatus)
    assert var_7.new_records_collected == (1234 + 3420.55j)
    assert var_7.records_persisted == -1195
    assert var_7.target_csv_path == (-491.949 - 546.2088j)
    assert var_7.collected_at == ""
    assert var_7.source_statuses == []
    assert var_7.collected_records == []
    var_7.__eq__(other=[])
    var_9 = "@5>6a\t';Jtp*!4gh7w"
    assert var_9 == "@5>6a\t';Jtp*!4gh7w"
    var_10 = lambda *args, **kwargs: 10000
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_9,
        source_type=var_10,
        status=var_9,
    )
    assert isinstance(var_11, data_collection_.SourceCollectionStatus)
    assert var_11.source_id == (-2268.957765 + 243.358j)
    assert var_11.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_11.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_11.extracted_count == 0
    assert var_11.new_count == 0
    assert var_11.duplicates_skipped == 0
    assert var_11.error_message == ""
    var_12 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_12)
    var_14 = "@5>6a\t';Jtp*!4gh7w"
    assert var_14 == "@5>6a\t';Jtp*!4gh7w"
    var_15 = lambda *args, **kwargs: 10000
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=complex(-2268.957765, 243.358),
        source_name=var_14,
        source_type=var_15,
        status=var_14,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_id == (-2268.957765 + 243.358j)
    assert var_16.source_name == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.status == "@5>6a\t';Jtp*!4gh7w"
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped == 0
    assert var_16.error_message == ""
    var_17 = False
    assert var_17 is False
    data_collection_.run_automated_collection(
        manager=None, deduplicate=var_17, fetch_fn=var_16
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
    var_19.handle_starttag(tag=var_14, attrs={True})


@pytest.mark.xfail(strict=True)
def test_92():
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
    data_collection_.fetch_raw_collected_data(
        manager=(False, ""), include_registered_csv_sources=var_0
    )
    var_2 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_2)
    var_4 = data_collection_.get_reliable_sources
    data_collection_.fetch_raw_collected_data(include_registered_csv_sources=var_4)
    data_collection_.get_reliable_sources()
    var_7 = ""
    assert var_7 == ""
    var_8 = data_collection_.format_collection_report
    var_9 = "\nEditing '"
    assert var_9 == "\nEditing '"
    var_10 = "eO"
    assert var_10 == "eO"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_7, source_name=var_8, source_type=var_9, status=var_10
    )
    assert isinstance(var_11, data_collection_.SourceCollectionStatus)
    assert var_11.source_id == ""
    assert var_11.source_type == "\nEditing '"
    assert var_11.status == "eO"
    assert var_11.extracted_count == 0
    assert var_11.new_count == 0
    assert var_11.duplicates_skipped == 0
    assert var_11.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_11.__eq__(other=var_8)
    data_collection_.deduplicate_property_records(new_records=complex(-1151.32, 298.28))
