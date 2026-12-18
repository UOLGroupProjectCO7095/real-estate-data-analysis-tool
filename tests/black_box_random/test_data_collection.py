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
        x = 1797626546811737900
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
    _pynguin_random.seed(1797626546811737900)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(1797626546811737900)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)


def test_1():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""


def test_2():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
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
    var_8.handle_endtag(tag=var_4)


def test_3():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
    var_5 = -1443
    assert var_5 == -1443
    var_6 = lambda *args, **kwargs: True
    var_7 = 2
    assert var_7 == 2
    var_8 = "%[\\Q"
    assert var_8 == "%[\\Q"
    var_9 = data_collection_.CollectionResult(
        sources_evaluated=var_5,
        sources_processed=var_6,
        sources_succeeded=var_2,
        sources_failed=b"\x15Fx\x8a\xab\xa0\xec\x06\x91\x94\x19p\x12\xa5",
        total_extracted=True,
        duplicates_skipped=None,
        new_records_collected=var_7,
        records_persisted=(3, "sIfdH|WA\x0bYm", -2177.07),
        target_csv_path=var_6,
        collected_at=var_8,
        source_statuses={},
    )
    assert isinstance(var_9, data_collection_.CollectionResult)
    assert var_9.sources_evaluated == -1443
    assert var_9.sources_succeeded == 3578
    assert var_9.sources_failed == b"\x15Fx\x8a\xab\xa0\xec\x06\x91\x94\x19p\x12\xa5"
    assert var_9.total_extracted is True
    assert var_9.duplicates_skipped is None
    assert var_9.new_records_collected == 2
    assert var_9.records_persisted == (3, "sIfdH|WA\x0bYm", -2177.07)
    assert var_9.collected_at == "%[\\Q"
    assert var_9.source_statuses == {}
    assert var_9.collected_records == []
    var_9.__eq__(other=var_5)


def test_4():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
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


def test_5():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
    var_5 = data_collection_.SourceCollectionStatus
    var_6 = "?!~\x0cEU{\tDN"
    assert var_6 == "?!~\x0cEU{\tDN"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_6,
        status=var_6,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_7.source_type == "?!~\x0cEU{\tDN"
    assert var_7.status == "?!~\x0cEU{\tDN"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    var_8 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_8
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_9 = "mmYQAP<B`"
    assert var_9 == "mmYQAP<B`"
    var_10 = 3578
    assert var_10 == 3578
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=271.43,
        source_type=var_9,
        status="(p",
        duplicates_skipped=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_11.__eq__(other=None)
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
    data_collection_.collect_from_csv_source(source=var_7)


def test_6():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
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
    var_6 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_6
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_7 = "mmYQAP<B`"
    assert var_7 == "mmYQAP<B`"
    var_8 = 3578
    assert var_8 == 3578
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=271.43,
        source_type=var_7,
        status="(p",
        duplicates_skipped=var_8,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_9.__eq__(other=None)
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


def test_7():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)


def test_8():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_1,
        source_type=var_1,
        status=var_0,
        error_message=var_0,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert (
        var_8.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_8.source_name == "?!~\x0cEU{\tDN"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0


def test_9():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
    var_5 = data_collection_.SourceCollectionStatus
    var_6 = "?!~\x0cEU{\tDN"
    assert var_6 == "?!~\x0cEU{\tDN"
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_6,
        status=var_6,
    )
    assert isinstance(var_7, data_collection_.SourceCollectionStatus)
    assert var_7.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_7.source_type == "?!~\x0cEU{\tDN"
    assert var_7.status == "?!~\x0cEU{\tDN"
    assert var_7.extracted_count == 0
    assert var_7.new_count == 0
    assert var_7.duplicates_skipped == 0
    assert var_7.error_message == ""
    var_8 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_8
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_9 = "mmYQAP<B`"
    assert var_9 == "mmYQAP<B`"
    var_10 = 3578
    assert var_10 == 3578
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=271.43,
        source_type=var_9,
        status="(p",
        duplicates_skipped=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_11.__eq__(other=None)
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=var_6,
        source_type=var_6,
        status=var_5,
        error_message=var_5,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert (
        var_13.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_13.source_name == "?!~\x0cEU{\tDN"
    assert var_13.source_type == "?!~\x0cEU{\tDN"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    var_14 = data_collection_.SourceCollectionStatus
    var_15 = "?!~\x0cEU{\tDN"
    assert var_15 == "?!~\x0cEU{\tDN"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_15,
        status=var_15,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_16.source_type == "?!~\x0cEU{\tDN"
    assert var_16.status == "?!~\x0cEU{\tDN"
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
    var_18 = "records"
    assert var_18 == "records"
    var_17.handle_data(data=var_18)
    data_collection_.fetch_raw_collected_data(manager=-2099.38)


def test_10():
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


def test_11():
    var_0 = -546.67
    assert var_0 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(timeout=var_0)
    data_collection_.format_collection_report(result=var_1)


def test_12():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_6 = data_collection_.SourceCollectionStatus
    var_7 = "?!~\x0cEU{\tDN"
    assert var_7 == "?!~\x0cEU{\tDN"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_7,
        status=var_7,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.status == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    var_9 = -546.67
    assert var_9 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_10 = data_collection_.run_automated_collection(timeout=var_9)
    data_collection_.format_collection_report(result=var_10)
    var_12 = data_collection_.SourceCollectionStatus
    var_13 = "?!~\x0cEU{\tDN"
    assert var_13 == "?!~\x0cEU{\tDN"
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_13,
        status=var_13,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert var_14.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_14.source_type == "?!~\x0cEU{\tDN"
    assert var_14.status == "?!~\x0cEU{\tDN"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    assert var_14.error_message == ""
    var_15 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_15
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_16 = "mmYQAP<B`"
    assert var_16 == "mmYQAP<B`"
    var_17 = 3578
    assert var_17 == 3578
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=271.43,
        source_type=var_16,
        status="(p",
        duplicates_skipped=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_19 = var_18.__eq__(other=None)
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=var_13,
        source_type=var_13,
        status=var_12,
        error_message=var_12,
    )
    assert isinstance(var_20, data_collection_.SourceCollectionStatus)
    assert (
        var_20.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_20.source_name == "?!~\x0cEU{\tDN"
    assert var_20.source_type == "?!~\x0cEU{\tDN"
    assert var_20.extracted_count == 0
    assert var_20.new_count == 0
    assert var_20.duplicates_skipped == 0
    var_21 = '"1An!8]_di)C93'
    assert var_21 == '"1An!8]_di)C93'
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=var_21,
        source_type=var_12,
        status=[],
        extracted_count=var_0,
    )
    assert isinstance(var_22, data_collection_.SourceCollectionStatus)
    assert var_22.source_name == '"1An!8]_di)C93'
    assert var_22.status == []
    assert var_22.new_count == 0
    assert var_22.duplicates_skipped == 0
    assert var_22.error_message == ""


def test_13():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_6 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_6
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_7 = "mmYQAP<B`"
    assert var_7 == "mmYQAP<B`"
    var_8 = 3578
    assert var_8 == 3578
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=271.43,
        source_type=var_7,
        status="(p",
        duplicates_skipped=var_8,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_9.__eq__(other=None)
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
    var_12 = -546.67
    assert var_12 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_13 = data_collection_.run_automated_collection(timeout=var_12)
    data_collection_.format_collection_report(result=var_13)
    var_15 = data_collection_.SourceCollectionStatus
    var_16 = "?!~\x0cEU{\tDN"
    assert var_16 == "?!~\x0cEU{\tDN"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_16,
        status=var_16,
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_17.source_type == "?!~\x0cEU{\tDN"
    assert var_17.status == "?!~\x0cEU{\tDN"
    assert var_17.extracted_count == 0
    assert var_17.new_count == 0
    assert var_17.duplicates_skipped == 0
    assert var_17.error_message == ""
    var_18 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_18
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_19 = "mmYQAP<B`"
    assert var_19 == "mmYQAP<B`"
    var_20 = 3578
    assert var_20 == 3578
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=271.43,
        source_type=var_19,
        status="(p",
        duplicates_skipped=var_20,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_21.__eq__(other=None)
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=var_16,
        source_type=var_16,
        status=var_15,
        error_message=var_15,
    )
    assert isinstance(var_23, data_collection_.SourceCollectionStatus)
    assert (
        var_23.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_23.source_name == "?!~\x0cEU{\tDN"
    assert var_23.source_type == "?!~\x0cEU{\tDN"
    assert var_23.extracted_count == 0
    assert var_23.new_count == 0
    assert var_23.duplicates_skipped == 0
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


def test_14():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_3.handle_endtag(tag=var_4)


def test_15():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_1,
        source_type=var_1,
        status=var_0,
        error_message=var_0,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert (
        var_8.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_8.source_name == "?!~\x0cEU{\tDN"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    var_9 = data_collection_.SourceCollectionStatus
    var_10 = "?!~\x0cEU{\tDN"
    assert var_10 == "?!~\x0cEU{\tDN"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_10,
        status=var_10,
    )
    assert isinstance(var_11, data_collection_.SourceCollectionStatus)
    assert var_11.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_11.source_type == "?!~\x0cEU{\tDN"
    assert var_11.status == "?!~\x0cEU{\tDN"
    assert var_11.extracted_count == 0
    assert var_11.new_count == 0
    assert var_11.duplicates_skipped == 0
    assert var_11.error_message == ""
    var_12 = data_collection_.SourceCollectionStatus
    var_13 = "?!~\x0cEU{\tDN"
    assert var_13 == "?!~\x0cEU{\tDN"
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_13,
        status=var_13,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert var_14.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_14.source_type == "?!~\x0cEU{\tDN"
    assert var_14.status == "?!~\x0cEU{\tDN"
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
    var_16 = "records"
    assert var_16 == "records"
    var_15.handle_data(data=var_16)
    var_15.handle_endtag(tag=var_16)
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
    var_20 = 314
    assert var_20 == 314
    var_21 = 96
    assert var_21 == 96
    var_22 = 257
    assert var_22 == 257
    var_23 = 8
    assert var_23 == 8
    var_24 = data_collection_.CollectionResult(
        sources_evaluated=var_20,
        sources_processed=var_15,
        sources_succeeded=var_21,
        sources_failed=None,
        total_extracted=None,
        duplicates_skipped=var_22,
        new_records_collected=var_20,
        records_persisted=var_23,
        target_csv_path=var_10,
        collected_at=var_8,
    )
    assert isinstance(var_24, data_collection_.CollectionResult)
    assert var_24.sources_evaluated == 314
    assert isinstance(var_24.sources_processed, data_collection_._PropertyHtmlParser)
    assert var_24.sources_succeeded == 96
    assert var_24.sources_failed is None
    assert var_24.total_extracted is None
    assert var_24.duplicates_skipped == 257
    assert var_24.new_records_collected == 314
    assert var_24.records_persisted == 8
    assert var_24.target_csv_path == "?!~\x0cEU{\tDN"
    assert isinstance(var_24.collected_at, data_collection_.SourceCollectionStatus)
    assert var_24.source_statuses == []
    assert var_24.collected_records == []
    data_collection_.format_collection_report(result=var_24)


def test_16():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_6 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_6
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_7 = "mmYQAP<B`"
    assert var_7 == "mmYQAP<B`"
    var_8 = 3578
    assert var_8 == 3578
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=271.43,
        source_type=var_7,
        status="(p",
        duplicates_skipped=var_8,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_9.__eq__(other=None)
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
    var_12 = data_collection_.SourceCollectionStatus
    var_13 = "?!~\x0cEU{\tDN"
    assert var_13 == "?!~\x0cEU{\tDN"
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_13,
        status=var_13,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert var_14.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_14.source_type == "?!~\x0cEU{\tDN"
    assert var_14.status == "?!~\x0cEU{\tDN"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    assert var_14.error_message == ""
    var_15 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_15
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_16 = "mmYQAP<B`"
    assert var_16 == "mmYQAP<B`"
    var_17 = 3578
    assert var_17 == 3578
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=271.43,
        source_type=var_16,
        status="(p",
        duplicates_skipped=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_18.__eq__(other=None)
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=var_13,
        source_type=var_13,
        status=var_12,
        error_message=var_12,
    )
    assert isinstance(var_20, data_collection_.SourceCollectionStatus)
    assert (
        var_20.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_20.source_name == "?!~\x0cEU{\tDN"
    assert var_20.source_type == "?!~\x0cEU{\tDN"
    assert var_20.extracted_count == 0
    assert var_20.new_count == 0
    assert var_20.duplicates_skipped == 0
    var_21 = -546.67
    assert var_21 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_22 = data_collection_.run_automated_collection(timeout=var_21)
    data_collection_.format_collection_report(result=var_22)
    var_24 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_24
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_25 = "mmYQAP<B`"
    assert var_25 == "mmYQAP<B`"
    var_26 = 3578
    assert var_26 == 3578
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=271.43,
        source_type=var_25,
        status="(p",
        duplicates_skipped=var_26,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_27.__eq__(other=None)
    var_29 = data_collection_.SourceCollectionStatus
    var_30 = "?!~\x0cEU{\tDN"
    assert var_30 == "?!~\x0cEU{\tDN"
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_30,
        status=var_30,
    )
    assert isinstance(var_31, data_collection_.SourceCollectionStatus)
    assert var_31.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_31.source_type == "?!~\x0cEU{\tDN"
    assert var_31.status == "?!~\x0cEU{\tDN"
    assert var_31.extracted_count == 0
    assert var_31.new_count == 0
    assert var_31.duplicates_skipped == 0
    assert var_31.error_message == ""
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
    var_33 = "records"
    assert var_33 == "records"
    var_32.handle_data(data=var_33)
    var_32.handle_endtag(tag=var_33)
    var_36 = data_collection_.SourceCollectionStatus
    var_37 = "?!~\x0cEU{\tDN"
    assert var_37 == "?!~\x0cEU{\tDN"
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=var_36,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_37,
        status=var_37,
    )
    assert isinstance(var_38, data_collection_.SourceCollectionStatus)
    assert var_38.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_38.source_type == "?!~\x0cEU{\tDN"
    assert var_38.status == "?!~\x0cEU{\tDN"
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
    var_22.__eq__(other="]9\rG,%\\>Kdi6F")


