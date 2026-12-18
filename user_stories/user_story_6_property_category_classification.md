# User Story 6: Property Category Classification

## Story
**As a** data processing team member,
**I want** each property to be classified into meaningful categories,
**so that** the analysis team can group, filter, and compare similar properties.

## Acceptance Criteria
| # | Criterion | Implemented by |
|---|-----------|----------------|
| AC1 | The system should identify property types from property records. | `identify_property_types()` |
| AC2 | The system should classify properties such as houses, flats and apartments. | `classify_category()` |
| AC3 | The system should assign the correct category to each property. | `classify_property()`, `classify_records()` |
| AC4 | The system should identify properties with missing or unknown categories. | `identify_missing_or_unknown_categories()` |

## Related Files
- Implementation: `src/user_stories/us6_property_category_classification.py`
- Tests: `tests/user_stories/test_us6_classification.py`
