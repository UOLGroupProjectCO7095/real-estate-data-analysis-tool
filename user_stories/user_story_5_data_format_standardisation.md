# User Story 5: Data Format Standardisation

## Story
**As a** data processing team member,
**I want** to standardise property data formats,
**so that** all property records follow a consistent structure.

## Acceptance Criteria
| # | Criterion | Implemented by |
|---|-----------|----------------|
| AC1 | The system should identify different formats in property records. | `identify_format_differences()` |
| AC2 | The system should standardise property prices and numerical values. | `standardise_price()`, `standardise_room_count()` |
| AC3 | The system should use consistent formats for dates and locations. | `standardise_date()`, `standardise_location()` |
| AC4 | The system should store the standardised records. | `store_standardised_records()` |

## Related Files
- Implementation: `src/user_stories/us5_data_format_standardisation.py`
- Tests: `tests/user_stories/test_us5_standardisation.py`
