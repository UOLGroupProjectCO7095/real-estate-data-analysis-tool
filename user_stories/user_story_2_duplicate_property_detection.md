# User Story 2: Duplicate Property Detection

## Story
**As a** data processing team member,
**I want** the system to detect duplicate property listings collected from different sources,
**so that** each property is counted only once in the analysis.

## Acceptance Criteria
| # | Criterion | Implemented by |
|---|-----------|----------------|
| AC1 | The system detects **exact duplicates** — records whose fields are identical after trimming and lower-casing. | `is_exact_duplicate()` |
| AC2 | The system detects records that share the same **property ID**. | `is_id_duplicate()` |
| AC3 | The system detects records that point to the same **listing URL**, ignoring case, scheme, `www.`, trailing slashes, query strings, and fragments. | `normalise_url()`, `is_url_duplicate()` |
| AC4 | The system detects **attribute duplicates** — same type (including synonyms such as `Flat` vs `apartment`), location, price (including currency/rent suffixes), bedrooms, and bathrooms. | `is_attribute_duplicate()` |
| AC5 | All duplicate pairs are listed with the reason they matched (`exact`, `property_id`, `url+attributes`, `attributes`). | `find_duplicates()` |
| AC6 | Duplicates can be removed, keeping the first occurrence, and the removed records are returned for auditing. | `remove_duplicates()` |
| AC7 | A duplicate detection report is produced. | `generate_duplicate_report()` |

## Related Files
- Input Source: `Data/properties.csv` (shared with Data Collection & Property Management)
- Implementation: `src/data_processing/us2_duplicate_property_detection.py`
- Tests: `tests/269045311/user_stories/test_us2_duplicates.py`
