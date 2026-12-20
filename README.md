# Real Estate Data Collection and Analysis Tool

A Python command-line tool for collecting, processing, managing and analysing property data.
CO7095 group project.

| Module | Member | Location |
|---|---|---|
| Data Collection | 1 | `src/data_collection.py` |
| Data Processing | 2 | `src/data_cleaning.py`, `src/user_stories/` |
| Analytics | 3 | `src/analytics/` |
| Properties | 4 (Student ID 269041622) | `src/properties/`, `269041622/test/` |

## Setup in PyCharm

You need Python 3.10 or newer.

1. **File > Open** and choose the project folder (the one that contains `main.py`).
2. **Settings > Project > Python Interpreter > Add Interpreter**, and create a new virtual environment.
3. Open the PyCharm **Terminal** and install the packages:

   ```
   python -m pip install -r requirements.txt
   ```

## Run

Right-click `main.py` and choose **Run 'main'**, or use the terminal:

```
python main.py
```

Options 1 to 16 are the Data Processing features. Options 17 to 25 are the Properties features.
Options 26 to 34 are the Data Collection features. 
Option 35 opens the Analytics submenu 
Option 36 (or 0) exits.

## Properties module

| User story | Menu | Function in `Property_manager.py` |
|---|---|---|
| US-4.1 Property registration | 17 | `register_property` |
| US-4.2 Property information retrieval | 18 | `get_property` |
| US-4.3 Property record updating | 19 | `update_property` |
| US-4.4 Property record deletion | 20 | `delete_property` |
| US-4.5 Property search | 21 | `search_properties` |
| US-4.6 Location based filtering | 22 | `filter_by_location` |
| US-4.7 Price based filtering | 23 | `filter_by_price` |
| US-4.8 Property type filtering | 24 | `filter_by_type` |
| US-4.9 Property sorting and comparison | 25 | `sort_properties`, `compare_properties` |

Records are kept in `Data/properties.csv` (comma-separated). Options 17, 19 and 20 change this file.
Its `price` column holds both weekly rents and sale prices, so option 25 reports a rent and a sale
price as "not comparable".

## Data Collection module (Sprints 01–03, 9 User Stories)

| Sprint & User Story | Menu | Module | Summary |
|---|---|---|---|
| Sprint 01 - US1: Property Data Source Management | 26 | `src/data_sources.py` | Add, list, filter, update, and remove property data sources (`Data/data_sources.json`) |
| Sprint 01 - US2: CSV Data Importing | 27 | `src/csv_importer.py` | Upload `.csv` files, validate the 7 required property columns, store records in `Data/properties.csv`, and report errors |
| Sprint 01 - US3: Automated Property Data Collection | 28 | `src/data_collection.py` | Extract property records from active/reliable sources (CSV/JSON/HTML), deduplicate against `Data/properties.csv`, and generate reports |
| Sprint 02 - US1: Property Price Extraction | 29 | `src/price_extractor.py` | Identify price fields/text, extract clean numeric prices, store with matching records, and report missing/invalid prices |
| Sprint 02 - US2: Property Location Extraction | 30 | `src/location_extractor.py` | Identify location details, extract `city`, `area`, and `postcode`, store with matching records, and identify missing locations |
| Sprint 02 - US3: Property Specification Extraction | 31 | `src/specification_extractor.py` | Identify property specifications, extract `bedrooms`, `bathrooms`, and `property_type`, store with matching records, and report missing details |
| Sprint 03 - US1: Collection Scheduling | 32 | `src/collection_scheduler.py` | Set schedules (`once`, `daily`, `weekly`, `monthly`) with dates and times, run due collections, and display next scheduled run (`Data/collection_schedules.json`) |
| Sprint 03 - US2: Collection Error Handling | 33 | `src/collection_error_handler.py` | Detect and categorize collection failures, display clear error messages, record details (`Data/collection_errors.json`), and retry failed tasks |
| Sprint 03 - US3: Collection History Tracking | 34 | `src/collection_history.py` | Record collection activities (`automated_collection`, `csv_import`, `scheduled_collection`, `error_retry`) with dates, times, and property counts (`Data/collection_history.json`), and view past records |

