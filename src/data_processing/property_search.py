import random
from typing import Any, Dict, List

from .common import FieldParseError, InvalidRecordBatchError, parse_decimal_strict


class Property:
    def __init__(
        self,
        property_id: str,
        property_type: str,
        location: str,
        price: float,
        bedrooms: float,
        bathrooms: float,
        listing_url: str,
    ):
        self.property_id = property_id
        self.property_type = property_type
        self.location = location
        self.price = parse_decimal_strict(price, "price")
        self.bedrooms = parse_decimal_strict(bedrooms, "bedrooms")
        self.bathrooms = parse_decimal_strict(bathrooms, "bathrooms")
        self.listing_url = listing_url

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Property":
        if not isinstance(data, dict):
            raise InvalidRecordBatchError("Property.from_dict expects a dictionary")
        raw_price_str = (
            str(data.get("price", "0"))
            .replace(",", "")
            .replace("$", "")
            .replace("£", "")
            .strip()
        )
        if not raw_price_str:
            raise FieldParseError("price", data.get("price"), "empty price string")
        return cls(
            property_id=str(data.get("property_id", "")),
            property_type=str(data.get("property_type", "")).lower().strip(),
            location=str(data.get("location", "")).strip(),
            price=parse_decimal_strict(raw_price_str, "price"),
            bedrooms=parse_decimal_strict(data.get("bedrooms", 0), "bedrooms"),
            bathrooms=parse_decimal_strict(data.get("bathrooms", 0), "bathrooms"),
            listing_url=str(data.get("listing_url", "")).strip(),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "property_id": self.property_id,
            "property_type": self.property_type,
            "location": self.location,
            "price": self.price,
            "bedrooms": self.bedrooms,
            "bathrooms": self.bathrooms,
            "listing_url": self.listing_url,
        }

    def __repr__(self) -> str:
        return (
            f"Property(id='{self.property_id}', type='{self.property_type}', "
            f"price={self.price}, location='{self.location}')"
        )


def generate_mock_member4_properties(count: int = 5) -> List[Property]:
    """Build sample property entities for testing the external source merge option."""
    candidate_types = ["apartment", "villa", "duplex", "house", "ensuite"]
    sample_cities = ["London", "Manchester", "Leicester", "Cardiff", "Oxford"]
    portal_urls_by_city = {
        "London": "https://www.zoopla.co.uk/to-rent/property/london/",
        "Manchester": "https://www.zoopla.co.uk/to-rent/property/manchester/",
        "Leicester": "https://amberstudent.com/places/search/leicester-1811058253133",
        "Cardiff": "https://www.rightmove.co.uk/property-to-rent/Cardiff.html",
        "Oxford": "https://www.rightmove.co.uk/property-to-rent/Oxford.html",
    }

    generated_entities: List[Property] = []
    for _ in range(count):
        entity_id = f"MOCK_PROP_M4_{random.randint(10000, 99999)}"
        chosen_type = random.choice(candidate_types)
        chosen_city = random.choice(sample_cities)
        asking_price = (
            random.randint(120, 950) * 1000
            if chosen_type != "ensuite"
            else random.randint(100, 220)
        )
        bed_count = random.randint(1, 4)
        bath_count = max(1, bed_count - 1)
        portal_url = portal_urls_by_city.get(
            chosen_city,
            f"https://www.rightmove.co.uk/property-to-rent/{chosen_city}.html",
        )

        generated_entities.append(
            Property(
                property_id=entity_id,
                property_type=chosen_type,
                location=f"{chosen_city} High Street",
                price=asking_price,
                bedrooms=bed_count,
                bathrooms=bath_count,
                listing_url=portal_url,
            )
        )

    return generated_entities
