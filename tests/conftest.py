# ==============================================================================
# File: test/conftest.py
# Purpose: Isolates working directory and default storage paths during Pynguin test runs
#          so Data/data_sources.json and Data/properties.csv remain unmodified.
# ==============================================================================

"""Pytest isolation fixtures for Pynguin-generated tests."""

import io
import sys

import pytest

import src.collection_error_handler as collection_error_handler
import src.collection_history as collection_history
import src.collection_scheduler as collection_scheduler
import src.data_collection as data_collection
import src.file_storage as file_storage
import src.location_extractor as location_extractor
import src.price_extractor as price_extractor
import src.specification_extractor as specification_extractor


@pytest.fixture(autouse=True)
def _isolate_pynguin_filesystem(tmp_path, monkeypatch):
    """Run each Pynguin-generated test in a temporary directory with isolated Data paths."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "stdin", io.StringIO(""))
    isolated_sources = tmp_path / "Data" / "data_sources.json"
    isolated_csv = tmp_path / "Data" / "properties.csv"
    isolated_schedules = tmp_path / "Data" / "collection_schedules.json"
    isolated_errors = tmp_path / "Data" / "collection_errors.json"
    isolated_history = tmp_path / "Data" / "collection_history.json"
    monkeypatch.setattr(file_storage, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(file_storage, "DATA_DIR", tmp_path / "Data")
    monkeypatch.setattr(file_storage, "DEFAULT_STORAGE_PATH", isolated_sources)
    monkeypatch.setattr(file_storage, "DEFAULT_PROPERTIES_CSV_PATH", isolated_csv)
    monkeypatch.setattr(file_storage, "DEFAULT_SCHEDULES_PATH", isolated_schedules)
    monkeypatch.setattr(file_storage, "DEFAULT_COLLECTION_ERRORS_PATH", isolated_errors)
    monkeypatch.setattr(file_storage, "DEFAULT_COLLECTION_HISTORY_PATH", isolated_history)
    monkeypatch.setattr(collection_scheduler, "DEFAULT_SCHEDULES_PATH", isolated_schedules)
    monkeypatch.setattr(collection_error_handler, "DEFAULT_COLLECTION_ERRORS_PATH", isolated_errors)
    monkeypatch.setattr(collection_error_handler, "DEFAULT_PROPERTIES_CSV_PATH", isolated_csv)
    monkeypatch.setattr(collection_history, "DEFAULT_COLLECTION_HISTORY_PATH", isolated_history)
    monkeypatch.setattr(data_collection, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(data_collection, "DATA_DIR", tmp_path / "Data")
    monkeypatch.setattr(data_collection, "DEFAULT_PROPERTIES_CSV_PATH", isolated_csv)
    monkeypatch.setattr(location_extractor, "DEFAULT_PROPERTIES_CSV_PATH", isolated_csv)
    monkeypatch.setattr(price_extractor, "DEFAULT_PROPERTIES_CSV_PATH", isolated_csv)
    monkeypatch.setattr(specification_extractor, "DEFAULT_PROPERTIES_CSV_PATH", isolated_csv)
