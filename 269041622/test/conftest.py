"""
Student ID: 269041622
Shared setup for the Properties module tests.

Every test runs against a small temporary CSV, so Data/properties.csv is never touched.
"""

import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent / "whitebox"))

from src.properties import Property_manager as pm  # noqa: E402

SAMPLE_CSV = """\
property_id,property_type,location,price,bedrooms,bathrooms,listing_url
P001,apartment,London Central,450000,2,1.5,https://example.com/p001
P002,house,Manchester South,320000,3,2,https://example.com/p002
P003,ensuite,Leicester LE1,115,1,1,https://example.com/p003
P004,studio,Leicester LE2,145,1,1,https://example.com/p004
P005,house,"Leicester, West End",190000,3,1,https://example.com/p005
"""


@pytest.fixture(autouse=True)
def csv_file(tmp_path, monkeypatch):
    """Point the module at a fresh copy of the sample data for each test."""
    path = tmp_path / "properties.csv"
    path.write_text(SAMPLE_CSV, encoding="utf-8")
    monkeypatch.setattr(pm, "CSV_FILE", path)
    return path


@pytest.fixture
def new_property():
    """A valid record whose ID is not in the sample data."""
    return {
        "property_id": "P100",
        "property_type": "Apartment",
        "location": "Leeds West",
        "price": "£220,000",
        "bedrooms": "2",
        "bathrooms": "1",
        "listing_url": "https://example.com/p100",
    }
