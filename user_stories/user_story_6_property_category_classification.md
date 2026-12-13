# User Story 6: Property Category Classification

## Story
**As a** data processing team member,
**I want** each property to be classified into meaningful categories,
**so that** the analysis team can group, filter, and compare similar properties.

## Acceptance Criteria
| # | Criterion | Implemented by |
|---|-----------|----------------|
| AC1 | Each property is assigned a **category** from its type: `Residential`, `Student Accommodation`, `Commercial`, `Land`, or `Unclassified` for unknown types. | `classify_category()` |
| AC2 | Each property is assigned a **listing type**: `Rental` when price < £5,000 (weekly rent), otherwise `Sale`. | `classify_listing_type()` |
| AC3 | Each property is assigned a **price band**. Rentals: `Budget` (< £120 pw), `Mid-range` (£120–£180), `Premium` (> £180). Sales: `Budget` (< £200k), `Mid-range` (£200k–£500k), `Premium` (£500k–£1m), `Luxury` (≥ £1m). | `classify_price_band()` |
| AC4 | Each property is assigned a **size band** from bedrooms: `Studio/Single` (0–1), `Small` (2), `Medium` (3), `Large` (4+). | `classify_size_band()` |
| AC5 | Classification works on whole records and datasets; invalid/missing values result in `Unclassified` rather than an error, and original records are not modified. | `classify_property()`, `classify_records()` |
| AC6 | A summary of counts per category/listing type/price band/size band, and a report, are produced. | `category_summary()`, `generate_classification_report()` |

## Related Files
- Implementation: `src/user_stories/us6_property_category_classification.py`
- Tests: `tests/user_stories/test_us6_classification.py`
