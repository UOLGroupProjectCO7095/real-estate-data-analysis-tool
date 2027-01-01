# Real Estate Data Collection and Analysis Tool

A Python command-line tool for collecting, processing, managing and analysing property data.
CO7095 group project.

| Module | Member | Location |
|---|---|---|
| Data Collection | 1 (Student User ID 259053956_sasidaran66) | `src/data_collection.py`, `259053956_sasidaran66/test/` |
| Data Processing | 2 (Student ID 269045311) | `src/data_processing/`, `269045311_Vexora/test/`, `269045311_Vexora/user_stories/` |
| Analytics | 3 (Student ID 259060099)| `src/analytics/` `tests/analytics/`|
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

Options 1 to 3 open the Data Processing submenus (Collect & Add, Data Quality, Compare/Test/Reports).
Option 4 opens the Properties submenu.
Option 5 opens the Data Collection submenu.
Option 6 opens the Analytics submenu.
Option 7 (or 0) exits.

## Data Processing module (Sprints 01–03, 9 User Stories)

Main menu options 1 to 3 in `main.py` (or options 1 to 16 in the standalone `src/data_processing/data_processing_menu.py`) run the Data Processing features on `Data/properties.csv` (including `area_sqm` and `floor_area`), producing cleaned, standardised and classified datasets (`Data/cleaned_properties.csv`, `Data/standardised_properties.csv`, `Data/original_properties.csv`, and `Data/processed_properties.csv`) for downstream Analytics.

| Menu | Feature / User Story | Module | Summary |
|---|---|---|---|
| 1 → 1 | Load & Process Saved Properties | `src/data_processing/data_cleaning.py` | Load raw records from `Data/properties.csv` and filter valid vs. invalid listings |

| 1 → 2 | Combine External Data Sources | `src/data_processing/data_cleaning.py`, `src/data_processing/property_search.py` | Merge incoming records from Data Collection and Properties entities into unified validated records |

| 1 → 3 | Add a Student Property Manually | `src/data_processing/data_cleaning.py` | Guided 12-factor student accommodation form with suitability scoring, persisted to `Data/properties.csv` and `Data/student_accommodations.json` |

| 1 → 4 | Import Properties from Web Links | `src/data_processing/data_cleaning.py` | Extract structured property details from portal URLs (AmberStudent, Rightmove, Zoopla, etc.), validate, and save |

| 2 → 1 | Sprint 01 - US1: Property Record Validation | `src/data_processing/us1_property_record_validation.py` | Validate required fields, price bounds (`£50–£50,000,000`), ID/type/location/room/URL formats, and `area_sqm` & `floor_area` values |

| 2 → 2 | Sprint 01 - US2: Duplicate Property Detection | `src/data_processing/us2_duplicate_property_detection.py` | Scan pairs, flag duplicates in memory, view rule-by-rule audit breakdowns, and apply 5 deduplication strategies (`keep_first`, `keep_last`, `merge_records`, `flag_only`, `remove_all`) |

| 2 → 3 | Sprint 01 - US3: Missing Data Identification | `src/data_processing/us3_missing_data_identification.py` | Detect blank and placeholder values (`N/A`, `null`, `none`, `tbd`, `poa`), display a 9-column presence matrix, and report completeness |

| 2 → 4 | Sprint 02 - US4: Property Data Cleaning | `src/data_processing/us4_property_data_cleaning.py` | Strip unwanted characters and non-schema fields, clean numeric prices/rooms/areas, impute missing room counts, and save `Data/cleaned_properties.csv` |

| 2 → 5 | Sprint 02 - US5: Data Format Standardisation | `src/data_processing/us5_data_format_standardisation.py` | Standardise property IDs, types, prices, room counts, floor areas (`sqm`/`sq ft`), dates, and URLs into `Data/standardised_properties.csv` |

| 2 → 6 | Sprint 02 - US6: Property Category Classification | `src/data_processing/us6_property_category_classification.py` | Classify `category` (`Residential`, `Student Accommodation`, `Commercial`, `Land`), `listing_type` (`Sale`/`Rental`), `price_band`, and `size_band` |

| 2 → 7 | Sprint 03 - US7: Property Price Validation | `src/data_processing/us7_property_price_validation.py` | Retrieve and validate numeric prices, flag missing/zero/negative or unusual prices (`< £50` or `> £50,000,000`), and filter valid records |

