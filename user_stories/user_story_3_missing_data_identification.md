# User Story 3: Missing Data Identification

## Story
**As a** data processing team member,
**I want** the system to identify property records with missing information,
**so that** I know which records are incomplete and which fields need attention.

## Acceptance Criteria
| # | Criterion | Implemented by |
|---|-----------|----------------|
| AC1 | The system recognises a value as missing when it is absent, `None`, empty/whitespace, `NaN`, or a placeholder token such as `N/A`, `null`, `none`, `-`, `???`, `tbd`, `poa`, `unknown`. | `is_missing()` |
| AC2 | For each record, the system lists the required fields (and optional floor-area fields when checked) that are missing. | `find_missing_fields()` |
| AC3 | The system identifies every incomplete record with its row number, property ID, and missing fields. | `identify_incomplete_records()` |
| AC4 | The system counts how many records are missing each field. | `missing_field_summary()` |
| AC5 | The system calculates the overall data completeness percentage. | `completeness_percentage()` |
| AC6 | A missing data report is produced (including optional `area_sqm`/`floor_area` audit counts when present). | `generate_missing_data_report()` |

## Related Files
- Input Source: `Data/properties.csv` (shared with Data Collection & Property Management)
- Implementation: `src/data_processing/us3_missing_data_identification.py`
- Tests: `tests/269045311/user_stories/test_us3_missing_data.py`