def test_17():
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


def test_18():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_1,
        source_type=var_1,
        status=var_0,
        error_message=var_0,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert (
        var_8.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_8.source_name == "?!~\x0cEU{\tDN"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    var_9 = data_collection_.SourceCollectionStatus
    var_10 = "?!~\x0cEU{\tDN"
    assert var_10 == "?!~\x0cEU{\tDN"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_10,
        status=var_10,
    )
    assert isinstance(var_11, data_collection_.SourceCollectionStatus)
    assert var_11.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_11.source_type == "?!~\x0cEU{\tDN"
    assert var_11.status == "?!~\x0cEU{\tDN"
    assert var_11.extracted_count == 0
    assert var_11.new_count == 0
    assert var_11.duplicates_skipped == 0
    assert var_11.error_message == ""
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
    var_13 = "records"
    assert var_13 == "records"
    var_12.handle_data(data=var_13)
    var_12.handle_endtag(tag=var_13)
    var_16 = -546.67
    assert var_16 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_17 = data_collection_.run_automated_collection(timeout=var_16)
    data_collection_.format_collection_report(result=var_17)
    var_19 = data_collection_.SourceCollectionStatus
    var_20 = "?!~\x0cEU{\tDN"
    assert var_20 == "?!~\x0cEU{\tDN"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_20,
        status=var_20,
    )
    assert isinstance(var_21, data_collection_.SourceCollectionStatus)
    assert var_21.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_21.source_type == "?!~\x0cEU{\tDN"
    assert var_21.status == "?!~\x0cEU{\tDN"
    assert var_21.extracted_count == 0
    assert var_21.new_count == 0
    assert var_21.duplicates_skipped == 0
    assert var_21.error_message == ""
    var_22 = data_collection_.SourceCollectionStatus
    var_23 = "?!~\x0cEU{\tDN"
    assert var_23 == "?!~\x0cEU{\tDN"
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_22,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_23,
        status=var_23,
    )
    assert isinstance(var_24, data_collection_.SourceCollectionStatus)
    assert var_24.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_24.source_type == "?!~\x0cEU{\tDN"
    assert var_24.status == "?!~\x0cEU{\tDN"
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
    var_26 = "records"
    assert var_26 == "records"
    var_25.handle_data(data=var_26)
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
    var_29 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_29
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_30 = "mmYQAP<B`"
    assert var_30 == "mmYQAP<B`"
    var_31 = 3578
    assert var_31 == 3578
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=271.43,
        source_type=var_30,
        status="(p",
        duplicates_skipped=var_31,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_32.__eq__(other=None)
    data_collection_.get_reliable_sources()
    var_35 = -2200
    assert var_35 == -2200
    var_36 = data_collection_.import_csv_properties
    var_37 = -777
    assert var_37 == -777
    var_38 = 'Bs5evxO"Va'
    assert var_38 == 'Bs5evxO"Va'
    var_39 = data_collection_.CollectionResult(
        sources_evaluated=var_31,
        sources_processed=var_5,
        sources_succeeded=var_5,
        sources_failed=var_25,
        total_extracted=var_35,
        duplicates_skipped=var_36,
        new_records_collected=var_37,
        records_persisted=complex(-1189.9, -2148.876),
        target_csv_path=var_38,
        collected_at=None,
    )
    assert isinstance(var_39, data_collection_.CollectionResult)
    assert var_39.sources_evaluated == 3578
    assert var_39.sources_processed == 3578
    assert var_39.sources_succeeded == 3578
    assert isinstance(var_39.sources_failed, data_collection_._PropertyHtmlParser)
    assert var_39.total_extracted == -2200
    assert var_39.new_records_collected == -777
    assert var_39.records_persisted == (-1189.9 - 2148.876j)
    assert var_39.target_csv_path == 'Bs5evxO"Va'
    assert var_39.collected_at is None
    assert var_39.source_statuses == []
    assert var_39.collected_records == []


def test_19():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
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
    var_6 = data_collection_.SourceCollectionStatus
    var_7 = "?!~\x0cEU{\tDN"
    assert var_7 == "?!~\x0cEU{\tDN"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_7,
        status=var_7,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.status == "?!~\x0cEU{\tDN"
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
    var_10 = "records"
    assert var_10 == "records"
    var_9.handle_data(data=var_10)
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


def test_20():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_3.handle_endtag(tag=var_4)
    data_collection_.get_reliable_sources()
    var_8 = -546.67
    assert var_8 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_9 = data_collection_.run_automated_collection(timeout=var_8)
    data_collection_.format_collection_report(result=var_9)
    var_11 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_11
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_12 = "mmYQAP<B`"
    assert var_12 == "mmYQAP<B`"
    var_13 = 3578
    assert var_13 == 3578
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=271.43,
        source_type=var_12,
        status="(p",
        duplicates_skipped=var_13,
    )
    assert var_14 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_14.__eq__(other=None)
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
    var_18 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_18
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_19 = "mmYQAP<B`"
    assert var_19 == "mmYQAP<B`"
    var_20 = 3578
    assert var_20 == 3578
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=271.43,
        source_type=var_19,
        status="(p",
        duplicates_skipped=var_20,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_21.__eq__(other=None)
    var_23 = data_collection_.SourceCollectionStatus
    var_24 = "?!~\x0cEU{\tDN"
    assert var_24 == "?!~\x0cEU{\tDN"
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_24,
        status=var_24,
    )
    assert isinstance(var_25, data_collection_.SourceCollectionStatus)
    assert var_25.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_25.source_type == "?!~\x0cEU{\tDN"
    assert var_25.status == "?!~\x0cEU{\tDN"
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
    var_27 = "records"
    assert var_27 == "records"
    var_26.handle_data(data=var_27)
    var_29 = data_collection_.SourceCollectionStatus
    var_30 = "?!~\x0cEU{\tDN"
    assert var_30 == "?!~\x0cEU{\tDN"
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_30,
        status=var_30,
    )
    assert isinstance(var_31, data_collection_.SourceCollectionStatus)
    assert var_31.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_31.source_type == "?!~\x0cEU{\tDN"
    assert var_31.status == "?!~\x0cEU{\tDN"
    assert var_31.extracted_count == 0
    assert var_31.new_count == 0
    assert var_31.duplicates_skipped == 0
    assert var_31.error_message == ""
    var_32 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_32
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_33 = "mmYQAP<B`"
    assert var_33 == "mmYQAP<B`"
    var_34 = 3578
    assert var_34 == 3578
    var_35 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=271.43,
        source_type=var_33,
        status="(p",
        duplicates_skipped=var_34,
    )
    assert var_35 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_35.__eq__(other=None)
    var_37 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=var_30,
        source_type=var_30,
        status=var_29,
        error_message=var_29,
    )
    assert isinstance(var_37, data_collection_.SourceCollectionStatus)
    assert (
        var_37.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_37.source_name == "?!~\x0cEU{\tDN"
    assert var_37.source_type == "?!~\x0cEU{\tDN"
    assert var_37.extracted_count == 0
    assert var_37.new_count == 0
    assert var_37.duplicates_skipped == 0
    data_collection_.collect_from_registered_sources()


def test_21():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = data_collection_.SourceCollectionStatus
    var_5 = "?!~\x0cEU{\tDN"
    assert var_5 == "?!~\x0cEU{\tDN"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_5,
        status=var_5,
    )
    assert isinstance(var_6, data_collection_.SourceCollectionStatus)
    assert var_6.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_6.source_type == "?!~\x0cEU{\tDN"
    assert var_6.status == "?!~\x0cEU{\tDN"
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
    var_8 = "records"
    assert var_8 == "records"
    var_7.handle_data(data=var_8)
    var_10 = data_collection_.SourceCollectionStatus
    var_11 = "?!~\x0cEU{\tDN"
    assert var_11 == "?!~\x0cEU{\tDN"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_11,
        status=var_11,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_12.source_type == "?!~\x0cEU{\tDN"
    assert var_12.status == "?!~\x0cEU{\tDN"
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
    var_14 = "records"
    assert var_14 == "records"
    var_13.handle_data(data=var_14)
    var_13.handle_endtag(tag=var_14)
    var_17 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_17
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_18 = "mmYQAP<B`"
    assert var_18 == "mmYQAP<B`"
    var_19 = 3578
    assert var_19 == 3578
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=271.43,
        source_type=var_18,
        status="(p",
        duplicates_skipped=var_19,
    )
    assert var_20 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_20.__eq__(other=None)
    var_22 = data_collection_.SourceCollectionStatus
    var_23 = "?!~\x0cEU{\tDN"
    assert var_23 == "?!~\x0cEU{\tDN"
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_22,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_23,
        status=var_23,
    )
    assert isinstance(var_24, data_collection_.SourceCollectionStatus)
    assert var_24.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_24.source_type == "?!~\x0cEU{\tDN"
    assert var_24.status == "?!~\x0cEU{\tDN"
    assert var_24.extracted_count == 0
    assert var_24.new_count == 0
    assert var_24.duplicates_skipped == 0
    assert var_24.error_message == ""
    var_25 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_25
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_26 = "mmYQAP<B`"
    assert var_26 == "mmYQAP<B`"
    var_27 = 3578
    assert var_27 == 3578
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name=271.43,
        source_type=var_26,
        status="(p",
        duplicates_skipped=var_27,
    )
    assert var_28 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_28.__eq__(other=None)
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name=var_23,
        source_type=var_23,
        status=var_22,
        error_message=var_22,
    )
    assert isinstance(var_30, data_collection_.SourceCollectionStatus)
    assert (
        var_30.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_30.source_name == "?!~\x0cEU{\tDN"
    assert var_30.source_type == "?!~\x0cEU{\tDN"
    assert var_30.extracted_count == 0
    assert var_30.new_count == 0
    assert var_30.duplicates_skipped == 0
    data_collection_.get_reliable_sources()
    var_32 = -546.67
    assert var_32 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_33 = data_collection_.run_automated_collection(timeout=var_32)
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


def test_22():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_3.handle_endtag(tag=var_4)
    var_7 = data_collection_.SourceCollectionStatus
    var_8 = "?!~\x0cEU{\tDN"
    assert var_8 == "?!~\x0cEU{\tDN"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_8,
        status=var_8,
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_9.source_type == "?!~\x0cEU{\tDN"
    assert var_9.status == "?!~\x0cEU{\tDN"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
    var_10 = "bzg=`?EYi<I"
    assert var_10 == "bzg=`?EYi<I"
    var_11 = 'HaQ2\r<\\mG",<-Ut5l_'
    assert var_11 == 'HaQ2\r<\\mG",<-Ut5l_'
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=None,
        source_type=var_9,
        status=var_11,
        extracted_count="\t/\\9}]c.'\"hSC1~}[t",
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_id == "bzg=`?EYi<I"
    assert var_12.source_name is None
    assert isinstance(var_12.source_type, data_collection_.SourceCollectionStatus)
    assert var_12.status == 'HaQ2\r<\\mG",<-Ut5l_'
    assert var_12.extracted_count == "\t/\\9}]c.'\"hSC1~}[t"
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""


def test_23():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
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
    var_6 = data_collection_.SourceCollectionStatus
    var_7 = "?!~\x0cEU{\tDN"
    assert var_7 == "?!~\x0cEU{\tDN"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_7,
        status=var_7,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.status == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    data_collection_.get_reliable_sources()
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
    var_11 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_11
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_12 = "mmYQAP<B`"
    assert var_12 == "mmYQAP<B`"
    var_13 = 3578
    assert var_13 == 3578
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=271.43,
        source_type=var_12,
        status="(p",
        duplicates_skipped=var_13,
    )
    assert var_14 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_14.__eq__(other=None)
    var_16 = data_collection_.SourceCollectionStatus
    var_17 = "?!~\x0cEU{\tDN"
    assert var_17 == "?!~\x0cEU{\tDN"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_17,
        status=var_17,
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_18.source_type == "?!~\x0cEU{\tDN"
    assert var_18.status == "?!~\x0cEU{\tDN"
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
    var_20 = "records"
    assert var_20 == "records"
    var_19.handle_data(data=var_20)
    var_22 = -546.67
    assert var_22 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_23 = data_collection_.run_automated_collection(timeout=var_22)
    data_collection_.format_collection_report(result=var_23)
    var_25 = data_collection_.SourceCollectionStatus
    var_26 = "?!~\x0cEU{\tDN"
    assert var_26 == "?!~\x0cEU{\tDN"
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_26,
        status=var_26,
    )
    assert isinstance(var_27, data_collection_.SourceCollectionStatus)
    assert var_27.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_27.source_type == "?!~\x0cEU{\tDN"
    assert var_27.status == "?!~\x0cEU{\tDN"
    assert var_27.extracted_count == 0
    assert var_27.new_count == 0
    assert var_27.duplicates_skipped == 0
    assert var_27.error_message == ""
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
    var_29 = "records"
    assert var_29 == "records"
    var_28.handle_data(data=var_29)
    var_28.handle_endtag(tag=var_29)
    var_32 = data_collection_.SourceCollectionStatus
    var_33 = "?!~\x0cEU{\tDN"
    assert var_33 == "?!~\x0cEU{\tDN"
    var_34 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_33,
        status=var_33,
    )
    assert isinstance(var_34, data_collection_.SourceCollectionStatus)
    assert var_34.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_34.source_type == "?!~\x0cEU{\tDN"
    assert var_34.status == "?!~\x0cEU{\tDN"
    assert var_34.extracted_count == 0
    assert var_34.new_count == 0
    assert var_34.duplicates_skipped == 0
    assert var_34.error_message == ""
    var_35 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_35
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_36 = "mmYQAP<B`"
    assert var_36 == "mmYQAP<B`"
    var_37 = 3578
    assert var_37 == 3578
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=271.43,
        source_type=var_36,
        status="(p",
        duplicates_skipped=var_37,
    )
    assert var_38 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_38.__eq__(other=None)
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=var_33,
        source_type=var_33,
        status=var_32,
        error_message=var_32,
    )
    assert isinstance(var_40, data_collection_.SourceCollectionStatus)
    assert (
        var_40.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_40.source_name == "?!~\x0cEU{\tDN"
    assert var_40.source_type == "?!~\x0cEU{\tDN"
    assert var_40.extracted_count == 0
    assert var_40.new_count == 0
    assert var_40.duplicates_skipped == 0
    var_41 = 348.88
    assert var_41 == pytest.approx(348.88, abs=0.01, rel=0.01)
    data_collection_.fetch_raw_collected_data(
        csv_path=None, manager=1671.89, min_reliability=var_41
    )


def test_24():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_6 = data_collection_.SourceCollectionStatus
    var_7 = "?!~\x0cEU{\tDN"
    assert var_7 == "?!~\x0cEU{\tDN"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_7,
        status=var_7,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.status == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    var_9 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_9
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_10 = "mmYQAP<B`"
    assert var_10 == "mmYQAP<B`"
    var_11 = 3578
    assert var_11 == 3578
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=271.43,
        source_type=var_10,
        status="(p",
        duplicates_skipped=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_12.__eq__(other=None)
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_7,
        source_type=var_7,
        status=var_6,
        error_message=var_6,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert (
        var_14.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_14.source_name == "?!~\x0cEU{\tDN"
    assert var_14.source_type == "?!~\x0cEU{\tDN"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    var_15 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_15
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_16 = "mmYQAP<B`"
    assert var_16 == "mmYQAP<B`"
    var_17 = 3578
    assert var_17 == 3578
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=271.43,
        source_type=var_16,
        status="(p",
        duplicates_skipped=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_18.__eq__(other=None)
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
    var_21 = data_collection_.SourceCollectionStatus
    var_22 = "?!~\x0cEU{\tDN"
    assert var_22 == "?!~\x0cEU{\tDN"
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_21,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_22,
        status=var_22,
    )
    assert isinstance(var_23, data_collection_.SourceCollectionStatus)
    assert var_23.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_23.source_type == "?!~\x0cEU{\tDN"
    assert var_23.status == "?!~\x0cEU{\tDN"
    assert var_23.extracted_count == 0
    assert var_23.new_count == 0
    assert var_23.duplicates_skipped == 0
    assert var_23.error_message == ""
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
    var_25 = "records"
    assert var_25 == "records"
    var_24.handle_data(data=var_25)
    var_24.handle_endtag(tag=var_25)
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
    var_29 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_29
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_30 = "mmYQAP<B`"
    assert var_30 == "mmYQAP<B`"
    var_31 = 3578
    assert var_31 == 3578
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=271.43,
        source_type=var_30,
        status="(p",
        duplicates_skipped=var_31,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_32.__eq__(other=None)
    data_collection_.get_reliable_sources()
    var_35 = data_collection_.SourceCollectionStatus
    var_36 = "?!~\x0cEU{\tDN"
    assert var_36 == "?!~\x0cEU{\tDN"
    var_37 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_36,
        status=var_36,
    )
    assert isinstance(var_37, data_collection_.SourceCollectionStatus)
    assert var_37.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_37.source_type == "?!~\x0cEU{\tDN"
    assert var_37.status == "?!~\x0cEU{\tDN"
    assert var_37.extracted_count == 0
    assert var_37.new_count == 0
    assert var_37.duplicates_skipped == 0
    assert var_37.error_message == ""
    var_2.__eq__(other=var_31)


