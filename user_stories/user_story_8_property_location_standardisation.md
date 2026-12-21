# User Story 8: Property Location Standardisation

## Story
**As an** analyst,
**I want** to standardise property location information,
**so that** I can consistently identify, group, and compare properties across different locations.

## Acceptance Criteria
| # | Criterion | Implemented by |
|---|-----------|----------------|
| AC1 | The system should retrieve property location information from collected property records. | `retrieve_property_locations()` |
| AC2 | The system should standardise city and town names. | `standardise_city_or_town()` |
| AC3 | The system should standardise postcode formats. | `standardise_postcode()` |
| AC4 | The system should standardise property address information. | `standardise_address()`, `standardise_location_record()` |
| AC5 | The system should identify incomplete or inconsistent location information. | `identify_incomplete_or_inconsistent_locations()` |
| AC6 | The system should display the standardised property location information. | `display_standardised_locations()`, `generate_location_standardisation_report()` |

## Related Files
- Input Source: `Data/properties.csv` (shared with Data Collection & Property Management, including extracted `city`/`area`/`postcode`)
- Implementation: `src/data_processing/us8_property_location_standardisation.py`
- Tests: `tests/269045311/user_stories/test_us8_location_standardisation.py`
