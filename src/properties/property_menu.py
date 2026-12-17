"""Menu screens for the nine Properties user stories (Member 4), used by main.py."""

from src.properties import Property_manager as pm


def show(records):
    """Print records as a table."""
    if not records:
        print("No matching properties found.")
        return
    print(f"\n{'ID':<22} {'Type':<14} {'Location':<32} {'Price':>12} {'Beds':>5} {'Baths':>5}")
    print("-" * 95)
    for r in records:
        print(f"{r['property_id']:<22} {r['property_type']:<14} {r['location']:<32} "
              f"{r['price']:>12} {r['bedrooms']:>5} {r['bathrooms']:>5}")
    print(f"{len(records)} record(s)")


def ask_limit(label):
    """Read an optional price limit. Blank means no limit."""
    text = input(label).strip()
    if not text:
        return None
    number = pm.parse_number(text)
    if number is None:
        raise ValueError(f"'{text}' is not a number")
    return number


def handle_register():
    """US-4.1 Register a property."""
    record = {field: input(f"  {field}: ") for field in pm.FIELDS}
    print(pm.register_property_with_message(record))


def handle_retrieve():
    """US-4.2 View a property."""
    record = pm.get_property(input("  Property ID: "))
    if record is None:
        print("Property not found.")
        return
    for field in pm.FIELDS:
        print(f"  {field:<14}: {record[field]}")


def handle_update():
    """US-4.3 Update a property."""
    property_id = input("  Property ID: ")
    record = pm.get_property(property_id)
    if record is None:
        print("Property not found.")
        return
    print("  Press Enter to keep the current value.")
    changes = {}
    for field in pm.FIELDS[1:]:
        value = input(f"  {field} [{record[field]}]: ").strip()
        if value:
            changes[field] = value
    if not changes:
        print("Nothing changed.")
    elif pm.update_property(property_id, changes):
        print("Property updated.")
    else:
        print("Property not updated: " + "; ".join(pm.validate_property({**record, **changes})))


def handle_delete():
    """US-4.4 Delete a property, after confirmation."""
    property_id = input("  Property ID: ")
    record = pm.get_property(property_id)
    if record is None:
        print("Property not found.")
        return
    show([record])
    if input("  Delete this property? (y/n): ").strip().lower() == "y":
        pm.delete_property(property_id)
        print("Property deleted.")
    else:
        print("Nothing deleted.")


def handle_search():
    """US-4.5 Search by keyword."""
    show(pm.search_properties(input("  Keyword (ID, type or location): ")))


def handle_filter_location():
    """US-4.6 Filter by location."""
    show(pm.filter_by_location(input("  Location: ")))


def handle_filter_price():
    """US-4.7 Filter by price."""
    try:
        show(pm.filter_by_price(ask_limit("  Minimum price [none]: "),
                                ask_limit("  Maximum price [none]: ")))
    except ValueError as error:
        print(f"Invalid price range: {error}")


def handle_filter_type():
    """US-4.8 Filter by property type."""
    show(pm.filter_by_type(input("  Property type: ")))


def handle_sort_compare():
    """US-4.9 Sort all properties, or compare two of them."""
    if input("  1 = sort, 2 = compare: ").strip() == "2":
        result = pm.compare_properties(input("  First ID: "), input("  Second ID: "))
        if result is None:
            print("Both property IDs must exist.")
            return
        show([result["first"], result["second"]])
        print("  Different fields: " + (", ".join(result["differences"]) or "none"))
        print(f"  Cheaper property: {result['cheaper']}")
        return
    field = input(f"  Sort by ({', '.join(pm.FIELDS)}) [price]: ").strip() or "price"
    descending = input("  Highest first? (y/n) [n]: ").strip().lower() == "y"
    try:
        show(pm.sort_properties(field, descending))
    except ValueError as error:
        print(f"Invalid sort field: {error}")


PROPERTY_MENU = """
  [4] MANAGE PROPERTIES (US-4.1 TO US-4.9)
  ----------------------------------------------------------
  17. Register a Property               (US-4.1)
  18. View a Property                   (US-4.2)
  19. Update a Property                 (US-4.3)
  20. Delete a Property                 (US-4.4)
  21. Search Properties                 (US-4.5: keyword)
  22. Filter by Location                (US-4.6)
  23. Filter by Price                   (US-4.7: min and max)
  24. Filter by Property Type           (US-4.8)
  25. Sort or Compare Properties        (US-4.9)
"""

PROPERTY_HANDLERS = {
    "17": handle_register,
    "18": handle_retrieve,
    "19": handle_update,
    "20": handle_delete,
    "21": handle_search,
    "22": handle_filter_location,
    "23": handle_filter_price,
    "24": handle_filter_type,
    "25": handle_sort_compare,
}