def test_25():
    var_0 = data_collection_.get_reliable_sources()
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.SourceCollectionStatus
    var_2 = "?!~\x0cEU{\tDN"
    assert var_2 == "?!~\x0cEU{\tDN"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_2,
        status=var_2,
    )
    assert isinstance(var_3, data_collection_.SourceCollectionStatus)
    assert var_3.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_3.source_type == "?!~\x0cEU{\tDN"
    assert var_3.status == "?!~\x0cEU{\tDN"
    assert var_3.extracted_count == 0
    assert var_3.new_count == 0
    assert var_3.duplicates_skipped == 0
    assert var_3.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_4
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_5 = "mmYQAP<B`"
    assert var_5 == "mmYQAP<B`"
    var_6 = 3578
    assert var_6 == 3578
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=271.43,
        source_type=var_5,
        status="(p",
        duplicates_skipped=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_8 = var_7.__eq__(other=None)
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_2,
        source_type=var_2,
        status=var_1,
        error_message=var_1,
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert (
        var_9.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_9.source_name == "?!~\x0cEU{\tDN"
    assert var_9.source_type == "?!~\x0cEU{\tDN"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    var_10 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_10
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_11 = "mmYQAP<B`"
    assert var_11 == "mmYQAP<B`"
    var_12 = 3578
    assert var_12 == 3578
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=271.43,
        source_type=var_11,
        status="(p",
        duplicates_skipped=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_13.__eq__(other=None)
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
    var_16 = data_collection_.SourceCollectionStatus
    var_17 = "?!~\x0cEU{\tDN"
    assert var_17 == "?!~\x0cEU{\tDN"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_17,
        status=var_17,
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_18.source_type == "?!~\x0cEU{\tDN"
    assert var_18.status == "?!~\x0cEU{\tDN"
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped == 0
    assert var_18.error_message == ""
    var_19 = data_collection_.SourceCollectionStatus
    var_20 = "?!~\x0cEU{\tDN"
    assert var_20 == "?!~\x0cEU{\tDN"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_20,
        status=var_20,
    )
    assert isinstance(var_21, data_collection_.SourceCollectionStatus)
    assert var_21.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_21.source_type == "?!~\x0cEU{\tDN"
    assert var_21.status == "?!~\x0cEU{\tDN"
    assert var_21.extracted_count == 0
    assert var_21.new_count == 0
    assert var_21.duplicates_skipped == 0
    assert var_21.error_message == ""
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
    var_23 = "records"
    assert var_23 == "records"
    var_22.handle_data(data=var_23)
    var_22.handle_endtag(tag=var_23)
    var_26 = -546.67
    assert var_26 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_27 = data_collection_.run_automated_collection(timeout=var_26)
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
    var_30 = 1048
    assert var_30 == 1048
    var_31 = -757
    assert var_31 == -757
    var_32 = 100
    assert var_32 == 100
    var_33 = 2
    assert var_33 == 2
    var_34 = data_collection_.CollectionResult(
        sources_evaluated=var_6,
        sources_processed=False,
        sources_succeeded=var_30,
        sources_failed=var_31,
        total_extracted=["R{0\r|!9CX7bGc2@", 381.76, 1749],
        duplicates_skipped=var_32,
        new_records_collected=1524,
        records_persisted=var_33,
        target_csv_path=var_8,
        collected_at=var_16,
        source_statuses=var_0,
    )
    assert isinstance(var_34, data_collection_.CollectionResult)
    assert var_34.sources_evaluated == 3578
    assert var_34.sources_processed is False
    assert var_34.sources_succeeded == 1048
    assert var_34.sources_failed == -757
    assert var_34.total_extracted == ["R{0\r|!9CX7bGc2@", 381.76, 1749]
    assert var_34.duplicates_skipped == 100
    assert var_34.new_records_collected == 1524
    assert var_34.records_persisted == 2
    assert var_34.source_statuses == []
    assert var_34.collected_records == []


def test_26():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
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
    var_6 = data_collection_.SourceCollectionStatus
    var_7 = "?!~\x0cEU{\tDN"
    assert var_7 == "?!~\x0cEU{\tDN"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_7,
        status=var_7,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.status == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    var_3.__eq__(other=var_1)


def test_27():
    var_0 = -546.67
    assert var_0 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(timeout=var_0)
    data_collection_.format_collection_report(result=var_1)
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus
    var_9 = "?!~\x0cEU{\tDN"
    assert var_9 == "?!~\x0cEU{\tDN"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_9,
        status=var_9,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_10.source_type == "?!~\x0cEU{\tDN"
    assert var_10.status == "?!~\x0cEU{\tDN"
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
    var_12 = "records"
    assert var_12 == "records"
    var_11.handle_data(data=var_12)
    var_14 = data_collection_.SourceCollectionStatus
    var_15 = "?!~\x0cEU{\tDN"
    assert var_15 == "?!~\x0cEU{\tDN"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_15,
        status=var_15,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_16.source_type == "?!~\x0cEU{\tDN"
    assert var_16.status == "?!~\x0cEU{\tDN"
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
    var_18 = "records"
    assert var_18 == "records"
    var_17.handle_data(data=var_18)
    var_17.handle_endtag(tag=var_18)
    var_21 = data_collection_.SourceCollectionStatus
    var_22 = "?!~\x0cEU{\tDN"
    assert var_22 == "?!~\x0cEU{\tDN"
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_21,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_22,
        status=var_22,
    )
    assert isinstance(var_23, data_collection_.SourceCollectionStatus)
    assert var_23.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_23.source_type == "?!~\x0cEU{\tDN"
    assert var_23.status == "?!~\x0cEU{\tDN"
    assert var_23.extracted_count == 0
    assert var_23.new_count == 0
    assert var_23.duplicates_skipped == 0
    assert var_23.error_message == ""
    var_24 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_24
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_25 = "mmYQAP<B`"
    assert var_25 == "mmYQAP<B`"
    var_26 = 3578
    assert var_26 == 3578
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=271.43,
        source_type=var_25,
        status="(p",
        duplicates_skipped=var_26,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_27.__eq__(other=None)
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=var_22,
        source_type=var_22,
        status=var_21,
        error_message=var_21,
    )
    assert isinstance(var_29, data_collection_.SourceCollectionStatus)
    assert (
        var_29.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_29.source_name == "?!~\x0cEU{\tDN"
    assert var_29.source_type == "?!~\x0cEU{\tDN"
    assert var_29.extracted_count == 0
    assert var_29.new_count == 0
    assert var_29.duplicates_skipped == 0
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


def test_28():
    var_0 = -546.67
    assert var_0 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(timeout=var_0)
    data_collection_.format_collection_report(result=var_1)
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus
    var_9 = "?!~\x0cEU{\tDN"
    assert var_9 == "?!~\x0cEU{\tDN"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_9,
        status=var_9,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_10.source_type == "?!~\x0cEU{\tDN"
    assert var_10.status == "?!~\x0cEU{\tDN"
    assert var_10.extracted_count == 0
    assert var_10.new_count == 0
    assert var_10.duplicates_skipped == 0
    assert var_10.error_message == ""
    var_11 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_11
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_12 = "mmYQAP<B`"
    assert var_12 == "mmYQAP<B`"
    var_13 = 3578
    assert var_13 == 3578
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=271.43,
        source_type=var_12,
        status="(p",
        duplicates_skipped=var_13,
    )
    assert var_14 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_14.__eq__(other=None)
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=var_9,
        source_type=var_9,
        status=var_8,
        error_message=var_8,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert (
        var_16.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_16.source_name == "?!~\x0cEU{\tDN"
    assert var_16.source_type == "?!~\x0cEU{\tDN"
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped == 0
    var_17 = data_collection_.SourceCollectionStatus
    var_18 = "?!~\x0cEU{\tDN"
    assert var_18 == "?!~\x0cEU{\tDN"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_18,
        status=var_18,
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_19.source_type == "?!~\x0cEU{\tDN"
    assert var_19.status == "?!~\x0cEU{\tDN"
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
    var_21 = "records"
    assert var_21 == "records"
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
    var_24 = data_collection_.SourceCollectionStatus
    var_25 = "?!~\x0cEU{\tDN"
    assert var_25 == "?!~\x0cEU{\tDN"
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_25,
        status=var_25,
    )
    assert isinstance(var_26, data_collection_.SourceCollectionStatus)
    assert var_26.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_26.source_type == "?!~\x0cEU{\tDN"
    assert var_26.status == "?!~\x0cEU{\tDN"
    assert var_26.extracted_count == 0
    assert var_26.new_count == 0
    assert var_26.duplicates_skipped == 0
    assert var_26.error_message == ""
    var_27 = "B\x0b3fo~to6!gBH2T1c"
    assert var_27 == "B\x0b3fo~to6!gBH2T1c"
    var_23.handle_data(data=var_27)


