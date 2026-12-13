# User Story 5: Data Format Standardisation

## Story
**As a** data processing team member,
**I want** property data from different sources to follow one consistent format,
**so that** records can be compared, merged, and analysed reliably.

## Acceptance Criteria
| # | Criterion | Implemented by |
|---|-----------|----------------|
| AC1 | Property IDs are upper-case with spaces replaced by underscores (`prop 1001` → `PROP_1001`). | `standardise_property_id()` |
| AC2 | Property types are lower-case and synonyms are mapped to one standard name (`Flat`/`apt` → `apartment`, `En-Suite` → `ensuite`, `Semi Detached` → `semi-detached`). | `standardise_property_type()` |
| AC3 | Locations use Title Case with single spaces and UK postcode districts in upper case (`leicester le1` → `Leicester LE1`). | `standardise_location()` |
| AC4 | Prices are floats rounded to 2 decimal places; currency symbols, separators, and `k`/`m` suffixes are understood (`£320,000`, `450k`, `1.2m`). | `standardise_price()` |
| AC5 | Bedrooms are integers and bathrooms are floats; text such as `2 bed` or `two` is understood. | `standardise_room_count()` |
| AC6 | Listing URLs have a scheme (`https://` added if missing), lower-case host, no fragment, and no trailing slash. | `standardise_url()` |
| AC7 | Optional dates are converted to ISO `YYYY-MM-DD` from common UK/ISO formats. | `standardise_date()` |
| AC8 | Whole records and datasets can be standardised without modifying the original data; values that cannot be standardised are kept as-is and reported. | `standardise_record()`, `standardise_records()`, `generate_standardisation_report()` |

## Related Files
- Implementation: `src/user_stories/us5_data_format_standardisation.py`
- Tests: `tests/user_stories/test_us5_standardisation.py`
