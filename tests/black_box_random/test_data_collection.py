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
    var_0 = -1
    assert var_0 == -1
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 125
    assert var_1 == 125
    var_2 = float
    var_3 = 5
    assert var_3 == 5
    var_4 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_4 == "a\t]e}ghj(b4\r$?MlJ"
    var_5 = "\x0b6H=ToDm e"
    assert var_5 == "\x0b6H=ToDm e"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_1,
        total_extracted=set(),
        duplicates_skipped=var_1,
        new_records_collected=var_2,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == -1
    assert var_6.sources_processed == 125
    assert var_6.sources_failed == 125
    assert var_6.total_extracted == set()
    assert var_6.duplicates_skipped == 125
    assert var_6.records_persisted == 5
    assert var_6.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_6.collected_at == "\x0b6H=ToDm e"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_7 = data_collection_.format_collection_report(result=var_6)
    assert (
        var_7
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )


def test_1():
    var_0 = -1
    assert var_0 == -1
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 125
    assert var_1 == 125
    var_2 = float
    var_3 = 5
    assert var_3 == 5
    var_4 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_4 == "a\t]e}ghj(b4\r$?MlJ"
    var_5 = "\x0b6H=ToDm e"
    assert var_5 == "\x0b6H=ToDm e"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_1,
        total_extracted=set(),
        duplicates_skipped=var_1,
        new_records_collected=var_2,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == -1
    assert var_6.sources_processed == 125
    assert var_6.sources_failed == 125
    assert var_6.total_extracted == set()
    assert var_6.duplicates_skipped == 125
    assert var_6.records_persisted == 5
    assert var_6.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_6.collected_at == "\x0b6H=ToDm e"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_7 = data_collection_.format_collection_report(result=var_6)
    assert (
        var_7
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_6.__eq__(other=True)


def test_2():
    var_0 = -1
    assert var_0 == -1
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 125
    assert var_1 == 125
    var_2 = float
    var_3 = 5
    assert var_3 == 5
    var_4 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_4 == "a\t]e}ghj(b4\r$?MlJ"
    var_5 = "\x0b6H=ToDm e"
    assert var_5 == "\x0b6H=ToDm e"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_1,
        total_extracted=set(),
        duplicates_skipped=var_1,
        new_records_collected=var_2,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == -1
    assert var_6.sources_processed == 125
    assert var_6.sources_failed == 125
    assert var_6.total_extracted == set()
    assert var_6.duplicates_skipped == 125
    assert var_6.records_persisted == 5
    assert var_6.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_6.collected_at == "\x0b6H=ToDm e"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_7 = data_collection_.format_collection_report(result=var_6)
    assert (
        var_7
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_8 = -1
    assert var_8 == -1
    var_9 = 125
    assert var_9 == 125
    var_10 = float
    var_11 = 5
    assert var_11 == 5
    var_12 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_12 == "a\t]e}ghj(b4\r$?MlJ"
    var_13 = "\x0b6H=ToDm e"
    assert var_13 == "\x0b6H=ToDm e"
    var_14 = data_collection_.CollectionResult(
        sources_evaluated=var_8,
        sources_processed=var_9,
        sources_succeeded=var_10,
        sources_failed=var_9,
        total_extracted=set(),
        duplicates_skipped=var_9,
        new_records_collected=var_10,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_13,
    )
    assert isinstance(var_14, data_collection_.CollectionResult)
    assert var_14.sources_evaluated == -1
    assert var_14.sources_processed == 125
    assert var_14.sources_failed == 125
    assert var_14.total_extracted == set()
    assert var_14.duplicates_skipped == 125
    assert var_14.records_persisted == 5
    assert var_14.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_14.collected_at == "\x0b6H=ToDm e"
    assert var_14.source_statuses == []
    assert var_14.collected_records == []
    var_15 = data_collection_.format_collection_report(result=var_14)
    assert (
        var_15
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_14.__eq__(other=True)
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
    var_18 = "Confirm removal of 'mReal Estate Data Collection & Analysis Tool - Data Source Management."
    assert (
        var_18
        == "Confirm removal of 'mReal Estate Data Collection & Analysis Tool - Data Source Management."
    )
    var_17.handle_data(data=var_18)


def test_3():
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
    var_1 = complex
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=var_0, deduplicate=var_1
    )


def test_4():
    var_0 = -1
    assert var_0 == -1
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 125
    assert var_1 == 125
    var_2 = float
    var_3 = 5
    assert var_3 == 5
    var_4 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_4 == "a\t]e}ghj(b4\r$?MlJ"
    var_5 = "\x0b6H=ToDm e"
    assert var_5 == "\x0b6H=ToDm e"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_1,
        total_extracted=set(),
        duplicates_skipped=var_1,
        new_records_collected=var_2,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == -1
    assert var_6.sources_processed == 125
    assert var_6.sources_failed == 125
    assert var_6.total_extracted == set()
    assert var_6.duplicates_skipped == 125
    assert var_6.records_persisted == 5
    assert var_6.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_6.collected_at == "\x0b6H=ToDm e"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_7 = data_collection_.format_collection_report(result=var_6)
    assert (
        var_7
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_8 = -1
    assert var_8 == -1
    var_9 = 125
    assert var_9 == 125
    var_10 = float
    var_11 = 5
    assert var_11 == 5
    var_12 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_12 == "a\t]e}ghj(b4\r$?MlJ"
    var_13 = "\x0b6H=ToDm e"
    assert var_13 == "\x0b6H=ToDm e"
    var_14 = data_collection_.CollectionResult(
        sources_evaluated=var_8,
        sources_processed=var_9,
        sources_succeeded=var_10,
        sources_failed=var_9,
        total_extracted=set(),
        duplicates_skipped=var_9,
        new_records_collected=var_10,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_13,
    )
    assert isinstance(var_14, data_collection_.CollectionResult)
    assert var_14.sources_evaluated == -1
    assert var_14.sources_processed == 125
    assert var_14.sources_failed == 125
    assert var_14.total_extracted == set()
    assert var_14.duplicates_skipped == 125
    assert var_14.records_persisted == 5
    assert var_14.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_14.collected_at == "\x0b6H=ToDm e"
    assert var_14.source_statuses == []
    assert var_14.collected_records == []
    var_15 = data_collection_.format_collection_report(result=var_14)
    assert (
        var_15
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_14.__eq__(other=True)
    data_collection_.extract_property_records(raw_payload=37)


def test_5():
    var_0 = -1
    assert var_0 == -1
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 125
    assert var_1 == 125
    var_2 = float
    var_3 = 5
    assert var_3 == 5
    var_4 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_4 == "a\t]e}ghj(b4\r$?MlJ"
    var_5 = "\x0b6H=ToDm e"
    assert var_5 == "\x0b6H=ToDm e"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_1,
        total_extracted=set(),
        duplicates_skipped=var_1,
        new_records_collected=var_2,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == -1
    assert var_6.sources_processed == 125
    assert var_6.sources_failed == 125
    assert var_6.total_extracted == set()
    assert var_6.duplicates_skipped == 125
    assert var_6.records_persisted == 5
    assert var_6.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_6.collected_at == "\x0b6H=ToDm e"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_7 = data_collection_.format_collection_report(result=var_6)
    assert (
        var_7
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=None,
        source_name=var_4,
        source_type=1181.49,
        status=var_2,
        error_message=var_2,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_id is None
    assert var_8.source_name == "a\t]e}ghj(b4\r$?MlJ"
    assert var_8.source_type == pytest.approx(1181.49, abs=0.01, rel=0.01)
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


def test_6():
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
    var_1 = complex
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=var_0, deduplicate=var_1
    )
    var_3 = -1
    assert var_3 == -1
    var_4 = 125
    assert var_4 == 125
    var_5 = float
    var_6 = 5
    assert var_6 == 5
    var_7 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_7 == "a\t]e}ghj(b4\r$?MlJ"
    var_8 = "\x0b6H=ToDm e"
    assert var_8 == "\x0b6H=ToDm e"
    var_9 = data_collection_.CollectionResult(
        sources_evaluated=var_3,
        sources_processed=var_4,
        sources_succeeded=var_5,
        sources_failed=var_4,
        total_extracted=set(),
        duplicates_skipped=var_4,
        new_records_collected=var_5,
        records_persisted=var_6,
        target_csv_path=var_7,
        collected_at=var_8,
    )
    assert isinstance(var_9, data_collection_.CollectionResult)
    assert var_9.sources_evaluated == -1
    assert var_9.sources_processed == 125
    assert var_9.sources_failed == 125
    assert var_9.total_extracted == set()
    assert var_9.duplicates_skipped == 125
    assert var_9.records_persisted == 5
    assert var_9.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_9.collected_at == "\x0b6H=ToDm e"
    assert var_9.source_statuses == []
    assert var_9.collected_records == []
    var_10 = data_collection_.format_collection_report(result=var_9)
    assert (
        var_10
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=None,
        source_name=var_7,
        source_type=1181.49,
        status=var_5,
        error_message=var_5,
    )
    assert isinstance(var_11, data_collection_.SourceCollectionStatus)
    assert var_11.source_id is None
    assert var_11.source_name == "a\t]e}ghj(b4\r$?MlJ"
    assert var_11.source_type == pytest.approx(1181.49, abs=0.01, rel=0.01)
    assert var_11.extracted_count == 0
    assert var_11.new_count == 0
    assert var_11.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_12 = -1
    assert var_12 == -1
    var_13 = 125
    assert var_13 == 125
    var_14 = float
    var_15 = 5
    assert var_15 == 5
    var_16 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_16 == "a\t]e}ghj(b4\r$?MlJ"
    var_17 = "\x0b6H=ToDm e"
    assert var_17 == "\x0b6H=ToDm e"
    var_18 = data_collection_.CollectionResult(
        sources_evaluated=var_12,
        sources_processed=var_13,
        sources_succeeded=var_14,
        sources_failed=var_13,
        total_extracted=set(),
        duplicates_skipped=var_13,
        new_records_collected=var_14,
        records_persisted=var_15,
        target_csv_path=var_16,
        collected_at=var_17,
    )
    assert isinstance(var_18, data_collection_.CollectionResult)
    assert var_18.sources_evaluated == -1
    assert var_18.sources_processed == 125
    assert var_18.sources_failed == 125
    assert var_18.total_extracted == set()
    assert var_18.duplicates_skipped == 125
    assert var_18.records_persisted == 5
    assert var_18.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_18.collected_at == "\x0b6H=ToDm e"
    assert var_18.source_statuses == []
    assert var_18.collected_records == []
    var_19 = data_collection_.format_collection_report(result=var_18)
    assert (
        var_19
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    data_collection_.collect_from_registered_sources(manager=None)


def test_7():
    var_0 = -1
    assert var_0 == -1
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 125
    assert var_1 == 125
    var_2 = float
    var_3 = 5
    assert var_3 == 5
    var_4 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_4 == "a\t]e}ghj(b4\r$?MlJ"
    var_5 = "\x0b6H=ToDm e"
    assert var_5 == "\x0b6H=ToDm e"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_1,
        total_extracted=set(),
        duplicates_skipped=var_1,
        new_records_collected=var_2,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == -1
    assert var_6.sources_processed == 125
    assert var_6.sources_failed == 125
    assert var_6.total_extracted == set()
    assert var_6.duplicates_skipped == 125
    assert var_6.records_persisted == 5
    assert var_6.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_6.collected_at == "\x0b6H=ToDm e"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_7 = data_collection_.format_collection_report(result=var_6)
    assert (
        var_7
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_6.__eq__(other=True)
    var_9 = True
    assert var_9 is True
    var_10 = complex
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=var_9, deduplicate=var_10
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


def test_8():
    var_0 = -1
    assert var_0 == -1
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 125
    assert var_1 == 125
    var_2 = float
    var_3 = 5
    assert var_3 == 5
    var_4 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_4 == "a\t]e}ghj(b4\r$?MlJ"
    var_5 = "\x0b6H=ToDm e"
    assert var_5 == "\x0b6H=ToDm e"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_1,
        total_extracted=set(),
        duplicates_skipped=var_1,
        new_records_collected=var_2,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == -1
    assert var_6.sources_processed == 125
    assert var_6.sources_failed == 125
    assert var_6.total_extracted == set()
    assert var_6.duplicates_skipped == 125
    assert var_6.records_persisted == 5
    assert var_6.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_6.collected_at == "\x0b6H=ToDm e"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_7 = data_collection_.format_collection_report(result=var_6)
    assert (
        var_7
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_6.__eq__(other=True)
    var_9 = True
    assert var_9 is True
    var_10 = complex
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=var_9, deduplicate=var_10
    )
    data_collection_.get_reliable_sources()


@pytest.mark.xfail(strict=True)
def test_9():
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
def test_10():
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
    var_5 = "type|] Row #"
    assert var_5 == "type|] Row #"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_0,
        sources_failed=var_2,
        total_extracted=var_3,
        duplicates_skipped=var_0,
        new_records_collected=var_4,
        records_persisted={"fiB"},
        target_csv_path={"UNKNOWN": 481.5, "'? [y/N]: ": -1051},
        collected_at=var_5,
        source_statuses=[False],
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == 1066
    assert var_6.sources_processed == -579
    assert var_6.sources_succeeded == 1066
    assert var_6.total_extracted == 3
    assert var_6.duplicates_skipped == 1066
    assert var_6.new_records_collected == 1327
    assert var_6.records_persisted == {"fiB"}
    assert var_6.target_csv_path == {"UNKNOWN": 481.5, "'? [y/N]: ": -1051}
    assert var_6.collected_at == "type|] Row #"
    assert var_6.source_statuses == [False]
    assert var_6.collected_records == []
    data_collection_.format_collection_report(result=var_6)


@pytest.mark.xfail(strict=True)
def test_11():
    data_collection_.extract_property_records(raw_payload=-2174.78, source=1000000.0)


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = complex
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
        new_records=(0.0, True, False), existing_records=var_0, ignored_urls={}
    )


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
    data_collection_.run_automated_collection(
        manager=957.3, persist_to_properties_csv=var_0, fetch_fn=var_0
    )


@pytest.mark.xfail(strict=True)
def test_14():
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
    data_collection_.extract_collected_property_prices(
        records=complex(-1241.0, 1270.584196), target_csv_path=False, persist=var_0
    )


@pytest.mark.xfail(strict=True)
def test_15():
    var_0 = -1
    assert var_0 == -1
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 125
    assert var_1 == 125
    var_2 = float
    var_3 = 5
    assert var_3 == 5
    var_4 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_4 == "a\t]e}ghj(b4\r$?MlJ"
    var_5 = "\x0b6H=ToDm e"
    assert var_5 == "\x0b6H=ToDm e"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_1,
        total_extracted=set(),
        duplicates_skipped=var_1,
        new_records_collected=var_2,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == -1
    assert var_6.sources_processed == 125
    assert var_6.sources_failed == 125
    assert var_6.total_extracted == set()
    assert var_6.duplicates_skipped == 125
    assert var_6.records_persisted == 5
    assert var_6.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_6.collected_at == "\x0b6H=ToDm e"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_7 = data_collection_.format_collection_report(result=var_6)
    assert (
        var_7
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_8 = -1
    assert var_8 == -1
    var_9 = 125
    assert var_9 == 125
    var_10 = float
    var_11 = 5
    assert var_11 == 5
    var_12 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_12 == "a\t]e}ghj(b4\r$?MlJ"
    var_13 = "\x0b6H=ToDm e"
    assert var_13 == "\x0b6H=ToDm e"
    var_14 = data_collection_.CollectionResult(
        sources_evaluated=var_8,
        sources_processed=var_9,
        sources_succeeded=var_10,
        sources_failed=var_9,
        total_extracted=set(),
        duplicates_skipped=var_9,
        new_records_collected=var_10,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_13,
    )
    assert isinstance(var_14, data_collection_.CollectionResult)
    assert var_14.sources_evaluated == -1
    assert var_14.sources_processed == 125
    assert var_14.sources_failed == 125
    assert var_14.total_extracted == set()
    assert var_14.duplicates_skipped == 125
    assert var_14.records_persisted == 5
    assert var_14.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_14.collected_at == "\x0b6H=ToDm e"
    assert var_14.source_statuses == []
    assert var_14.collected_records == []
    var_15 = data_collection_.format_collection_report(result=var_14)
    assert (
        var_15
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_14.__eq__(other=True)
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
    var_17.handle_starttag(tag=var_5, attrs=var_1)


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = lambda *args, **kwargs: "ny\\w1,&Bp"
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.extract_collected_property_prices(
        target_csv_path=var_0, persist=var_0
    )


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = -1
    assert var_0 == -1
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = 125
    assert var_1 == 125
    var_2 = float
    var_3 = 5
    assert var_3 == 5
    var_4 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_4 == "a\t]e}ghj(b4\r$?MlJ"
    var_5 = "\x0b6H=ToDm e"
    assert var_5 == "\x0b6H=ToDm e"
    var_6 = data_collection_.CollectionResult(
        sources_evaluated=var_0,
        sources_processed=var_1,
        sources_succeeded=var_2,
        sources_failed=var_1,
        total_extracted=set(),
        duplicates_skipped=var_1,
        new_records_collected=var_2,
        records_persisted=var_3,
        target_csv_path=var_4,
        collected_at=var_5,
    )
    assert isinstance(var_6, data_collection_.CollectionResult)
    assert var_6.sources_evaluated == -1
    assert var_6.sources_processed == 125
    assert var_6.sources_failed == 125
    assert var_6.total_extracted == set()
    assert var_6.duplicates_skipped == 125
    assert var_6.records_persisted == 5
    assert var_6.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_6.collected_at == "\x0b6H=ToDm e"
    assert var_6.source_statuses == []
    assert var_6.collected_records == []
    var_7 = data_collection_.format_collection_report(result=var_6)
    assert (
        var_7
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_8 = -1
    assert var_8 == -1
    var_9 = 125
    assert var_9 == 125
    var_10 = float
    var_11 = 5
    assert var_11 == 5
    var_12 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_12 == "a\t]e}ghj(b4\r$?MlJ"
    var_13 = "\x0b6H=ToDm e"
    assert var_13 == "\x0b6H=ToDm e"
    var_14 = data_collection_.CollectionResult(
        sources_evaluated=var_8,
        sources_processed=var_9,
        sources_succeeded=var_10,
        sources_failed=var_9,
        total_extracted=set(),
        duplicates_skipped=var_9,
        new_records_collected=var_10,
        records_persisted=var_11,
        target_csv_path=var_12,
        collected_at=var_13,
    )
    assert isinstance(var_14, data_collection_.CollectionResult)
    assert var_14.sources_evaluated == -1
    assert var_14.sources_processed == 125
    assert var_14.sources_failed == 125
    assert var_14.total_extracted == set()
    assert var_14.duplicates_skipped == 125
    assert var_14.records_persisted == 5
    assert var_14.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_14.collected_at == "\x0b6H=ToDm e"
    assert var_14.source_statuses == []
    assert var_14.collected_records == []
    var_15 = data_collection_.format_collection_report(result=var_14)
    assert (
        var_15
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=None,
        source_name=var_12,
        source_type=1181.49,
        status=var_10,
        error_message=var_10,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_id is None
    assert var_16.source_name == "a\t]e}ghj(b4\r$?MlJ"
    assert var_16.source_type == pytest.approx(1181.49, abs=0.01, rel=0.01)
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_17 = True
    assert var_17 is True
    var_18 = complex
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=var_17, deduplicate=var_18
    )
    var_20 = -1
    assert var_20 == -1
    var_21 = 125
    assert var_21 == 125
    var_22 = float
    var_23 = 5
    assert var_23 == 5
    var_24 = "a\t]e}ghj(b4\r$?MlJ"
    assert var_24 == "a\t]e}ghj(b4\r$?MlJ"
    var_25 = "\x0b6H=ToDm e"
    assert var_25 == "\x0b6H=ToDm e"
    var_26 = data_collection_.CollectionResult(
        sources_evaluated=var_20,
        sources_processed=var_21,
        sources_succeeded=var_22,
        sources_failed=var_21,
        total_extracted=set(),
        duplicates_skipped=var_21,
        new_records_collected=var_22,
        records_persisted=var_23,
        target_csv_path=var_24,
        collected_at=var_25,
    )
    assert isinstance(var_26, data_collection_.CollectionResult)
    assert var_26.sources_evaluated == -1
    assert var_26.sources_processed == 125
    assert var_26.sources_failed == 125
    assert var_26.total_extracted == set()
    assert var_26.duplicates_skipped == 125
    assert var_26.records_persisted == 5
    assert var_26.target_csv_path == "a\t]e}ghj(b4\r$?MlJ"
    assert var_26.collected_at == "\x0b6H=ToDm e"
    assert var_26.source_statuses == []
    assert var_26.collected_records == []
    var_27 = data_collection_.format_collection_report(result=var_26)
    assert (
        var_27
        == "======================================================================\n              AUTOMATED PROPERTY COLLECTION REPORT              \n======================================================================\nCollected At       : \x0b6H=ToDm e\nSources Evaluated  : -1\nSources Processed  : 125 (succeeded: <class 'float'>, failed: 125)\nRecords Extracted  : set()\nDuplicates Skipped : 125\nNew Records Added  : <class 'float'>\nRecords Persisted  : 5 -> a\t]e}ghj(b4\r$?MlJ\n======================================================================"
    )
    var_26.__eq__(other=True)
    data_collection_.generate_mock_collected_properties(manager=var_9)


@pytest.mark.xfail(strict=True)
def test_18():
    data_collection_.collect_from_csv_source(
        source=b"M@\xd9\xfc\xba(\xc0F\xba\x1f\x08\xbf\x9a\xd4\x11@y"
    )


@pytest.mark.xfail(strict=True)
def test_19():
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
    var_1 = complex
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=var_0, deduplicate=var_1
    )
    data_collection_.run_automated_collection(min_reliability=var_0, fetch_fn=var_0)