def test_29():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_6 = data_collection_.SourceCollectionStatus
    var_7 = "?!~\x0cEU{\tDN"
    assert var_7 == "?!~\x0cEU{\tDN"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_7,
        status=var_7,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.status == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    var_9 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_9
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_10 = "mmYQAP<B`"
    assert var_10 == "mmYQAP<B`"
    var_11 = 3578
    assert var_11 == 3578
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=271.43,
        source_type=var_10,
        status="(p",
        duplicates_skipped=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_12.__eq__(other=None)
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_7,
        source_type=var_7,
        status=var_6,
        error_message=var_6,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert (
        var_14.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_14.source_name == "?!~\x0cEU{\tDN"
    assert var_14.source_type == "?!~\x0cEU{\tDN"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    var_15 = data_collection_.SourceCollectionStatus
    var_16 = "?!~\x0cEU{\tDN"
    assert var_16 == "?!~\x0cEU{\tDN"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_16,
        status=var_16,
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_17.source_type == "?!~\x0cEU{\tDN"
    assert var_17.status == "?!~\x0cEU{\tDN"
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
    var_19 = "records"
    assert var_19 == "records"
    var_18.handle_data(data=var_19)
    var_18.handle_endtag(tag=var_19)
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


def test_30():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_6 = data_collection_.SourceCollectionStatus
    var_7 = "?!~\x0cEU{\tDN"
    assert var_7 == "?!~\x0cEU{\tDN"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_7,
        status=var_7,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.status == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    var_9 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_9
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_10 = "mmYQAP<B`"
    assert var_10 == "mmYQAP<B`"
    var_11 = 3578
    assert var_11 == 3578
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=271.43,
        source_type=var_10,
        status="(p",
        duplicates_skipped=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_13 = var_12.__eq__(other=None)
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_7,
        source_type=var_7,
        status=var_6,
        error_message=var_6,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert (
        var_14.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_14.source_name == "?!~\x0cEU{\tDN"
    assert var_14.source_type == "?!~\x0cEU{\tDN"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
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
    var_16 = ";;%&ZW;y6:%,QP/xJ7l"
    assert var_16 == ";;%&ZW;y6:%,QP/xJ7l"
    var_17 = "<?\x0cC&gPkI|dG"
    assert var_17 == "<?\x0cC&gPkI|dG"
    var_18 = "?!~\x0cEU{\tDN5nan5?!~\x0cEU{\tDN"
    assert var_18 == "?!~\x0cEU{\tDN5nan5?!~\x0cEU{\tDN"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=True,
        source_name=var_16,
        source_type=var_17,
        status=var_10,
        duplicates_skipped=var_13,
        error_message=var_18,
    )
    assert var_19 == SourceCollectionStatus(
        source_id=True,
        source_name=";;%&ZW;y6:%,QP/xJ7l",
        source_type="<?\x0cC&gPkI|dG",
        status="mmYQAP<B`",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=NotImplemented,
        error_message="?!~\x0cEU{\tDN5nan5?!~\x0cEU{\tDN",
    )


def test_31():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_6 = data_collection_.SourceCollectionStatus
    var_7 = "?!~\x0cEU{\tDN"
    assert var_7 == "?!~\x0cEU{\tDN"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_7,
        status=var_7,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.status == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    var_9 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_9
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_10 = "mmYQAP<B`"
    assert var_10 == "mmYQAP<B`"
    var_11 = 3578
    assert var_11 == 3578
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=271.43,
        source_type=var_10,
        status="(p",
        duplicates_skipped=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_12.__eq__(other=None)
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=var_7,
        source_type=var_7,
        status=var_6,
        error_message=var_6,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert (
        var_14.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_14.source_name == "?!~\x0cEU{\tDN"
    assert var_14.source_type == "?!~\x0cEU{\tDN"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    var_15 = -546.67
    assert var_15 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_16 = data_collection_.run_automated_collection(timeout=var_15)
    data_collection_.format_collection_report(result=var_16)
    var_18 = data_collection_.SourceCollectionStatus
    var_19 = "?!~\x0cEU{\tDN"
    assert var_19 == "?!~\x0cEU{\tDN"
    var_20 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_19,
        status=var_19,
    )
    assert isinstance(var_20, data_collection_.SourceCollectionStatus)
    assert var_20.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_20.source_type == "?!~\x0cEU{\tDN"
    assert var_20.status == "?!~\x0cEU{\tDN"
    assert var_20.extracted_count == 0
    assert var_20.new_count == 0
    assert var_20.duplicates_skipped == 0
    assert var_20.error_message == ""
    var_21 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_21
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_22 = "mmYQAP<B`"
    assert var_22 == "mmYQAP<B`"
    var_23 = 3578
    assert var_23 == 3578
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_21,
        source_name=271.43,
        source_type=var_22,
        status="(p",
        duplicates_skipped=var_23,
    )
    assert var_24 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_24.__eq__(other=None)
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
    var_27 = data_collection_.SourceCollectionStatus
    var_28 = "?!~\x0cEU{\tDN"
    assert var_28 == "?!~\x0cEU{\tDN"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_27,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_28,
        status=var_28,
    )
    assert isinstance(var_29, data_collection_.SourceCollectionStatus)
    assert var_29.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_29.source_type == "?!~\x0cEU{\tDN"
    assert var_29.status == "?!~\x0cEU{\tDN"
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
    var_31 = "records"
    assert var_31 == "records"
    var_30.handle_data(data=var_31)
    var_30.handle_endtag(tag=var_31)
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
    var_35 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_35
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_36 = "mmYQAP<B`"
    assert var_36 == "mmYQAP<B`"
    var_37 = 3578
    assert var_37 == 3578
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=271.43,
        source_type=var_36,
        status="(p",
        duplicates_skipped=var_37,
    )
    assert var_38 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_38.__eq__(other=None)
    data_collection_.get_reliable_sources()
    data_collection_.fetch_raw_collected_data(manager=var_6)


def test_32():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.SourceCollectionStatus
    var_4 = "?!~\x0cEU{\tDN"
    assert var_4 == "?!~\x0cEU{\tDN"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_4,
        status=var_4,
    )
    assert isinstance(var_5, data_collection_.SourceCollectionStatus)
    assert var_5.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_5.source_type == "?!~\x0cEU{\tDN"
    assert var_5.status == "?!~\x0cEU{\tDN"
    assert var_5.extracted_count == 0
    assert var_5.new_count == 0
    assert var_5.duplicates_skipped == 0
    assert var_5.error_message == ""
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
    var_7 = "records"
    assert var_7 == "records"
    var_6.handle_data(data=var_7)
    var_6.handle_endtag(tag=var_7)
    var_10 = True
    assert var_10 is True
    data_collection_.collect_from_registered_sources(persist_to_properties_csv=var_10)


def test_33():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_3.handle_endtag(tag=var_4)
    var_3.handle_data(data=var_0)


def test_34():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_3.handle_endtag(tag=var_4)
    var_3.handle_data(data=var_0)
    var_8 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_8
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_9 = "mmYQAP<B`"
    assert var_9 == "mmYQAP<B`"
    var_10 = 3578
    assert var_10 == 3578
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=271.43,
        source_type=var_9,
        status="(p",
        duplicates_skipped=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_11.__eq__(other=None)
    var_13 = "Thu script"
    assert var_13 == "Thu script"
    var_14 = "dI>.j*m`."
    assert var_14 == "dI>.j*m`."
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=b"6\xe1",
        source_name=var_13,
        source_type=var_14,
        status=var_0,
        duplicates_skipped=var_10,
    )
    assert isinstance(var_15, data_collection_.SourceCollectionStatus)
    assert var_15.source_id == b"6\xe1"
    assert var_15.source_name == "Thu script"
    assert var_15.source_type == "dI>.j*m`."
    assert var_15.extracted_count == 0
    assert var_15.new_count == 0
    assert var_15.duplicates_skipped == 3578
    assert var_15.error_message == ""


def test_35():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_1,
        source_type=var_1,
        status=var_0,
        error_message=var_0,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert (
        var_8.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_8.source_name == "?!~\x0cEU{\tDN"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    var_9 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_9
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_10 = "mmYQAP<B`"
    assert var_10 == "mmYQAP<B`"
    var_11 = 3578
    assert var_11 == 3578
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=271.43,
        source_type=var_10,
        status="(p",
        duplicates_skipped=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_12.__eq__(other=None)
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
    var_15 = data_collection_.SourceCollectionStatus
    var_16 = "?!~\x0cEU{\tDN"
    assert var_16 == "?!~\x0cEU{\tDN"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_16,
        status=var_16,
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_17.source_type == "?!~\x0cEU{\tDN"
    assert var_17.status == "?!~\x0cEU{\tDN"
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
    var_19 = "records"
    assert var_19 == "records"
    var_18.handle_data(data=var_19)
    var_18.handle_endtag(tag=var_19)
    var_18.handle_data(data=var_15)
    var_23 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_23
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_24 = "mmYQAP<B`"
    assert var_24 == "mmYQAP<B`"
    var_25 = 3578
    assert var_25 == 3578
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=271.43,
        source_type=var_24,
        status="(p",
        duplicates_skipped=var_25,
    )
    assert var_26 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_26.__eq__(other=None)
    var_28 = data_collection_.SourceCollectionStatus
    var_29 = "?!~\x0cEU{\tDN"
    assert var_29 == "?!~\x0cEU{\tDN"
    var_30 = data_collection_.SourceCollectionStatus(
        source_id=var_28,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_29,
        status=var_29,
    )
    assert isinstance(var_30, data_collection_.SourceCollectionStatus)
    assert var_30.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_30.source_type == "?!~\x0cEU{\tDN"
    assert var_30.status == "?!~\x0cEU{\tDN"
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
    var_32 = "records"
    assert var_32 == "records"
    var_31.handle_data(data=var_32)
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
    var_35 = -546.67
    assert var_35 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_36 = data_collection_.run_automated_collection(timeout=var_35)
    data_collection_.format_collection_report(result=var_36)
    var_38 = data_collection_.SourceCollectionStatus
    var_39 = "?!~\x0cEU{\tDN"
    assert var_39 == "?!~\x0cEU{\tDN"
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=var_38,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_39,
        status=var_39,
    )
    assert isinstance(var_40, data_collection_.SourceCollectionStatus)
    assert var_40.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_40.source_type == "?!~\x0cEU{\tDN"
    assert var_40.status == "?!~\x0cEU{\tDN"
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
    var_42 = "records"
    assert var_42 == "records"
    var_41.handle_data(data=var_42)
    var_41.handle_endtag(tag=var_42)
    var_45 = data_collection_.SourceCollectionStatus
    var_46 = "?!~\x0cEU{\tDN"
    assert var_46 == "?!~\x0cEU{\tDN"
    var_47 = data_collection_.SourceCollectionStatus(
        source_id=var_45,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_46,
        status=var_46,
    )
    assert isinstance(var_47, data_collection_.SourceCollectionStatus)
    assert var_47.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_47.source_type == "?!~\x0cEU{\tDN"
    assert var_47.status == "?!~\x0cEU{\tDN"
    assert var_47.extracted_count == 0
    assert var_47.new_count == 0
    assert var_47.duplicates_skipped == 0
    assert var_47.error_message == ""
    data_collection_.format_collection_report(result=var_36)


def test_36():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_3.handle_endtag(tag=var_4)
    var_7 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_7
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_8 = "mmYQAP<B`"
    assert var_8 == "mmYQAP<B`"
    var_9 = 3578
    assert var_9 == 3578
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=271.43,
        source_type=var_8,
        status="(p",
        duplicates_skipped=var_9,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_10.__eq__(other=None)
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
    var_13 = -546.67
    assert var_13 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_14 = data_collection_.run_automated_collection(timeout=var_13)
    data_collection_.format_collection_report(result=var_14)
    var_16 = data_collection_.SourceCollectionStatus
    var_17 = "?!~\x0cEU{\tDN"
    assert var_17 == "?!~\x0cEU{\tDN"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_17,
        status=var_17,
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_18.source_type == "?!~\x0cEU{\tDN"
    assert var_18.status == "?!~\x0cEU{\tDN"
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped == 0
    assert var_18.error_message == ""
    var_19 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_19
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_20 = "mmYQAP<B`"
    assert var_20 == "mmYQAP<B`"
    var_21 = 3578
    assert var_21 == 3578
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=271.43,
        source_type=var_20,
        status="(p",
        duplicates_skipped=var_21,
    )
    assert var_22 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_22.__eq__(other=None)
    var_24 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=var_17,
        source_type=var_17,
        status=var_16,
        error_message=var_16,
    )
    assert isinstance(var_24, data_collection_.SourceCollectionStatus)
    assert (
        var_24.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_24.source_name == "?!~\x0cEU{\tDN"
    assert var_24.source_type == "?!~\x0cEU{\tDN"
    assert var_24.extracted_count == 0
    assert var_24.new_count == 0
    assert var_24.duplicates_skipped == 0
    var_25 = data_collection_.SourceCollectionStatus
    var_26 = "?!~\x0cEU{\tDN"
    assert var_26 == "?!~\x0cEU{\tDN"
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_26,
        status=var_26,
    )
    assert isinstance(var_27, data_collection_.SourceCollectionStatus)
    assert var_27.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_27.source_type == "?!~\x0cEU{\tDN"
    assert var_27.status == "?!~\x0cEU{\tDN"
    assert var_27.extracted_count == 0
    assert var_27.new_count == 0
    assert var_27.duplicates_skipped == 0
    assert var_27.error_message == ""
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
    var_29 = "records"
    assert var_29 == "records"
    var_28.handle_data(data=var_29)
    var_28.handle_endtag(tag=var_29)
    var_28.handle_data(data=var_25)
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
    var_3.handle_data(data=var_8)


def test_37():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_1,
        source_type=var_1,
        status=var_0,
        error_message=var_0,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert (
        var_8.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_8.source_name == "?!~\x0cEU{\tDN"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    var_9 = data_collection_.SourceCollectionStatus
    var_10 = "?!~\x0cEU{\tDN"
    assert var_10 == "?!~\x0cEU{\tDN"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_10,
        status=var_10,
    )
    assert isinstance(var_11, data_collection_.SourceCollectionStatus)
    assert var_11.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_11.source_type == "?!~\x0cEU{\tDN"
    assert var_11.status == "?!~\x0cEU{\tDN"
    assert var_11.extracted_count == 0
    assert var_11.new_count == 0
    assert var_11.duplicates_skipped == 0
    assert var_11.error_message == ""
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
    var_13 = "records"
    assert var_13 == "records"
    var_12.handle_data(data=var_13)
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
    var_16 = data_collection_.SourceCollectionStatus
    var_17 = "?!~\x0cEU{\tDN"
    assert var_17 == "?!~\x0cEU{\tDN"
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_16,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_17,
        status=var_17,
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert var_18.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_18.source_type == "?!~\x0cEU{\tDN"
    assert var_18.status == "?!~\x0cEU{\tDN"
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
    var_20 = "records"
    assert var_20 == "records"
    var_19.handle_data(data=var_20)
    var_19.handle_endtag(tag=var_20)
    data_collection_.get_reliable_sources()
    var_24 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_24
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_25 = "mmYQAP<B`"
    assert var_25 == "mmYQAP<B`"
    var_26 = 3578
    assert var_26 == 3578
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=271.43,
        source_type=var_25,
        status="(p",
        duplicates_skipped=var_26,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_27.__eq__(other=None)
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
    var_30 = -546.67
    assert var_30 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_31 = data_collection_.run_automated_collection(timeout=var_30)
    data_collection_.format_collection_report(result=var_31)
    var_33 = data_collection_.SourceCollectionStatus
    var_34 = "?!~\x0cEU{\tDN"
    assert var_34 == "?!~\x0cEU{\tDN"
    var_35 = data_collection_.SourceCollectionStatus(
        source_id=var_33,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_34,
        status=var_34,
    )
    assert isinstance(var_35, data_collection_.SourceCollectionStatus)
    assert var_35.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_35.source_type == "?!~\x0cEU{\tDN"
    assert var_35.status == "?!~\x0cEU{\tDN"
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
    var_37 = "records"
    assert var_37 == "records"
    var_36.handle_data(data=var_37)
    var_36.handle_endtag(tag=var_37)
    var_36.handle_data(data=var_33)
    var_41 = data_collection_.SourceCollectionStatus
    var_42 = "?!~\x0cEU{\tDN"
    assert var_42 == "?!~\x0cEU{\tDN"
    var_43 = data_collection_.SourceCollectionStatus(
        source_id=var_41,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_42,
        status=var_42,
    )
    assert isinstance(var_43, data_collection_.SourceCollectionStatus)
    assert var_43.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_43.source_type == "?!~\x0cEU{\tDN"
    assert var_43.status == "?!~\x0cEU{\tDN"
    assert var_43.extracted_count == 0
    assert var_43.new_count == 0
    assert var_43.duplicates_skipped == 0
    assert var_43.error_message == ""
    var_31.__eq__(other=var_33)


