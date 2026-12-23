
"""Property price comparison for selected property records."""

from src.analytics.average_price import (
    PROCESSED_PROPERTIES_FILE,
    LISTING_TYPES,
    load_processed_properties,
    _parse_valid_price,
)


def validate_property_selection(properties, selected_property_ids):
    """Identify problems with the user's property selection."""

    warnings = []

    selected_ids = {
        str(property_id).strip()
        for property_id in selected_property_ids
        if property_id is not None and str(property_id).strip()
    }

    available_properties = {
        str(record.get("property_id") or "").strip(): record
        for record in properties
        if isinstance(record, dict)
        and str(record.get("property_id") or "").strip()
    }

    unknown_ids = selected_ids - set(available_properties)

    if unknown_ids:
        warnings.append(
            "Property IDs not found: " + ", ".join(sorted(unknown_ids))
        )

    valid_properties = []

    for property_id in selected_ids & set(available_properties):
        record = available_properties[property_id]

        listing_type = str(
            record.get("listing_type") or ""
        ).strip().casefold()

        matching_type = next(
            (
                item for item in LISTING_TYPES
                if item.casefold() == listing_type
            ),
            None,
        )

        price = _parse_valid_price(record.get("price"))

        if matching_type is None:
            warnings.append(
                f"{property_id}: unsupported or missing listing type."
            )
            continue

        if price is None:
            warnings.append(
                f"{property_id}: missing or invalid property price."
            )
            continue

        valid_properties.append({
            "property_id": property_id,
            "listing_type": matching_type,
        })

    if len(valid_properties) < 2:
        warnings.append(
            "At least two valid properties are required for comparison."
        )

    listing_types = {
        record["listing_type"] for record in valid_properties
    }

    if len(listing_types) > 1:
        warnings.append(
            "Sale and Rental properties cannot be compared together."
        )

    return warnings


def compare_property_prices(properties, selected_property_ids):
    """Compare prices of two or more selected properties.

    Only valid properties belonging to the same listing type can be
    compared. Sale prices and weekly rental prices are never mixed.
    """

    selected_ids = {
        str(property_id).strip()
        for property_id in selected_property_ids
        if property_id is not None and str(property_id).strip()
    }

    selected_properties = []
    seen_ids = set()

    for property_record in properties:
        if not isinstance(property_record, dict):
            continue

        property_id = str(
            property_record.get("property_id") or ""
        ).strip()

        if property_id not in selected_ids or property_id in seen_ids:
            continue

        seen_ids.add(property_id)

        listing_type = str(
            property_record.get("listing_type") or ""
        ).strip().casefold()

        matching_type = next(
            (
                item for item in LISTING_TYPES
                if item.casefold() == listing_type
            ),
            None,
        )

        price = _parse_valid_price(property_record.get("price"))

        if matching_type is None or price is None:
            continue

        selected_properties.append({
            "property_id": property_id,
            "property_type": property_record.get("property_type", "Unknown"),
            "location": property_record.get("location", "Unknown"),
            "listing_type": matching_type,
            "price": price,
        })

    if len(selected_properties) < 2:
        return None

    listing_types = {
        property_record["listing_type"]
        for property_record in selected_properties
    }

    if len(listing_types) != 1:
        return None

    highest = max(selected_properties, key=lambda item: item["price"])
    lowest = min(selected_properties, key=lambda item: item["price"])

    return {
        "listing_type": selected_properties[0]["listing_type"],
        "properties": selected_properties,
        "highest": highest,
        "lowest": lowest,
        "difference": highest["price"] - lowest["price"],
    }


def display_property_comparison(result):
    """Display the comparison between selected properties."""

    if result is None:
        print(
            "Unable to compare properties. Select at least two valid "
            "properties of the same listing type."
        )
        return

    listing_type = result["listing_type"]

    print("\nProperty Price Comparison")
    print("=" * 50)
    print(f"Listing type: {listing_type}")
    print("-" * 50)

    for property_record in result["properties"]:
        print(
            f"{property_record['property_id']} | "
            f"{property_record['property_type']} | "
            f"{property_record['location']} | "
            f"£{property_record['price']:,.2f}"
        )

    print("-" * 50)

    highest = result["highest"]
    lowest = result["lowest"]

    print(
        f"Highest-priced property: {highest['property_id']} "
        f"(£{highest['price']:,.2f})"
    )
    print(
        f"Lowest-priced property: {lowest['property_id']} "
        f"(£{lowest['price']:,.2f})"
    )
    print(f"Price difference: £{result['difference']:,.2f}")

    if listing_type == "Rental":
        print("Note: Rental prices represent weekly rent.")


def run_property_comparison(csv_path=PROCESSED_PROPERTIES_FILE):
    """Load properties, accept property IDs and compare their prices."""

    properties = load_processed_properties(csv_path)

    print("\nProperty Price Comparison")
    print("=" * 50)
    print("Available properties:")

    for property_record in properties:
        print(
            f"{property_record.get('property_id', 'Unknown')} | "
            f"{property_record.get('property_type', 'Unknown')} | "
            f"{property_record.get('location', 'Unknown')} | "
            f"{property_record.get('listing_type', 'Unknown')}"
        )

    selection = input(
        "\nEnter at least two property IDs separated by commas: "
    )

    selected_ids = [
        property_id.strip()
        for property_id in selection.split(",")
        if property_id.strip()
    ]

    warnings = validate_property_selection(properties, selected_ids)

    if warnings:
        print("\nSelection warnings:")
        for warning in warnings:
            print(f"- {warning}")
        print()

    result = compare_property_prices(properties, selected_ids)
    display_property_comparison(result)

    return result
