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


@pytest.mark.xfail(strict=True)
def test_0():
    var_3 = 741
    var_4 = "|6.html6href"
    var_6 = data_collection_._PropertyHtmlParser()
    assert var_6.convert_charrefs is True
    assert var_6.json_ld_blocks == []
    var_6.handle_starttag(tag=var_3, attrs=var_4)


@pytest.mark.xfail(strict=True)
def test_1():
    var_43 = False
    var_44 = False
    data_collection_.collect_from_registered_sources(
        persist_to_properties_csv=var_43, deduplicate=var_44
    )
    var_58 = data_collection_._PropertyHtmlParser()
    assert var_58.convert_charrefs is True
    assert var_58.json_ld_blocks == []
    var_59 = "HqD"
    var_58.handle_data(data=var_59)
    data_collection_.import_csv_properties(file_path=None)


@pytest.mark.xfail(strict=True)
def test_2():
    var_0 = data_collection_._PropertyHtmlParser()
    assert var_0.convert_charrefs is True
    assert var_0.json_ld_blocks == []
    var_1 = complex
    data_collection_.run_automated_collection(target_csv_path=var_1)


def test_3():
    var_0 = data_collection_._PropertyHtmlParser()
    assert var_0.convert_charrefs is True
    assert var_0.json_ld_blocks == []
    var_0.handle_data(data=var_0)
    data_collection_._PropertyHtmlParser()


@pytest.mark.xfail(strict=True)
def test_4():
    var_1 = data_collection_._PropertyHtmlParser()
    assert var_1.convert_charrefs is True
    assert var_1.json_ld_blocks == []
    var_1.handle_endtag(tag="house,house")
    var_4 = data_collection_.collect_from_csv_source
    data_collection_.fetch_raw_collected_data(
        csv_path=var_4, manager=var_4, min_reliability=var_1
    )


@pytest.mark.xfail(strict=True)
def test_5():
    var_4 = data_collection_.collect_from_csv_source
    data_collection_.extract_property_records(raw_payload=var_4, source=True)


@pytest.mark.xfail(strict=True)
def test_6():
    var_0 = data_collection_._PropertyHtmlParser()
    assert var_0.convert_charrefs is True
    assert var_0.json_ld_blocks == []
    var_1 = var_0.handle_data(data="d\nr5>].f\x0bv.house")
    data_collection_.deduplicate_property_records(
        new_records=[var_1], ignored_urls=b"!\xde4On\xd1\xb5"
    )


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = data_collection_._PropertyHtmlParser()
    assert var_0.convert_charrefs is True
    assert var_0.json_ld_blocks == []
    var_0.handle_data(data=var_0)
    var_2 = data_collection_.deduplicate_property_records(new_records=set())
    var_4 = var_2[1]
    assert var_4 == 0
    var_0.handle_starttag(tag="ah?R", attrs=[-3490.96, 327.02])


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = data_collection_._PropertyHtmlParser()
    assert var_0.convert_charrefs is True
    assert var_0.json_ld_blocks == []
    var_1 = complex
    data_collection_.run_automated_collection(
        manager=var_1, min_reliability=123.61, fetch_fn=var_0
    )


def test_9():
    data_collection_.extract_property_records(raw_payload=b"m\xc5\xf1\xb2j5p")