@pytest.mark.xfail(strict=True)
def test_38():
    var_0 = data_collection_.generate_mock_collected_properties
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
        records=var_0, source_csv_path=var_0, target_csv_path=True
    )


@pytest.mark.xfail(strict=True)
def test_39():
    var_0 = data_collection_.deduplicate_property_records
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.import_csv_properties(file_path=var_0, target_csv_path=var_0)


def test_40():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = var_3.__eq__(other=None)
    with pytest.raises(InvalidSourceDataError):
        data_collection_.DataSource.from_dict(data=var_4)


@pytest.mark.xfail(strict=True)
def test_41():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = var_3.__eq__(other=None)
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
    var_5.handle_starttag(tag=var_4, attrs=[])


@pytest.mark.xfail(strict=True)
def test_42():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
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
    var_5.handle_endtag(tag=var_2)


@pytest.mark.xfail(strict=True)
def test_43():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
    data_collection_.extract_property_records(raw_payload=var_1)


@pytest.mark.xfail(strict=True)
def test_44():
    data_collection_.extract_collected_property_locations(records=None, persist=False)


@pytest.mark.xfail(strict=True)
def test_45():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
    data_collection_.extract_collected_property_prices(
        records=var_3,
        source_csv_path=var_5,
        target_csv_path=complex(2533.8359, 806.413169),
    )


@pytest.mark.xfail(strict=True)
def test_46():
    data_collection_.extract_collected_property_locations(
        source_csv_path={"sun": True}, persist=complex(504.8987, -47.35)
    )


@pytest.mark.xfail(strict=True)
def test_47():
    data_collection_.extract_collected_property_specifications()


@pytest.mark.xfail(strict=True)
def test_48():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
    data_collection_.extract_collected_property_prices()


@pytest.mark.xfail(strict=True)
def test_49():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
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
    data_collection_.PathBase.home()


@pytest.mark.xfail(strict=True)
def test_50():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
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
    data_collection_.extract_property_records(raw_payload=1000000.0, source=var_0)


@pytest.mark.xfail(strict=True)
def test_51():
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
    var_1 = data_collection_.SourceCollectionStatus
    var_2 = "?!~\x0cEU{\tDN"
    assert var_2 == "?!~\x0cEU{\tDN"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_2,
        status=var_2,
    )
    assert isinstance(var_3, data_collection_.SourceCollectionStatus)
    assert var_3.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_3.source_type == "?!~\x0cEU{\tDN"
    assert var_3.status == "?!~\x0cEU{\tDN"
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
    var_5 = "records"
    assert var_5 == "records"
    var_4.handle_data(data=var_5)
    var_7 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_7
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_8 = "mmYQAP<B`"
    assert var_8 == "mmYQAP<B`"
    var_9 = 3578
    assert var_9 == 3578
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=271.43,
        source_type=var_8,
        status="(p",
        duplicates_skipped=var_9,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_10.__eq__(other=None)
    var_12 = data_collection_.SourceCollectionStatus
    var_13 = "?!~\x0cEU{\tDN"
    assert var_13 == "?!~\x0cEU{\tDN"
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_13,
        status=var_13,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert var_14.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_14.source_type == "?!~\x0cEU{\tDN"
    assert var_14.status == "?!~\x0cEU{\tDN"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    assert var_14.error_message == ""
    var_15 = data_collection_.SourceCollectionStatus
    var_16 = "?!~\x0cEU{\tDN"
    assert var_16 == "?!~\x0cEU{\tDN"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_16,
        status=var_16,
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_17.source_type == "?!~\x0cEU{\tDN"
    assert var_17.status == "?!~\x0cEU{\tDN"
    assert var_17.extracted_count == 0
    assert var_17.new_count == 0
    assert var_17.duplicates_skipped == 0
    assert var_17.error_message == ""
    var_18 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_18
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_19 = "mmYQAP<B`"
    assert var_19 == "mmYQAP<B`"
    var_20 = 3578
    assert var_20 == 3578
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=271.43,
        source_type=var_19,
        status="(p",
        duplicates_skipped=var_20,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_21.__eq__(other=None)
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=var_16,
        source_type=var_16,
        status=var_15,
        error_message=var_15,
    )
    assert isinstance(var_23, data_collection_.SourceCollectionStatus)
    assert (
        var_23.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_23.source_name == "?!~\x0cEU{\tDN"
    assert var_23.source_type == "?!~\x0cEU{\tDN"
    assert var_23.extracted_count == 0
    assert var_23.new_count == 0
    assert var_23.duplicates_skipped == 0
    var_24 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_24
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_25 = "mmYQAP<B`"
    assert var_25 == "mmYQAP<B`"
    var_26 = 3578
    assert var_26 == 3578
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=271.43,
        source_type=var_25,
        status="(p",
        duplicates_skipped=var_26,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_27.__eq__(other=None)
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
    data_collection_.collect_records_from_source(source=var_15)


@pytest.mark.xfail(strict=True)
def test_52():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_1,
        source_type=var_1,
        status=var_0,
        error_message=var_0,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert (
        var_8.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_8.source_name == "?!~\x0cEU{\tDN"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    var_9 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_9
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_10 = "mmYQAP<B`"
    assert var_10 == "mmYQAP<B`"
    var_11 = 3578
    assert var_11 == 3578
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=271.43,
        source_type=var_10,
        status="(p",
        duplicates_skipped=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_12.__eq__(other=None)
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
    var_15 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_15
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_16 = "mmYQAP<B`"
    assert var_16 == "mmYQAP<B`"
    var_17 = 3578
    assert var_17 == 3578
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=271.43,
        source_type=var_16,
        status="(p",
        duplicates_skipped=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_18.__eq__(other=None)
    data_collection_.collect_from_registered_sources(
        manager=var_4, min_reliability=var_3, persist_to_properties_csv=901.78
    )


@pytest.mark.xfail(strict=True)
def test_53():
    var_0 = -831.76
    assert var_0 == pytest.approx(-831.76, abs=0.01, rel=0.01)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    data_collection_.run_automated_collection(min_reliability=var_0, timeout=var_0)


@pytest.mark.xfail(strict=True)
def test_54():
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
    var_1 = data_collection_.SourceCollectionStatus
    var_2 = "?!~\x0cEU{\tDN"
    assert var_2 == "?!~\x0cEU{\tDN"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_2,
        status=var_2,
    )
    assert isinstance(var_3, data_collection_.SourceCollectionStatus)
    assert var_3.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_3.source_type == "?!~\x0cEU{\tDN"
    assert var_3.status == "?!~\x0cEU{\tDN"
    assert var_3.extracted_count == 0
    assert var_3.new_count == 0
    assert var_3.duplicates_skipped == 0
    assert var_3.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_4
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_5 = "mmYQAP<B`"
    assert var_5 == "mmYQAP<B`"
    var_6 = 3578
    assert var_6 == 3578
    var_7 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=271.43,
        source_type=var_5,
        status="(p",
        duplicates_skipped=var_6,
    )
    assert var_7 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_7.__eq__(other=None)
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=var_2,
        source_type=var_2,
        status=var_1,
        error_message=var_1,
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert (
        var_9.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_9.source_name == "?!~\x0cEU{\tDN"
    assert var_9.source_type == "?!~\x0cEU{\tDN"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    data_collection_.extract_collected_property_prices(records=var_3)


@pytest.mark.xfail(strict=True)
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
    var_1 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_1
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_2 = "mmYQAP<B`"
    assert var_2 == "mmYQAP<B`"
    var_3 = 3578
    assert var_3 == 3578
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=271.43,
        source_type=var_2,
        status="(p",
        duplicates_skipped=var_3,
    )
    assert var_4 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=None)
    var_6 = data_collection_.SourceCollectionStatus
    var_7 = "?!~\x0cEU{\tDN"
    assert var_7 == "?!~\x0cEU{\tDN"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_7,
        status=var_7,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.status == "?!~\x0cEU{\tDN"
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
    var_10 = "records"
    assert var_10 == "records"
    var_9.handle_data(data=var_10)
    var_9.handle_endtag(tag=var_10)
    data_collection_.generate_mock_collected_properties(count="Iy", manager=var_0)


@pytest.mark.xfail(strict=True)
def test_56():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_6 = -546.67
    assert var_6 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_7 = data_collection_.run_automated_collection(timeout=var_6)
    data_collection_.format_collection_report(result=var_7)
    var_9 = data_collection_.SourceCollectionStatus
    var_10 = "?!~\x0cEU{\tDN"
    assert var_10 == "?!~\x0cEU{\tDN"
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_10,
        status=var_10,
    )
    assert isinstance(var_11, data_collection_.SourceCollectionStatus)
    assert var_11.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_11.source_type == "?!~\x0cEU{\tDN"
    assert var_11.status == "?!~\x0cEU{\tDN"
    assert var_11.extracted_count == 0
    assert var_11.new_count == 0
    assert var_11.duplicates_skipped == 0
    assert var_11.error_message == ""
    var_12 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_12
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_13 = "mmYQAP<B`"
    assert var_13 == "mmYQAP<B`"
    var_14 = 3578
    assert var_14 == 3578
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=271.43,
        source_type=var_13,
        status="(p",
        duplicates_skipped=var_14,
    )
    assert var_15 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_15.__eq__(other=None)
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=var_10,
        source_type=var_10,
        status=var_9,
        error_message=var_9,
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert (
        var_17.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_17.source_name == "?!~\x0cEU{\tDN"
    assert var_17.source_type == "?!~\x0cEU{\tDN"
    assert var_17.extracted_count == 0
    assert var_17.new_count == 0
    assert var_17.duplicates_skipped == 0
    data_collection_.format_collection_report(result=True)


@pytest.mark.xfail(strict=True)
def test_57():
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
    var_1 = data_collection_.SourceCollectionStatus
    var_2 = "?!~\x0cEU{\tDN"
    assert var_2 == "?!~\x0cEU{\tDN"
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_2,
        status=var_2,
    )
    assert isinstance(var_3, data_collection_.SourceCollectionStatus)
    assert var_3.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_3.source_type == "?!~\x0cEU{\tDN"
    assert var_3.status == "?!~\x0cEU{\tDN"
    assert var_3.extracted_count == 0
    assert var_3.new_count == 0
    assert var_3.duplicates_skipped == 0
    assert var_3.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4 = data_collection_.SourceCollectionStatus
    var_5 = "?!~\x0cEU{\tDN"
    assert var_5 == "?!~\x0cEU{\tDN"
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_4,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_5,
        status=var_5,
    )
    assert isinstance(var_6, data_collection_.SourceCollectionStatus)
    assert var_6.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_6.source_type == "?!~\x0cEU{\tDN"
    assert var_6.status == "?!~\x0cEU{\tDN"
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
    var_8 = "records"
    assert var_8 == "records"
    var_7.handle_data(data=var_8)
    var_10 = -546.67
    assert var_10 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_11 = data_collection_.run_automated_collection(timeout=var_10)
    data_collection_.format_collection_report(result=var_11)
    var_13 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_13
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_14 = "mmYQAP<B`"
    assert var_14 == "mmYQAP<B`"
    var_15 = 3578
    assert var_15 == 3578
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name=271.43,
        source_type=var_14,
        status="(p",
        duplicates_skipped=var_15,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_16.__eq__(other=None)
    var_18 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_18
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_19 = "mmYQAP<B`"
    assert var_19 == "mmYQAP<B`"
    var_20 = 3578
    assert var_20 == 3578
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_18,
        source_name=271.43,
        source_type=var_19,
        status="(p",
        duplicates_skipped=var_20,
    )
    assert var_21 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_21.__eq__(other=None)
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
    var_0.handle_endtag(tag=var_1)


@pytest.mark.xfail(strict=True)
def test_58():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    data_collection_.get_reliable_sources()
    var_4 = -546.67
    assert var_4 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_5 = data_collection_.run_automated_collection(timeout=var_4)
    data_collection_.format_collection_report(result=var_5)
    var_7 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_7
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_8 = "mmYQAP<B`"
    assert var_8 == "mmYQAP<B`"
    var_9 = 3578
    assert var_9 == 3578
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=271.43,
        source_type=var_8,
        status="(p",
        duplicates_skipped=var_9,
    )
    assert var_10 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_10.__eq__(other=None)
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
    var_13 = data_collection_.SourceCollectionStatus
    var_14 = "?!~\x0cEU{\tDN"
    assert var_14 == "?!~\x0cEU{\tDN"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_14,
        status=var_14,
    )
    assert isinstance(var_15, data_collection_.SourceCollectionStatus)
    assert var_15.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_15.source_type == "?!~\x0cEU{\tDN"
    assert var_15.status == "?!~\x0cEU{\tDN"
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
    var_17 = "records"
    assert var_17 == "records"
    var_16.handle_data(data=var_17)
    var_16.handle_endtag(tag=var_17)
    data_collection_.extract_property_records(
        raw_payload="Source CSV file of collected properties (default: "
    )


