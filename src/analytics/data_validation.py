
"""
Shared data validation for property analytics.

Invalid prices and listing types prevent a record from being used.
Invalid floor areas are reported separately because they only affect
analytics that require floor-area measurements.
"""

import math


VALID_LISTING_TYPES = {"Sale", "Rental"}


def _positive_number_status(value):
    """Return valid, missing, invalid, or non_positive."""
    if value is None or (isinstance(value, str) and not value.strip()):
        return "missing"

    if isinstance(value, bool):
        return "invalid"

    try:
        number = float(value)
    except (TypeError, ValueError):
        return "invalid"

    if not math.isfinite(number):
        return "invalid"

    if number <= 0:
        return "non_positive"

    return "valid"


def validate_property_record(property_record):
    """Validate an individual property record."""

    if not isinstance(property_record, dict):
        return {
            "is_valid": False,
            "reasons": ["Invalid property record"],
            "area_issues": [],
            "price_valid": False,
            "listing_type_valid": False,
            "area_valid": False,
        }

    reasons = []
    area_issues = []

    price_status = _positive_number_status(
        property_record.get("price")
    )

    if price_status == "missing":
        reasons.append("Missing price")
    elif price_status == "invalid":
        reasons.append("Invalid price")
    elif price_status == "non_positive":
        reasons.append("Zero or negative price")

    listing_type = property_record.get("listing_type")
    listing_type_valid = (
        isinstance(listing_type, str)
        and listing_type.strip() in VALID_LISTING_TYPES
    )

    if not listing_type_valid:
        reasons.append("Invalid listing type")

    area_status = _positive_number_status(
        property_record.get("area_sqm")
    )

    if area_status == "missing":
        area_issues.append("Missing floor area")
    elif area_status == "invalid":
        area_issues.append("Invalid floor area")
    elif area_status == "non_positive":
        area_issues.append("Zero or negative floor area")

    return {
        "is_valid": price_status == "valid" and listing_type_valid,
        "reasons": reasons,
        "area_issues": area_issues,
        "price_valid": price_status == "valid",
        "listing_type_valid": listing_type_valid,
        "area_valid": area_status == "valid",
    }


def validate_property_records(properties):
    """Validate a collection of property records."""

    valid_records = []
    rejected_records = []

    summary = {
        "total_records": 0,
        "valid_records": 0,
        "rejected_records": 0,
        "rejection_reasons": {
            "Missing price": 0,
            "Invalid price": 0,
            "Zero or negative price": 0,
            "Invalid listing type": 0,
            "Invalid property record": 0,
        },
        "area_issues": {
            "Missing floor area": 0,
            "Invalid floor area": 0,
            "Zero or negative floor area": 0,
        },
    }

    if not isinstance(properties, list):
        properties = []

    summary["total_records"] = len(properties)

    for property_record in properties:
        result = validate_property_record(property_record)

        for reason in result["reasons"]:
            if reason in summary["rejection_reasons"]:
                summary["rejection_reasons"][reason] += 1

        for issue in result["area_issues"]:
            summary["area_issues"][issue] += 1

        if result["is_valid"]:
            valid_records.append(property_record)
        else:
            rejected_records.append({
                "property": property_record,
                "reasons": result["reasons"],
                "area_issues": result["area_issues"],
            })

    summary["valid_records"] = len(valid_records)
    summary["rejected_records"] = len(rejected_records)

    return {
        "valid_records": valid_records,
        "rejected_records": rejected_records,
        "summary": summary,
    }


def display_validation_summary(summary):
    """Display a readable validation summary."""

    print("\n" + "=" * 55)
    print("           ANALYTICS DATA VALIDATION SUMMARY")
    print("=" * 55)

    print(f"Total records:       {summary['total_records']}")
    print(f"Valid records:       {summary['valid_records']}")
    print(f"Rejected records:    {summary['rejected_records']}")

    print("\nRejection reasons:")
    for reason, count in summary["rejection_reasons"].items():
        if count > 0:
            print(f"- {reason}: {count}")

    print("\nFloor-area data issues:")
    for issue, count in summary["area_issues"].items():
        if count > 0:
            print(f"- {issue}: {count}")

    print("=" * 55)