| 2 → 8 | Sprint 03 - US8: Property Location Standardisation | `src/data_processing/us8_property_location_standardisation.py` | Standardise UK city/town aliases, street addresses/areas, and postcodes, and flag incomplete or inconsistent city-postcode pairs |

| 2 → 9 | Sprint 03 - US9: Processed Property Data Management | `src/data_processing/us9_processed_property_data_management.py` | Store originals (`Data/original_properties.csv`) separately from processed records (`Data/processed_properties.csv`) with `source_ref_id` lineage and status tracking |

| 3 → 1 | Compare Two Properties | `src/data_processing/data_cleaning.py` | Side-by-side field comparison, canonical URL check, price tolerance check, and similarity score |

| 3 → 2 | Run Automated Quality Tests | `src/data_processing/data_processing_menu.py`, `run_tests_with_coverage.py` | Interactive runner for the 36 User Story tests, BVA, Category Partition, White-Box, Random Fuzzing, Symbolic, Concolic, and statement coverage |

| 3 → 3 | View Overall Summary & Reports | `src/data_processing/data_cleaning.py`, `src/data_processing/__main__.py` | Executive QA summary dashboard and optional one-step execution of the full 9-User-Story pipeline |

Shared schema constants, strict decimal parsing, atomic CSV persistence, and structured error classes (`DataProcessingError`, `MissingDatasetError`, `DatasetStorageError`, `FieldParseError`, `InvalidStrategyError`, `InvalidRecordBatchError`) live in `src/data_processing/common.py`.

### Data Processing CLI commands

```powershell
# Launch the standalone Data Processing menu (Options 1–16)
python src/data_processing/data_processing_menu.py

# Run the 9-User-Story pipeline
python -m src.data_processing --pipeline

# Sprint 01: Record Validation, Duplicate Detection & Missing Data Identification
python -m src.data_processing --story 1
python -m src.data_processing --story 2
python -m src.data_processing --story 3

# Sprint 02: Data Cleaning, Format Standardisation & Category Classification
python -m src.data_processing --story 4
python -m src.data_processing --story 5
python -m src.data_processing --story 6

# Sprint 03: Price Validation, Location Standardisation & Processed Data Management
python -m src.data_processing --story 7
python -m src.data_processing --story 8
python -m src.data_processing --story 9

# Run on a specific CSV file or launch the User Story runner (1–9)
python -m src.data_processing --file Data/properties.csv --story 9
python -m src.data_processing
```

### Data Processing tests

```powershell
# Run all 100 Data Processing QA & User Story tests with statement coverage (83.96%)
python run_tests_with_coverage.py

# Run individual test suites via unittest
python -m unittest discover -s 269045311_Vexora/user_stories -p "test_*.py" -v
python -m unittest discover -s 269045311_Vexora/test/black_box_Specification -p "test_*.py" -v
python -m unittest discover -s 269045311_Vexora/test/white_box -p "test_*.py" -v
python -m unittest discover -s 269045311_Vexora/test/black_box_random -p "test_*.py" -v
python -m unittest discover -s 269045311_Vexora/test/symbolic_execution -p "test_*.py" -v
python -m unittest discover -s 269045311_Vexora/test/concolic_testing -p "test_*.py" -v
```

## Properties module

The Properties submenu is available from the main application using option 4.

| User story | Menu | Function in `Property_manager.py` |
|---|---|---|
| US-4.1 Property registration | 4 → 1 | `register_property` |
| US-4.2 Property information retrieval | 4 → 2 | `get_property` |
| US-4.3 Property record updating | 4 → 3 | `update_property` |
| US-4.4 Property record deletion | 4 → 4 | `delete_property` |
| US-4.5 Property search | 4 → 5 | `search_properties` |
| US-4.6 Location based filtering | 4 → 6 | `filter_by_location` |
| US-4.7 Price based filtering | 4 → 7 | `filter_by_price` |
| US-4.8 Property type filtering | 4 → 8 | `filter_by_type` |
| US-4.9 Property sorting and comparison | 4 → 9 | `sort_properties`, `compare_properties` |

Records are kept in `Data/properties.csv` (comma-separated). Submenu options 1, 3 and 4 change this file.
Its `price` column holds both weekly rents and sale prices, so submenu option 9 reports a rent and a sale
price as "not comparable".

## Data Collection module (Sprints 01–03, 9 User Stories)