@pytest.mark.xfail(strict=True)
def test_59():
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
    var_1 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_1
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_2 = "mmYQAP<B`"
    assert var_2 == "mmYQAP<B`"
    var_3 = 3578
    assert var_3 == 3578
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=271.43,
        source_type=var_2,
        status="(p",
        duplicates_skipped=var_3,
    )
    assert var_4 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=None)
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
    var_7 = data_collection_.SourceCollectionStatus
    var_8 = "?!~\x0cEU{\tDN"
    assert var_8 == "?!~\x0cEU{\tDN"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_8,
        status=var_8,
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_9.source_type == "?!~\x0cEU{\tDN"
    assert var_9.status == "?!~\x0cEU{\tDN"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
    var_10 = data_collection_.SourceCollectionStatus
    var_11 = "?!~\x0cEU{\tDN"
    assert var_11 == "?!~\x0cEU{\tDN"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_11,
        status=var_11,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_12.source_type == "?!~\x0cEU{\tDN"
    assert var_12.status == "?!~\x0cEU{\tDN"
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
    var_14 = "records"
    assert var_14 == "records"
    var_13.handle_data(data=var_14)
    var_13.handle_endtag(tag=var_14)
    var_17 = -546.67
    assert var_17 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_18 = data_collection_.run_automated_collection(timeout=var_17)
    data_collection_.format_collection_report(result=var_18)
    var_20 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_20
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_21 = "mmYQAP<B`"
    assert var_21 == "mmYQAP<B`"
    var_22 = 3578
    assert var_22 == 3578
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=271.43,
        source_type=var_21,
        status="(p",
        duplicates_skipped=var_22,
    )
    assert var_23 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_23.__eq__(other=None)
    var_25 = data_collection_.SourceCollectionStatus
    var_26 = "?!~\x0cEU{\tDN"
    assert var_26 == "?!~\x0cEU{\tDN"
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_25,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_26,
        status=var_26,
    )
    assert isinstance(var_27, data_collection_.SourceCollectionStatus)
    assert var_27.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_27.source_type == "?!~\x0cEU{\tDN"
    assert var_27.status == "?!~\x0cEU{\tDN"
    assert var_27.extracted_count == 0
    assert var_27.new_count == 0
    assert var_27.duplicates_skipped == 0
    assert var_27.error_message == ""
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
    var_29 = "records"
    assert var_29 == "records"
    var_28.handle_data(data=var_29)
    var_31 = data_collection_.SourceCollectionStatus
    var_32 = "?!~\x0cEU{\tDN"
    assert var_32 == "?!~\x0cEU{\tDN"
    var_33 = data_collection_.SourceCollectionStatus(
        source_id=var_31,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_32,
        status=var_32,
    )
    assert isinstance(var_33, data_collection_.SourceCollectionStatus)
    assert var_33.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_33.source_type == "?!~\x0cEU{\tDN"
    assert var_33.status == "?!~\x0cEU{\tDN"
    assert var_33.extracted_count == 0
    assert var_33.new_count == 0
    assert var_33.duplicates_skipped == 0
    assert var_33.error_message == ""
    var_34 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_34
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_35 = "mmYQAP<B`"
    assert var_35 == "mmYQAP<B`"
    var_36 = 3578
    assert var_36 == 3578
    var_37 = data_collection_.SourceCollectionStatus(
        source_id=var_34,
        source_name=271.43,
        source_type=var_35,
        status="(p",
        duplicates_skipped=var_36,
    )
    assert var_37 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_37.__eq__(other=None)
    var_39 = data_collection_.SourceCollectionStatus(
        source_id=var_34,
        source_name=var_32,
        source_type=var_32,
        status=var_31,
        error_message=var_31,
    )
    assert isinstance(var_39, data_collection_.SourceCollectionStatus)
    assert (
        var_39.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_39.source_name == "?!~\x0cEU{\tDN"
    assert var_39.source_type == "?!~\x0cEU{\tDN"
    assert var_39.extracted_count == 0
    assert var_39.new_count == 0
    assert var_39.duplicates_skipped == 0
    data_collection_.import_csv_properties(file_path={})


@pytest.mark.xfail(strict=True)
def test_60():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_1,
        source_type=var_1,
        status=var_0,
        error_message=var_0,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert (
        var_8.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_8.source_name == "?!~\x0cEU{\tDN"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    var_9 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_9
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_10 = "mmYQAP<B`"
    assert var_10 == "mmYQAP<B`"
    var_11 = 3578
    assert var_11 == 3578
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=271.43,
        source_type=var_10,
        status="(p",
        duplicates_skipped=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_12.__eq__(other=None)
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
    data_collection_.import_csv_properties(file_path=b"P$s\xd0\x82\x8c\x00\xeeWcW\x8e")


@pytest.mark.xfail(strict=True)
def test_61():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_3.handle_endtag(tag=var_4)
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
    var_8 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_8
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_9 = "mmYQAP<B`"
    assert var_9 == "mmYQAP<B`"
    var_10 = 3578
    assert var_10 == 3578
    var_11 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=271.43,
        source_type=var_9,
        status="(p",
        duplicates_skipped=var_10,
    )
    assert var_11 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_11.__eq__(other=None)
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
    data_collection_.extract_collected_property_prices()


@pytest.mark.xfail(strict=True)
def test_62():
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
    data_collection_.get_reliable_sources()
    var_2 = data_collection_.SourceCollectionStatus
    var_3 = "?!~\x0cEU{\tDN"
    assert var_3 == "?!~\x0cEU{\tDN"
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_3,
        status=var_3,
    )
    assert isinstance(var_4, data_collection_.SourceCollectionStatus)
    assert var_4.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_4.source_type == "?!~\x0cEU{\tDN"
    assert var_4.status == "?!~\x0cEU{\tDN"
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
    var_6 = "records"
    assert var_6 == "records"
    var_5.handle_data(data=var_6)
    var_5.handle_endtag(tag=var_6)
    var_9 = -546.67
    assert var_9 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_10 = data_collection_.run_automated_collection(timeout=var_9)
    data_collection_.format_collection_report(result=var_10)
    var_12 = data_collection_.SourceCollectionStatus
    var_13 = "?!~\x0cEU{\tDN"
    assert var_13 == "?!~\x0cEU{\tDN"
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_13,
        status=var_13,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert var_14.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_14.source_type == "?!~\x0cEU{\tDN"
    assert var_14.status == "?!~\x0cEU{\tDN"
    assert var_14.extracted_count == 0
    assert var_14.new_count == 0
    assert var_14.duplicates_skipped == 0
    assert var_14.error_message == ""
    var_15 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_15
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_16 = "mmYQAP<B`"
    assert var_16 == "mmYQAP<B`"
    var_17 = 3578
    assert var_17 == 3578
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=271.43,
        source_type=var_16,
        status="(p",
        duplicates_skipped=var_17,
    )
    assert var_18 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_18.__eq__(other=None)
    var_20 = data_collection_.SourceCollectionStatus
    var_21 = "?!~\x0cEU{\tDN"
    assert var_21 == "?!~\x0cEU{\tDN"
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_21,
        status=var_21,
    )
    assert isinstance(var_22, data_collection_.SourceCollectionStatus)
    assert var_22.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_22.source_type == "?!~\x0cEU{\tDN"
    assert var_22.status == "?!~\x0cEU{\tDN"
    assert var_22.extracted_count == 0
    assert var_22.new_count == 0
    assert var_22.duplicates_skipped == 0
    assert var_22.error_message == ""
    var_23 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_23
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_24 = "mmYQAP<B`"
    assert var_24 == "mmYQAP<B`"
    var_25 = 3578
    assert var_25 == 3578
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=271.43,
        source_type=var_24,
        status="(p",
        duplicates_skipped=var_25,
    )
    assert var_26 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_26.__eq__(other=None)
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=var_21,
        source_type=var_21,
        status=var_20,
        error_message=var_20,
    )
    assert isinstance(var_28, data_collection_.SourceCollectionStatus)
    assert (
        var_28.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_28.source_name == "?!~\x0cEU{\tDN"
    assert var_28.source_type == "?!~\x0cEU{\tDN"
    assert var_28.extracted_count == 0
    assert var_28.new_count == 0
    assert var_28.duplicates_skipped == 0
    var_29 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_29
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_30 = "mmYQAP<B`"
    assert var_30 == "mmYQAP<B`"
    var_31 = 3578
    assert var_31 == 3578
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=271.43,
        source_type=var_30,
        status="(p",
        duplicates_skipped=var_31,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_32.__eq__(other=None)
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
    data_collection_.collect_from_csv_source(source=var_34)


@pytest.mark.xfail(strict=True)
def test_63():
    var_0 = -546.67
    assert var_0 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(timeout=var_0)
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
    var_4 = data_collection_.get_reliable_sources()
    var_5 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_5
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_6 = "mmYQAP<B`"
    assert var_6 == "mmYQAP<B`"
    var_7 = 3578
    assert var_7 == 3578
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_5,
        source_name=271.43,
        source_type=var_6,
        status="(p",
        duplicates_skipped=var_7,
    )
    assert var_8 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_8.__eq__(other=None)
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
    var_11 = data_collection_.SourceCollectionStatus
    var_12 = "?!~\x0cEU{\tDN"
    assert var_12 == "?!~\x0cEU{\tDN"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_12,
        status=var_12,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_13.source_type == "?!~\x0cEU{\tDN"
    assert var_13.status == "?!~\x0cEU{\tDN"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    assert var_13.error_message == ""
    var_14 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_14
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_15 = "mmYQAP<B`"
    assert var_15 == "mmYQAP<B`"
    var_16 = 3578
    assert var_16 == 3578
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=271.43,
        source_type=var_15,
        status="(p",
        duplicates_skipped=var_16,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_17.__eq__(other=None)
    var_19 = data_collection_.SourceCollectionStatus
    var_20 = "?!~\x0cEU{\tDN"
    assert var_20 == "?!~\x0cEU{\tDN"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_20,
        status=var_20,
    )
    assert isinstance(var_21, data_collection_.SourceCollectionStatus)
    assert var_21.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_21.source_type == "?!~\x0cEU{\tDN"
    assert var_21.status == "?!~\x0cEU{\tDN"
    assert var_21.extracted_count == 0
    assert var_21.new_count == 0
    assert var_21.duplicates_skipped == 0
    assert var_21.error_message == ""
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
    var_23 = "records"
    assert var_23 == "records"
    var_22.handle_data(data=var_23)
    var_22.handle_endtag(tag=var_23)
    var_26 = data_collection_.SourceCollectionStatus
    var_27 = "?!~\x0cEU{\tDN"
    assert var_27 == "?!~\x0cEU{\tDN"
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_26,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_27,
        status=var_27,
    )
    assert isinstance(var_28, data_collection_.SourceCollectionStatus)
    assert var_28.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_28.source_type == "?!~\x0cEU{\tDN"
    assert var_28.status == "?!~\x0cEU{\tDN"
    assert var_28.extracted_count == 0
    assert var_28.new_count == 0
    assert var_28.duplicates_skipped == 0
    assert var_28.error_message == ""
    var_29 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_29
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_30 = "mmYQAP<B`"
    assert var_30 == "mmYQAP<B`"
    var_31 = 3578
    assert var_31 == 3578
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=271.43,
        source_type=var_30,
        status="(p",
        duplicates_skipped=var_31,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_32.__eq__(other=None)
    var_34 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=var_27,
        source_type=var_27,
        status=var_26,
        error_message=var_26,
    )
    assert isinstance(var_34, data_collection_.SourceCollectionStatus)
    assert (
        var_34.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_34.source_name == "?!~\x0cEU{\tDN"
    assert var_34.source_type == "?!~\x0cEU{\tDN"
    assert var_34.extracted_count == 0
    assert var_34.new_count == 0
    assert var_34.duplicates_skipped == 0
    var_35 = data_collection_.SourceCollectionStatus
    var_36 = "?!~\x0cEU{\tDN"
    assert var_36 == "?!~\x0cEU{\tDN"
    var_37 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_36,
        status=var_36,
    )
    assert isinstance(var_37, data_collection_.SourceCollectionStatus)
    assert var_37.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_37.source_type == "?!~\x0cEU{\tDN"
    assert var_37.status == "?!~\x0cEU{\tDN"
    assert var_37.extracted_count == 0
    assert var_37.new_count == 0
    assert var_37.duplicates_skipped == 0
    assert var_37.error_message == ""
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
    var_39 = "records"
    assert var_39 == "records"
    var_38.handle_data(data=var_39)
    var_22.handle_starttag(tag=5604, attrs=var_4)


@pytest.mark.xfail(strict=True)
def test_64():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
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
    var_6 = data_collection_.SourceCollectionStatus
    var_7 = "?!~\x0cEU{\tDN"
    assert var_7 == "?!~\x0cEU{\tDN"
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_7,
        status=var_7,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert var_8.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.status == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    assert var_8.error_message == ""
    var_9 = -546.67
    assert var_9 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_10 = data_collection_.run_automated_collection(timeout=var_9)
    data_collection_.format_collection_report(result=var_10)
    data_collection_.import_csv_properties(file_path=var_10)


@pytest.mark.xfail(strict=True)
def test_65():
    var_0 = data_collection_.DataSourceManager(repository=())
    assert (
        f"{type(var_0).__module__}.{type(var_0).__qualname__}"
        == "src.data_sources.DataSourceManager"
    )
    assert var_0.repository == ()
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "=fpB}q4QCUI"
    assert var_1 == "=fpB}q4QCUI"
    var_0.remove_source(identifier=var_1)


@pytest.mark.xfail(strict=True)
def test_66():
    var_0 = -546.67
    assert var_0 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(timeout=var_0)
    data_collection_.format_collection_report(result=var_1)
    var_3 = data_collection_.SourceCollectionStatus
    var_4 = "?!~\x0cEU{\tDN"
    assert var_4 == "?!~\x0cEU{\tDN"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_4,
        status=var_4,
    )
    assert isinstance(var_5, data_collection_.SourceCollectionStatus)
    assert var_5.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_5.source_type == "?!~\x0cEU{\tDN"
    assert var_5.status == "?!~\x0cEU{\tDN"
    assert var_5.extracted_count == 0
    assert var_5.new_count == 0
    assert var_5.duplicates_skipped == 0
    assert var_5.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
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
    var_7 = "records"
    assert var_7 == "records"
    var_6.handle_data(data=var_7)
    var_6.handle_endtag(tag=var_7)
    var_10 = 1052.75
    assert var_10 == pytest.approx(1052.75, abs=0.01, rel=0.01)
    data_collection_.fetch_raw_collected_data(csv_path=var_3, min_reliability=var_10)


