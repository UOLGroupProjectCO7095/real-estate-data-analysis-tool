
from src.analytics.rental_yield import get_rental_yield_records


class TestRentalYieldBlackBox:

    def test_calculates_yield_for_matching_property(self):
        records = [
            {
                "property_id": "PROP001",
                "listing_type": "Sale",
                "price": "200000",
            },
            {
                "property_id": "PROP001",
                "listing_type": "Rental",
                "price": "100",
            },
        ]

        results = get_rental_yield_records(records)

        assert len(results) == 1
        assert results[0]["property_id"] == "PROP001"
        assert results[0]["gross_rental_yield"] == 2.6

    def test_does_not_match_different_property_ids(self):
        records = [
            {
                "property_id": "PROP001",
                "listing_type": "Sale",
                "price": "200000",
            },
            {
                "property_id": "PROP002",
                "listing_type": "Rental",
                "price": "100",
            },
        ]

        assert get_rental_yield_records(records) == []

    def test_excludes_property_without_rental_listing(self):
        records = [
            {
                "property_id": "PROP001",
                "listing_type": "Sale",
                "price": "200000",
            }
        ]

        assert get_rental_yield_records(records) == []

    def test_excludes_property_without_sale_listing(self):
        records = [
            {
                "property_id": "PROP001",
                "listing_type": "Rental",
                "price": "100",
            }
        ]

        assert get_rental_yield_records(records) == []

    def test_excludes_invalid_property_prices(self):
        records = [
            {
                "property_id": "PROP001",
                "listing_type": "Sale",
                "price": "invalid",
            },
            {
                "property_id": "PROP001",
                "listing_type": "Rental",
                "price": "100",
            },
        ]

        assert get_rental_yield_records(records) == []

    def test_excludes_records_without_property_id(self):
        records = [
            {
                "property_id": "",
                "listing_type": "Sale",
                "price": "200000",
            },
            {
                "property_id": "",
                "listing_type": "Rental",
                "price": "100",
            },
        ]

        assert get_rental_yield_records(records) == []