The Data Collection submenu is available from the main application using option 5.

| Sprint & User Story | Menu | Module | Summary |
|---|---|---|---|
| Sprint 01 - US1: Property Data Source Management | 5 → 1 | `src/data_sources.py` | Add, list, filter, update, and remove property data sources (`Data/data_sources.json`) |
| Sprint 01 - US2: CSV Data Importing | 5 → 2 | `src/csv_importer.py` | Upload `.csv` files, validate the 7 required property columns, store records in `Data/properties.csv`, and report errors |
| Sprint 01 - US3: Automated Property Data Collection | 5 → 3 | `src/data_collection.py` | Extract property records from active/reliable sources (CSV/JSON/HTML), deduplicate against `Data/properties.csv`, and generate reports |
| Sprint 02 - US1: Property Price Extraction | 5 → 4 | `src/price_extractor.py` | Identify price fields/text, extract clean numeric prices, store with matching records, and report missing/invalid prices |
| Sprint 02 - US2: Property Location Extraction | 5 → 5 | `src/location_extractor.py` | Identify location details, extract `city`, `area`, and `postcode`, store with matching records, and identify missing locations |
| Sprint 02 - US3: Property Specification Extraction | 5 → 6 | `src/specification_extractor.py` | Identify property specifications, extract `bedrooms`, `bathrooms`, and `property_type`, store with matching records, and report missing details |
| Sprint 03 - US1: Collection Scheduling | 5 → 7 | `src/collection_scheduler.py` | Set schedules (`once`, `daily`, `weekly`, `monthly`) with dates and times, run due collections, and display next scheduled run (`Data/collection_schedules.json`) |
| Sprint 03 - US2: Collection Error Handling | 5 → 8 | `src/collection_error_handler.py` | Detect and categorize collection failures, display clear error messages, record details (`Data/collection_errors.json`), and retry failed tasks |
| Sprint 03 - US3: Collection History Tracking | 5 → 9 | `src/collection_history.py` | Record collection activities (`automated_collection`, `csv_import`, `scheduled_collection`, `error_retry`) with dates, times, and property counts (`Data/collection_history.json`), and view past records |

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


### Data Collection tests

```powershell
# Run all 76 Data Collection QA & User Story tests
python -m unittest discover -s 259053956_sasidaran66/test -v
python -m pytest 259053956_sasidaran66/test -q

# Run module unit tests alongside Data Collection QA tests (PowerShell)
python -m pytest (Get-ChildItem tests/test_*.py) 259053956_sasidaran66/test -q
```


## Analytics module

The Analytics submenu is available from the main application using option 6.

| User Story | Menu Option | Module | Summary |
|---|---|---|---|
| US-01: Average Property Prices | 1 | `src/analytics/average_price.py` | Calculate and display average sale prices and rental prices separately, ignoring missing or invalid prices. |
| US-02: Price per Square Metre | 2 | `src/analytics/price_per_sqm.py` | Calculate and display property prices per square metre for sales and rentals separately, using available floor-area measurements. |
| US-03: Property Price Comparison | 3 | `src/analytics/property_comparison.py` | Compare two or more selected properties of the same listing type, displaying the highest price, lowest price and price difference. |
| US-04: Gross Rental Yield | 4 | `src/analytics/rental_yield.py` | Calculate gross rental yield using property sale prices and annualised rental income. |
| US-05: Property Price Comparison Across Locations | 5 | `src/analytics/location_comparison.py` | Compare average sale prices and weekly rental prices across multiple selected locations, displaying results in a table and separate bar charts. |
| US-06: Investment Opportunity Identification | 6 | `src/analytics/investment_opportunities.py` | Identify potentially attractive investment opportunities using maximum purchase price and minimum estimated gross rental yield criteria. Display qualifying opportunities with reasons. |
| US-07: Property Market Data Visualisation | 7 | `src/analytics/market_visualisation.py` | Generate separate bar charts for average sale prices and weekly rental prices across available locations, using the processed dataset and handling missing or insufficient data. |
| US-08: Analytical Report Generation | 8 | `src/analytics/analytical_report.py` | Generate analytical reports containing average property prices, price-per-square-metre statistics and optional property comparisons. Supports TXT and CSV exports. |
| US-09: Analytics Data Validation | 9 | `src/analytics/data_validation.py` | Validate property prices, listing types and floor-area measurements. Exclude records with missing, invalid or non-positive prices and invalid listing types from analytics calculations, while reporting floor-area issues separately. |