@pytest.mark.xfail(strict=True)
def test_67():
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
    data_collection_.get_reliable_sources()
    var_2 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_2
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_3 = "mmYQAP<B`"
    assert var_3 == "mmYQAP<B`"
    var_4 = 3578
    assert var_4 == 3578
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_2,
        source_name=271.43,
        source_type=var_3,
        status="(p",
        duplicates_skipped=var_4,
    )
    assert var_5 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_5.__eq__(other=None)
    var_7 = data_collection_.SourceCollectionStatus
    var_8 = "?!~\x0cEU{\tDN"
    assert var_8 == "?!~\x0cEU{\tDN"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_8,
        status=var_8,
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_9.source_type == "?!~\x0cEU{\tDN"
    assert var_9.status == "?!~\x0cEU{\tDN"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
    var_10 = data_collection_.SourceCollectionStatus
    var_11 = "?!~\x0cEU{\tDN"
    assert var_11 == "?!~\x0cEU{\tDN"
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_11,
        status=var_11,
    )
    assert isinstance(var_12, data_collection_.SourceCollectionStatus)
    assert var_12.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_12.source_type == "?!~\x0cEU{\tDN"
    assert var_12.status == "?!~\x0cEU{\tDN"
    assert var_12.extracted_count == 0
    assert var_12.new_count == 0
    assert var_12.duplicates_skipped == 0
    assert var_12.error_message == ""
    var_13 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_13
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_14 = "mmYQAP<B`"
    assert var_14 == "mmYQAP<B`"
    var_15 = 3578
    assert var_15 == 3578
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name=271.43,
        source_type=var_14,
        status="(p",
        duplicates_skipped=var_15,
    )
    assert var_16 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_16.__eq__(other=None)
    var_18 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name=var_11,
        source_type=var_11,
        status=var_10,
        error_message=var_10,
    )
    assert isinstance(var_18, data_collection_.SourceCollectionStatus)
    assert (
        var_18.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_18.source_name == "?!~\x0cEU{\tDN"
    assert var_18.source_type == "?!~\x0cEU{\tDN"
    assert var_18.extracted_count == 0
    assert var_18.new_count == 0
    assert var_18.duplicates_skipped == 0
    var_19 = -546.67
    assert var_19 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_20 = data_collection_.run_automated_collection(timeout=var_19)
    data_collection_.format_collection_report(result=var_20)
    data_collection_.run_automated_collection(
        persist_to_properties_csv={}, target_csv_path=466.85
    )


@pytest.mark.xfail(strict=True)
def test_68():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = data_collection_.SourceCollectionStatus
    var_4 = "?!~\x0cEU{\tDN"
    assert var_4 == "?!~\x0cEU{\tDN"
    var_5 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_4,
        status=var_4,
    )
    assert isinstance(var_5, data_collection_.SourceCollectionStatus)
    assert var_5.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_5.source_type == "?!~\x0cEU{\tDN"
    assert var_5.status == "?!~\x0cEU{\tDN"
    assert var_5.extracted_count == 0
    assert var_5.new_count == 0
    assert var_5.duplicates_skipped == 0
    assert var_5.error_message == ""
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
    var_7 = "records"
    assert var_7 == "records"
    var_6.handle_data(data=var_7)
    var_6.handle_endtag(tag=var_7)
    data_collection_.get_reliable_sources()
    var_11 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_11
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_12 = "mmYQAP<B`"
    assert var_12 == "mmYQAP<B`"
    var_13 = 3578
    assert var_13 == 3578
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=271.43,
        source_type=var_12,
        status="(p",
        duplicates_skipped=var_13,
    )
    assert var_14 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_14.__eq__(other=None)
    var_16 = -546.67
    assert var_16 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_17 = data_collection_.run_automated_collection(timeout=var_16)
    data_collection_.format_collection_report(result=var_17)
    var_19 = data_collection_.SourceCollectionStatus
    var_20 = "?!~\x0cEU{\tDN"
    assert var_20 == "?!~\x0cEU{\tDN"
    var_21 = data_collection_.SourceCollectionStatus(
        source_id=var_19,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_20,
        status=var_20,
    )
    assert isinstance(var_21, data_collection_.SourceCollectionStatus)
    assert var_21.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_21.source_type == "?!~\x0cEU{\tDN"
    assert var_21.status == "?!~\x0cEU{\tDN"
    assert var_21.extracted_count == 0
    assert var_21.new_count == 0
    assert var_21.duplicates_skipped == 0
    assert var_21.error_message == ""
    var_22 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_22
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_23 = "mmYQAP<B`"
    assert var_23 == "mmYQAP<B`"
    var_24 = 3578
    assert var_24 == 3578
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_22,
        source_name=271.43,
        source_type=var_23,
        status="(p",
        duplicates_skipped=var_24,
    )
    assert var_25 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_25.__eq__(other=None)
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_22,
        source_name=var_20,
        source_type=var_20,
        status=var_19,
        error_message=var_19,
    )
    assert isinstance(var_27, data_collection_.SourceCollectionStatus)
    assert (
        var_27.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_27.source_name == "?!~\x0cEU{\tDN"
    assert var_27.source_type == "?!~\x0cEU{\tDN"
    assert var_27.extracted_count == 0
    assert var_27.new_count == 0
    assert var_27.duplicates_skipped == 0
    data_collection_.collect_from_csv_source(source=var_1)


@pytest.mark.xfail(strict=True)
def test_69():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    data_collection_.get_reliable_sources(source_type=var_0)


@pytest.mark.xfail(strict=True)
def test_70():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_3.handle_endtag(tag=var_4)
    data_collection_.get_reliable_sources()
    var_8 = data_collection_.SourceCollectionStatus
    var_9 = "?!~\x0cEU{\tDN"
    assert var_9 == "?!~\x0cEU{\tDN"
    var_10 = data_collection_.SourceCollectionStatus(
        source_id=var_8,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_9,
        status=var_9,
    )
    assert isinstance(var_10, data_collection_.SourceCollectionStatus)
    assert var_10.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_10.source_type == "?!~\x0cEU{\tDN"
    assert var_10.status == "?!~\x0cEU{\tDN"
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
    var_12 = "records"
    assert var_12 == "records"
    var_11.handle_data(data=var_12)
    var_14 = data_collection_.SourceCollectionStatus
    var_15 = "?!~\x0cEU{\tDN"
    assert var_15 == "?!~\x0cEU{\tDN"
    var_16 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_15,
        status=var_15,
    )
    assert isinstance(var_16, data_collection_.SourceCollectionStatus)
    assert var_16.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_16.source_type == "?!~\x0cEU{\tDN"
    assert var_16.status == "?!~\x0cEU{\tDN"
    assert var_16.extracted_count == 0
    assert var_16.new_count == 0
    assert var_16.duplicates_skipped == 0
    assert var_16.error_message == ""
    var_17 = -546.67
    assert var_17 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_18 = data_collection_.run_automated_collection(timeout=var_17)
    data_collection_.format_collection_report(result=var_18)
    var_20 = data_collection_.SourceCollectionStatus
    var_21 = "?!~\x0cEU{\tDN"
    assert var_21 == "?!~\x0cEU{\tDN"
    var_22 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_21,
        status=var_21,
    )
    assert isinstance(var_22, data_collection_.SourceCollectionStatus)
    assert var_22.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_22.source_type == "?!~\x0cEU{\tDN"
    assert var_22.status == "?!~\x0cEU{\tDN"
    assert var_22.extracted_count == 0
    assert var_22.new_count == 0
    assert var_22.duplicates_skipped == 0
    assert var_22.error_message == ""
    var_23 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_23
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_24 = "mmYQAP<B`"
    assert var_24 == "mmYQAP<B`"
    var_25 = 3578
    assert var_25 == 3578
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=271.43,
        source_type=var_24,
        status="(p",
        duplicates_skipped=var_25,
    )
    assert var_26 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_26.__eq__(other=None)
    var_28 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=var_21,
        source_type=var_21,
        status=var_20,
        error_message=var_20,
    )
    assert isinstance(var_28, data_collection_.SourceCollectionStatus)
    assert (
        var_28.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_28.source_name == "?!~\x0cEU{\tDN"
    assert var_28.source_type == "?!~\x0cEU{\tDN"
    assert var_28.extracted_count == 0
    assert var_28.new_count == 0
    assert var_28.duplicates_skipped == 0
    var_29 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_29
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_30 = "mmYQAP<B`"
    assert var_30 == "mmYQAP<B`"
    var_31 = 3578
    assert var_31 == 3578
    var_32 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=271.43,
        source_type=var_30,
        status="(p",
        duplicates_skipped=var_31,
    )
    assert var_32 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_32.__eq__(other=None)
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
    var_35 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_35
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_36 = "mmYQAP<B`"
    assert var_36 == "mmYQAP<B`"
    var_37 = 3578
    assert var_37 == 3578
    var_38 = data_collection_.SourceCollectionStatus(
        source_id=var_35,
        source_name=271.43,
        source_type=var_36,
        status="(p",
        duplicates_skipped=var_37,
    )
    assert var_38 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_38.__eq__(other=None)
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
    data_collection_.collect_from_registered_sources(manager=67)


@pytest.mark.xfail(strict=True)
def test_71():
    var_0 = -546.67
    assert var_0 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = data_collection_.run_automated_collection(timeout=var_0)
    data_collection_.format_collection_report(result=var_1)
    data_collection_.extract_collected_property_prices(
        source_csv_path={"10": False, "liverpool": 850, "leics": True},
        target_csv_path=var_0,
    )


@pytest.mark.xfail(strict=True)
def test_72():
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
    var_1 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_1
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_2 = "mmYQAP<B`"
    assert var_2 == "mmYQAP<B`"
    var_3 = 3578
    assert var_3 == 3578
    var_4 = data_collection_.SourceCollectionStatus(
        source_id=var_1,
        source_name=271.43,
        source_type=var_2,
        status="(p",
        duplicates_skipped=var_3,
    )
    assert var_4 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_4.__eq__(other=None)
    var_6 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_6
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_7 = "mmYQAP<B`"
    assert var_7 == "mmYQAP<B`"
    var_8 = 3578
    assert var_8 == 3578
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=271.43,
        source_type=var_7,
        status="(p",
        duplicates_skipped=var_8,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_9.__eq__(other=None)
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
    var_12 = data_collection_.SourceCollectionStatus
    var_13 = "?!~\x0cEU{\tDN"
    assert var_13 == "?!~\x0cEU{\tDN"
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_12,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_13,
        status=var_13,
    )
    assert isinstance(var_14, data_collection_.SourceCollectionStatus)
    assert var_14.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_14.source_type == "?!~\x0cEU{\tDN"
    assert var_14.status == "?!~\x0cEU{\tDN"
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
    var_16 = "records"
    assert var_16 == "records"
    var_15.handle_data(data=var_16)
    var_15.handle_endtag(tag=var_16)
    data_collection_.collect_records_from_source(source=var_8)


@pytest.mark.xfail(strict=True)
def test_73():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_3.handle_endtag(tag=var_4)
    var_7 = -546.67
    assert var_7 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_8 = data_collection_.run_automated_collection(timeout=var_7)
    data_collection_.format_collection_report(result=var_8)
    data_collection_.get_reliable_sources()
    var_11 = data_collection_.SourceCollectionStatus
    var_12 = "?!~\x0cEU{\tDN"
    assert var_12 == "?!~\x0cEU{\tDN"
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_12,
        status=var_12,
    )
    assert isinstance(var_13, data_collection_.SourceCollectionStatus)
    assert var_13.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_13.source_type == "?!~\x0cEU{\tDN"
    assert var_13.status == "?!~\x0cEU{\tDN"
    assert var_13.extracted_count == 0
    assert var_13.new_count == 0
    assert var_13.duplicates_skipped == 0
    assert var_13.error_message == ""
    var_14 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_14
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_15 = "mmYQAP<B`"
    assert var_15 == "mmYQAP<B`"
    var_16 = 3578
    assert var_16 == 3578
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=271.43,
        source_type=var_15,
        status="(p",
        duplicates_skipped=var_16,
    )
    assert var_17 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_17.__eq__(other=None)
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_14,
        source_name=var_12,
        source_type=var_12,
        status=var_11,
        error_message=var_11,
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert (
        var_19.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_19.source_name == "?!~\x0cEU{\tDN"
    assert var_19.source_type == "?!~\x0cEU{\tDN"
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped == 0
    var_20 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_20
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_21 = "mmYQAP<B`"
    assert var_21 == "mmYQAP<B`"
    var_22 = 3578
    assert var_22 == 3578
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=271.43,
        source_type=var_21,
        status="(p",
        duplicates_skipped=var_22,
    )
    assert var_23 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_23.__eq__(other=None)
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
    var_27 = data_collection_.SourceCollectionStatus
    var_28 = "?!~\x0cEU{\tDN"
    assert var_28 == "?!~\x0cEU{\tDN"
    var_29 = data_collection_.SourceCollectionStatus(
        source_id=var_27,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_28,
        status=var_28,
    )
    assert isinstance(var_29, data_collection_.SourceCollectionStatus)
    assert var_29.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_29.source_type == "?!~\x0cEU{\tDN"
    assert var_29.status == "?!~\x0cEU{\tDN"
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
    var_31 = "records"
    assert var_31 == "records"
    var_30.handle_data(data=var_31)
    var_33 = data_collection_.SourceCollectionStatus
    var_34 = "?!~\x0cEU{\tDN"
    assert var_34 == "?!~\x0cEU{\tDN"
    var_35 = data_collection_.SourceCollectionStatus(
        source_id=var_33,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_34,
        status=var_34,
    )
    assert isinstance(var_35, data_collection_.SourceCollectionStatus)
    assert var_35.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_35.source_type == "?!~\x0cEU{\tDN"
    assert var_35.status == "?!~\x0cEU{\tDN"
    assert var_35.extracted_count == 0
    assert var_35.new_count == 0
    assert var_35.duplicates_skipped == 0
    assert var_35.error_message == ""
    var_36 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_36
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_37 = "mmYQAP<B`"
    assert var_37 == "mmYQAP<B`"
    var_38 = 3578
    assert var_38 == 3578
    var_39 = data_collection_.SourceCollectionStatus(
        source_id=var_36,
        source_name=271.43,
        source_type=var_37,
        status="(p",
        duplicates_skipped=var_38,
    )
    assert var_39 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_39.__eq__(other=None)
    data_collection_.extract_collected_property_locations()


