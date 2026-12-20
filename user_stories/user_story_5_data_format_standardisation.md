# User Story 5: Data Format Standardisation

## Story
**As a** data processing team member,
**I want** to standardise property data formats,
**so that** all property records follow a consistent structure.

## Acceptance Criteria
| # | Criterion | Implemented by |
|---|-----------|----------------|
| AC1 | The system should identify different formats in property records. | `identify_format_differences()` |
| AC2 | The system should standardise property prices, room counts, and floor-area measurements (`area_sqm`, `floor_area`). | `standardise_price()`, `standardise_room_count()`, `standardise_area()` |
| AC3 | The system should use consistent formats for property IDs, types, URLs, dates, and locations. | `standardise_property_id()`, `standardise_property_type()`, `standardise_url()`, `standardise_date()`, `standardise_location()` |
| AC4 | The system should store the standardised records (`Data/standardised_properties.csv`). | `store_standardised_records()` |

## Related Files
- Input Source: `Data/properties.csv` (shared with Data Collection & Property Management)
- Output: `Data/standardised_properties.csv`
- Implementation: `src/data_processing/us5_data_format_standardisation.py`
- Tests: `tests/269045311/user_stories/test_us5_standardisation.py`