Select option 10 to return to the main menu.

Sale prices and weekly rental prices are compared separately because they use different units.

US-02 requires valid floor-area measurements (`area_sqm`) in `Data/processed_properties.csv`. Results will only be available for records containing valid price and area values.

US-05 groups properties by their location values and calculates average sale and rental prices independently. Locations without valid prices for a listing type display `N/A`.

US-06 evaluates comparable properties by matching exact location, property type and accommodation category. It calculates average sale price and average weekly rent for each group, then estimates gross rental yield using annualised rental income. The maximum purchase price is applied to the group's average sale price. Only groups meeting both investment criteria are displayed, with explanations for why they qualify. Residential and Student Accommodation listings are evaluated separately. Results are estimates based on comparable listings, not guaranteed investment returns. Groups without valid comparable Sale and Rental data are excluded.

US-07 generates separate market visualisations for average sale prices and average weekly rental prices across all available locations in `Data/processed_properties.csv`. It displays a market summary table alongside the charts. Locations without valid prices for a listing type are excluded from the corresponding chart. If no valid market price data is available, an informative message is displayed instead of generating empty charts.

US-08 generates analytical reports using the processed property dataset. Reports include average sale prices and weekly rental prices, individual price-per-square-metre calculations, and summary statistics showing the number of properties analysed, average, highest and lowest values. Users can optionally include a comparison between selected properties. Reports can be exported in TXT or CSV format and are saved in the `Reports/` directory. Missing or insufficient data is handled gracefully.

US-09 validates processed property records before analytics calculations. It identifies missing, invalid and non-positive prices, invalid listing types and invalid floor-area measurements. Records with invalid prices or listing types are excluded from calculations, while floor-area issues are reported separately. A validation summary displays accepted and rejected record counts and the reasons for rejection. Invalid records are handled without terminating the application.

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


### Data Collection (`259053956_sasidaran66/test/`)

| Folder in `259053956_sasidaran66/test/` | Technique |
|---|---|
| `blackbox/boundary_value_analysis` | Boundary value analysis & equivalence partitioning |
| `blackbox/category_partition` | Category partition |
| `blackbox/random_testing` | Seeded random testing, and pruned Pynguin random tests |
| `whitebox/branch_and_statement_coverage` | Statement, branch & path coverage |
| `whitebox/symbolic_execution` | Symbolic execution |
| `whitebox/concolic_testing` | Concolic testing |
| `user_stories` | Sprint 01–03 User Story acceptance tests (US1–US3 per sprint) |

The Data Collection tests use temporary directories so they do not modify `Data/properties.csv` or `Data/data_sources.json`.
Five pruned Pynguin tests are marked expected failure (`@unittest.expectedFailure` / `xfailed`) for wrong-type validation inputs.


### Data Processing (`269045311_Vexora/test/` & `269045311_Vexora/user_stories/`)

| Folder | Technique |
|---|---|
| `269045311_Vexora/test/black_box_Specification` | Boundary value analysis, equivalence partitioning & category partition (27 tests) |
| `269045311_Vexora/test/black_box_random` | Seeded random validation & duplicate-injection fuzzing (4 tests) |
| `269045311_Vexora/test/white_box` | Statement, branch & condition coverage across validation, duplicates, student housing & summaries (18 tests) |
| `269045311_Vexora/test/symbolic_execution` | Symbolic execution path-condition verification (13 tests) |
| `269045311_Vexora/test/concolic_testing` | Concolic decision-tree exploration for price & duplicate paths (2 tests) |
| `269045311_Vexora/user_stories` | Sprint 01–03 User Story acceptance tests — US1 to US9, 4 tests per story (36 tests) |

The Data Processing tests use temporary files/directories where persistence is tested, so they do not alter `Data/properties.csv`. Running `python run_tests_with_coverage.py` executes all **100 tests** (`100.0%` pass rate) and reports **83.96%** statement coverage on `src/data_processing/data_cleaning.py`.


## Project documents

- `Docs/PERT-Critical_Path/` - activity estimates, PERT diagram and critical path
- `Docs/COCOMO/` - COCOMO I and II estimates, and a re-estimate with the measured code size
- `Docs/Measurement/` - coverage, mutation and symbolic execution results, and the EVM, velocity
  and burndown templates