@pytest.mark.xfail(strict=True)
def test_74():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_1,
        source_type=var_1,
        status=var_0,
        error_message=var_0,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert (
        var_8.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_8.source_name == "?!~\x0cEU{\tDN"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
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
    var_10 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_10
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_11 = "mmYQAP<B`"
    assert var_11 == "mmYQAP<B`"
    var_12 = 3578
    assert var_12 == 3578
    var_13 = data_collection_.SourceCollectionStatus(
        source_id=var_10,
        source_name=271.43,
        source_type=var_11,
        status="(p",
        duplicates_skipped=var_12,
    )
    assert var_13 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_13.__eq__(other=None)
    data_collection_.get_reliable_sources()
    var_9.handle_endtag(tag=var_0)


@pytest.mark.xfail(strict=True)
def test_75():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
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
    var_4 = "records"
    assert var_4 == "records"
    var_3.handle_data(data=var_4)
    var_6 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_6
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_7 = "mmYQAP<B`"
    assert var_7 == "mmYQAP<B`"
    var_8 = 3578
    assert var_8 == 3578
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_6,
        source_name=271.43,
        source_type=var_7,
        status="(p",
        duplicates_skipped=var_8,
    )
    assert var_9 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_9.__eq__(other=None)
    var_11 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_11
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_12 = "mmYQAP<B`"
    assert var_12 == "mmYQAP<B`"
    var_13 = 3578
    assert var_13 == 3578
    var_14 = data_collection_.SourceCollectionStatus(
        source_id=var_11,
        source_name=271.43,
        source_type=var_12,
        status="(p",
        duplicates_skipped=var_13,
    )
    assert var_14 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_14.__eq__(other=None)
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
    var_17 = data_collection_.SourceCollectionStatus
    var_18 = "?!~\x0cEU{\tDN"
    assert var_18 == "?!~\x0cEU{\tDN"
    var_19 = data_collection_.SourceCollectionStatus(
        source_id=var_17,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_18,
        status=var_18,
    )
    assert isinstance(var_19, data_collection_.SourceCollectionStatus)
    assert var_19.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_19.source_type == "?!~\x0cEU{\tDN"
    assert var_19.status == "?!~\x0cEU{\tDN"
    assert var_19.extracted_count == 0
    assert var_19.new_count == 0
    assert var_19.duplicates_skipped == 0
    assert var_19.error_message == ""
    var_20 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_20
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_21 = "mmYQAP<B`"
    assert var_21 == "mmYQAP<B`"
    var_22 = 3578
    assert var_22 == 3578
    var_23 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=271.43,
        source_type=var_21,
        status="(p",
        duplicates_skipped=var_22,
    )
    assert var_23 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_23.__eq__(other=None)
    var_25 = data_collection_.SourceCollectionStatus(
        source_id=var_20,
        source_name=var_18,
        source_type=var_18,
        status=var_17,
        error_message=var_17,
    )
    assert isinstance(var_25, data_collection_.SourceCollectionStatus)
    assert (
        var_25.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_25.source_name == "?!~\x0cEU{\tDN"
    assert var_25.source_type == "?!~\x0cEU{\tDN"
    assert var_25.extracted_count == 0
    assert var_25.new_count == 0
    assert var_25.duplicates_skipped == 0
    var_26 = -546.67
    assert var_26 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_27 = data_collection_.run_automated_collection(timeout=var_26)
    data_collection_.format_collection_report(result=var_27)
    var_29 = data_collection_.SourceCollectionStatus
    var_30 = "?!~\x0cEU{\tDN"
    assert var_30 == "?!~\x0cEU{\tDN"
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_30,
        status=var_30,
    )
    assert isinstance(var_31, data_collection_.SourceCollectionStatus)
    assert var_31.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_31.source_type == "?!~\x0cEU{\tDN"
    assert var_31.status == "?!~\x0cEU{\tDN"
    assert var_31.extracted_count == 0
    assert var_31.new_count == 0
    assert var_31.duplicates_skipped == 0
    assert var_31.error_message == ""
    data_collection_.get_reliable_sources(
        manager=b"\xc7\x00\xcfv\xf7\xef\x88\xd0\xdc\xf3*\xb4\x98b\xdd\xb8\xa9\xe0\xda"
    )


@pytest.mark.xfail(strict=True)
def test_76():
    var_0 = data_collection_.SourceCollectionStatus
    assert data_collection_.PROPERTY_CSV_FIELDS == (
        "property_id",
        "property_type",
        "location",
        "price",
        "bedrooms",
        "bathrooms",
        "listing_url",
    )
    var_1 = "?!~\x0cEU{\tDN"
    assert var_1 == "?!~\x0cEU{\tDN"
    var_2 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_1,
        status=var_1,
    )
    assert isinstance(var_2, data_collection_.SourceCollectionStatus)
    assert var_2.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_2.source_type == "?!~\x0cEU{\tDN"
    assert var_2.status == "?!~\x0cEU{\tDN"
    assert var_2.extracted_count == 0
    assert var_2.new_count == 0
    assert var_2.duplicates_skipped == 0
    assert var_2.error_message == ""
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_3
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_4 = "mmYQAP<B`"
    assert var_4 == "mmYQAP<B`"
    var_5 = 3578
    assert var_5 == 3578
    var_6 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=271.43,
        source_type=var_4,
        status="(p",
        duplicates_skipped=var_5,
    )
    assert var_6 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_6.__eq__(other=None)
    var_8 = data_collection_.SourceCollectionStatus(
        source_id=var_3,
        source_name=var_1,
        source_type=var_1,
        status=var_0,
        error_message=var_0,
    )
    assert isinstance(var_8, data_collection_.SourceCollectionStatus)
    assert (
        var_8.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_8.source_name == "?!~\x0cEU{\tDN"
    assert var_8.source_type == "?!~\x0cEU{\tDN"
    assert var_8.extracted_count == 0
    assert var_8.new_count == 0
    assert var_8.duplicates_skipped == 0
    var_9 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_9
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_10 = "mmYQAP<B`"
    assert var_10 == "mmYQAP<B`"
    var_11 = 3578
    assert var_11 == 3578
    var_12 = data_collection_.SourceCollectionStatus(
        source_id=var_9,
        source_name=271.43,
        source_type=var_10,
        status="(p",
        duplicates_skipped=var_11,
    )
    assert var_12 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_12.__eq__(other=None)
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
    var_15 = data_collection_.SourceCollectionStatus
    var_16 = "?!~\x0cEU{\tDN"
    assert var_16 == "?!~\x0cEU{\tDN"
    var_17 = data_collection_.SourceCollectionStatus(
        source_id=var_15,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_16,
        status=var_16,
    )
    assert isinstance(var_17, data_collection_.SourceCollectionStatus)
    assert var_17.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_17.source_type == "?!~\x0cEU{\tDN"
    assert var_17.status == "?!~\x0cEU{\tDN"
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
    var_19 = "records"
    assert var_19 == "records"
    var_18.handle_data(data=var_19)
    var_18.handle_endtag(tag=var_19)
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
    var_23 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_23
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_24 = "mmYQAP<B`"
    assert var_24 == "mmYQAP<B`"
    var_25 = 3578
    assert var_25 == 3578
    var_26 = data_collection_.SourceCollectionStatus(
        source_id=var_23,
        source_name=271.43,
        source_type=var_24,
        status="(p",
        duplicates_skipped=var_25,
    )
    assert var_26 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_26.__eq__(other=None)
    data_collection_.get_reliable_sources()
    var_29 = data_collection_.SourceCollectionStatus
    var_30 = "?!~\x0cEU{\tDN"
    assert var_30 == "?!~\x0cEU{\tDN"
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_30,
        status=var_30,
    )
    assert isinstance(var_31, data_collection_.SourceCollectionStatus)
    assert var_31.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_31.source_type == "?!~\x0cEU{\tDN"
    assert var_31.status == "?!~\x0cEU{\tDN"
    assert var_31.extracted_count == 0
    assert var_31.new_count == 0
    assert var_31.duplicates_skipped == 0
    assert var_31.error_message == ""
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
    var_33 = "records"
    assert var_33 == "records"
    var_32.handle_data(data=var_33)
    var_35 = -546.67
    assert var_35 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_36 = data_collection_.run_automated_collection(timeout=var_35)
    data_collection_.format_collection_report(result=var_36)
    var_38 = data_collection_.SourceCollectionStatus
    var_39 = "?!~\x0cEU{\tDN"
    assert var_39 == "?!~\x0cEU{\tDN"
    var_40 = data_collection_.SourceCollectionStatus(
        source_id=var_38,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_39,
        status=var_39,
    )
    assert isinstance(var_40, data_collection_.SourceCollectionStatus)
    assert var_40.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_40.source_type == "?!~\x0cEU{\tDN"
    assert var_40.status == "?!~\x0cEU{\tDN"
    assert var_40.extracted_count == 0
    assert var_40.new_count == 0
    assert var_40.duplicates_skipped == 0
    assert var_40.error_message == ""
    var_41 = False
    assert var_41 is False
    var_42 = True
    assert var_42 is True
    data_collection_.extract_collected_property_locations(
        persist=var_41, include_component_columns=var_42
    )


@pytest.mark.xfail(strict=True)
def test_77():
    var_0 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_0
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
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
    var_1 = "mmYQAP<B`"
    assert var_1 == "mmYQAP<B`"
    var_2 = 3578
    assert var_2 == 3578
    var_3 = data_collection_.SourceCollectionStatus(
        source_id=var_0,
        source_name=271.43,
        source_type=var_1,
        status="(p",
        duplicates_skipped=var_2,
    )
    assert var_3 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    assert data_collection_.SourceCollectionStatus.extracted_count == 0
    assert data_collection_.SourceCollectionStatus.new_count == 0
    assert data_collection_.SourceCollectionStatus.duplicates_skipped == 0
    assert data_collection_.SourceCollectionStatus.error_message == ""
    var_3.__eq__(other=None)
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
    var_7 = data_collection_.SourceCollectionStatus
    var_8 = "?!~\x0cEU{\tDN"
    assert var_8 == "?!~\x0cEU{\tDN"
    var_9 = data_collection_.SourceCollectionStatus(
        source_id=var_7,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_8,
        status=var_8,
    )
    assert isinstance(var_9, data_collection_.SourceCollectionStatus)
    assert var_9.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_9.source_type == "?!~\x0cEU{\tDN"
    assert var_9.status == "?!~\x0cEU{\tDN"
    assert var_9.extracted_count == 0
    assert var_9.new_count == 0
    assert var_9.duplicates_skipped == 0
    assert var_9.error_message == ""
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
    var_11 = "records"
    assert var_11 == "records"
    var_10.handle_data(data=var_11)
    var_13 = data_collection_.SourceCollectionStatus
    var_14 = "?!~\x0cEU{\tDN"
    assert var_14 == "?!~\x0cEU{\tDN"
    var_15 = data_collection_.SourceCollectionStatus(
        source_id=var_13,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_14,
        status=var_14,
    )
    assert isinstance(var_15, data_collection_.SourceCollectionStatus)
    assert var_15.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_15.source_type == "?!~\x0cEU{\tDN"
    assert var_15.status == "?!~\x0cEU{\tDN"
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
    var_17 = "records"
    assert var_17 == "records"
    var_18 = var_16.handle_data(data=var_17)
    var_16.handle_endtag(tag=var_17)
    data_collection_.get_reliable_sources()
    var_21 = -546.67
    assert var_21 == pytest.approx(-546.67, abs=0.01, rel=0.01)
    var_22 = data_collection_.run_automated_collection(timeout=var_21)
    data_collection_.format_collection_report(result=var_22)
    var_24 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_24
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_25 = "mmYQAP<B`"
    assert var_25 == "mmYQAP<B`"
    var_26 = 3578
    assert var_26 == 3578
    var_27 = data_collection_.SourceCollectionStatus(
        source_id=var_24,
        source_name=271.43,
        source_type=var_25,
        status="(p",
        duplicates_skipped=var_26,
    )
    assert var_27 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_27.__eq__(other=None)
    var_29 = data_collection_.SourceCollectionStatus
    var_30 = "?!~\x0cEU{\tDN"
    assert var_30 == "?!~\x0cEU{\tDN"
    var_31 = data_collection_.SourceCollectionStatus(
        source_id=var_29,
        source_name=b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5",
        source_type=var_30,
        status=var_30,
    )
    assert isinstance(var_31, data_collection_.SourceCollectionStatus)
    assert var_31.source_name == b"}y\x065\x06\xb2\x9f\x9b\xae\x85z\xef\x0e'VE4\xd5"
    assert var_31.source_type == "?!~\x0cEU{\tDN"
    assert var_31.status == "?!~\x0cEU{\tDN"
    assert var_31.extracted_count == 0
    assert var_31.new_count == 0
    assert var_31.duplicates_skipped == 0
    assert var_31.error_message == ""
    var_32 = "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    assert (
        var_32
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    var_33 = "mmYQAP<B`"
    assert var_33 == "mmYQAP<B`"
    var_34 = 3578
    assert var_34 == 3578
    var_35 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=271.43,
        source_type=var_33,
        status="(p",
        duplicates_skipped=var_34,
    )
    assert var_35 == SourceCollectionStatus(
        source_id="All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig",
        source_name=271.43,
        source_type="mmYQAP<B`",
        status="(p",
        extracted_count=0,
        new_count=0,
        duplicates_skipped=3578,
        error_message="",
    )
    var_35.__eq__(other=None)
    var_37 = data_collection_.SourceCollectionStatus(
        source_id=var_32,
        source_name=var_30,
        source_type=var_30,
        status=var_29,
        error_message=var_29,
    )
    assert isinstance(var_37, data_collection_.SourceCollectionStatus)
    assert (
        var_37.source_id
        == "All Missing Specs    :                AUTOMATED PROPERTY COLLECTION REPORT               utf-8-sig"
    )
    assert var_37.source_name == "?!~\x0cEU{\tDN"
    assert var_37.source_type == "?!~\x0cEU{\tDN"
    assert var_37.extracted_count == 0
    assert var_37.new_count == 0
    assert var_37.duplicates_skipped == 0
    data_collection_.deduplicate_property_records(
        new_records=var_33, existing_records=var_18
    )