### Data Collection CLI commands

```powershell
# Sprint 01: Data Sources, CSV Import & Automated Collection
python main.py add --name "City MLS API" --type api --location "https://api.example.com/properties" --reliability 0.95
python main.py list
python main.py show "City MLS API"
python main.py update "City MLS API" --reliability 0.98 --description "Primary MLS feed"
python main.py remove "City MLS API"
python main.py import-csv path/to/properties_upload.csv
python main.py collect --min-reliability 0.8

# Sprint 02: Price, Location & Specification Extraction
python main.py extract-prices
python main.py extract-locations
python main.py extract-specs

# Sprint 03: Scheduling, Error Handling & History Tracking
python main.py schedule-set --name "Morning Sync" --frequency daily --time "08:30" --start-date "2026-12-19"
python main.py schedule-next
python main.py schedule-run
python main.py errors-list
python main.py errors-retry --all
python main.py history-list
python main.py history-show <history_id>
```

## Analytics module

The Analytics submenu is available from the main application using option 35.

| User Story | Menu Option | Module | Summary |
|---|---|---|---|
| US-01: Average Property Prices | 1 | `src/analytics/average_price.py` | Calculate and display average sale prices and rental prices separately, ignoring missing or invalid prices. |
| US-02: Price per Square Metre | 2 | `src/analytics/price_per_sqm.py` | Calculate and display property prices per square metre for sales and rentals separately, using available floor-area measurements. |
| US-03: Property Price Comparison | 3 | `src/analytics/property_comparison.py` | Compare two or more selected properties of the same listing type, displaying the highest price, lowest price and price difference. |

Select option 4 to return to the main menu.

Sale prices and weekly rental prices are compared separately because they use different units.

US-02 requires valid floor-area measurements (`area_sqm`) in `Data/processed_properties.csv`. Results will only be available for records containing valid price and area values.

The Analytics features are accessed through `src/analytics/analytics_menu.py`.

Run the Analytics tests with:

```bash
python -m pytest tests/analytics -v
```

## Test

Run these in the terminal from the project folder. To use the PyCharm test runner instead, set
**Settings > Tools > Python Integrated Tools > Default test runner** to **pytest**, then right-click
the `269041622/test` folder and choose **Run**.

```
# Every test in the project
python -m pytest

# Properties tests with statement and branch coverage
python -m pytest 269041622/test --cov=src/properties --cov-branch --cov-report=term-missing
```

| Folder in `269041622/test/` | Technique |
|---|---|
| `blackbox/equivalence_partitioning` | Equivalence partitioning |
| `blackbox/boundary_value` | Boundary value analysis |
| `blackbox/category_partition` | Category partition |
| `blackbox/random_testing` | Seeded random testing, and tests generated by Pynguin |
| `whitebox/statement_coverage` | Statement coverage |
| `whitebox/branch_coverage` | Branch coverage |
| `whitebox/path_coverage` | Path coverage |
| `whitebox/symbolic_execution` | Symbolic execution with Z3 |
| `whitebox/concolic_testing` | Concolic testing with Z3 |

The Properties tests use a temporary CSV file, so they do not change `Data/properties.csv`.
Three Pynguin tests are reported as `xfailed`. This is expected: they pass a value of the wrong type
and check that an exception is raised.

## Project documents

- `Docs/PERT-Critical_Path/` - activity estimates, PERT diagram and critical path
- `Docs/COCOMO/` - COCOMO I and II estimates, and a re-estimate with the measured code size
- `Docs/Measurement/` - coverage, mutation and symbolic execution results, and the EVM, velocity
  and burndown templates
