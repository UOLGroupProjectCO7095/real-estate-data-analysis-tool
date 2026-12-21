# User Story 1: Property Record Validation

## Story
**As a** data processing team member,
**I want** every property record to be validated against the project schema,
**so that** only correct and trustworthy records move on to analysis.

## Acceptance Criteria
| # | Criterion | Implemented by |
|---|-----------|----------------|
| AC1 | The system checks that all required fields (`property_id`, `property_type`, `location`, `price`, `bedrooms`, `bathrooms`, `listing_url`) are present and not empty. | `validate_required_fields()` |
| AC2 | The system validates that price is numeric, greater than zero, and within the allowed range (1 to 100,000,000). | `validate_price()` |
| AC3 | The system validates field formats: property ID pattern, allowed property type, location text, whole-number bedrooms, non-negative bathrooms, a valid `http(s)` listing URL, and positive numeric floor-area values (`area_sqm`, `floor_area`) when present. | `validate_property_id()`, `validate_property_type()`, `validate_location()`, `validate_room_count()`, `validate_listing_url()`, `validate_area()` |
| AC4 | Each record is marked valid or invalid with a list of reasons, and the dataset is split into valid and invalid records. | `validate_record()`, `validate_records()` |
| AC5 | A readable validation report summarises the totals and the reasons for rejection. | `generate_validation_report()` |

## Related Files
- Input Source: `Data/properties.csv` (shared with Data Collection & Property Management)
- Implementation: `src/data_processing/us1_property_record_validation.py`
- Tests: `tests/269045311/user_stories/test_us1_validation.py`
