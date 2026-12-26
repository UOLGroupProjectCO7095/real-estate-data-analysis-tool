# ==============================================================================
# File: tests/test_data_collection.py
# Purpose: Verifies Member 1 data collection hooks, User Story 3 automated collection
#          (extraction, deduplication, reporting), and Member 2/4 schema compatibility.
# ==============================================================================

"""Unit tests for src.data_collection (User Stories 1 & 3)."""

# --- Imports ---
from pathlib import Path
import tempfile
import unittest

from src.data_collection import (
    collect_from_registered_sources,
    deduplicate_property_records,
    extract_property_records,
    fetch_raw_collected_data,
    format_collection_report,
    generate_mock_collected_properties,
    get_reliable_sources,
    run_automated_collection,
    seed_default_sources,
)
from src.data_sources import DataSourceManager
from src.file_storage import (
    PROPERTY_CSV_FIELDS,
    JsonSourceRepository,
    append_properties_csv,
)


# --- Data Collection & Cross-Member Integration Test Suite ---
class TestDataCollectionIntegration(unittest.TestCase):
    # Set up a temporary directory and isolated DataSourceManager per test.
    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.tmp = Path(self._tmpdir.name)
        self.manager = DataSourceManager(JsonSourceRepository(self.tmp / "data_sources.json"))

    # Verify only active, reliable CSV sources are collected and saved to properties.csv.
    def test_collect_from_reliable_csv_sources_and_persist(self) -> None:
        reliable_csv = self.tmp / "reliable_feed.csv"
        unreliable_csv = self.tmp / "unreliable_feed.csv"
        inactive_csv = self.tmp / "inactive_feed.csv"
        target_csv = self.tmp / "properties.csv"

        append_properties_csv(
            [
                {
                    "property_id": "PROP2001",
                    "property_type": "ensuite",
                    "location": "Leicester LE1",
                    "price": "120",
                    "bedrooms": "1",
                    "bathrooms": "1",
                    "listing_url": "https://amberstudent.com/places/dover-street-apartments-leicester-2106166153995",
                }
            ],
            reliable_csv,
        )
        append_properties_csv(
            [
                {
                    "property_id": "PROP_BAD",
                    "property_type": "house",
                    "location": "Nowhere",
                    "price": "10",
                    "bedrooms": "1",
                    "bathrooms": "1",
                    "listing_url": "https://bad.example.com",
                }
            ],
            unreliable_csv,
        )
        append_properties_csv(
            [
                {
                    "property_id": "PROP_INACTIVE",
                    "property_type": "studio",
                    "location": "Leeds",
                    "price": "140",
                    "bedrooms": "1",
                    "bathrooms": "1",
                    "listing_url": "https://inactive.example.com",
                }
            ],
            inactive_csv,
        )

        self.manager.add_source(
            name="Reliable CSV",
            source_type="csv_feed",
            location=str(reliable_csv),
            reliability_score=0.9,
            is_active=True,
        )
        self.manager.add_source(
            name="Unreliable CSV",
            source_type="csv_feed",
            location=str(unreliable_csv),
            reliability_score=0.2,
            is_active=True,
        )
        self.manager.add_source(
            name="Inactive CSV",
            source_type="csv_feed",
            location=str(inactive_csv),
            reliability_score=0.95,
            is_active=False,
        )

        reliable = get_reliable_sources(manager=self.manager, min_reliability=0.5)
        self.assertEqual([s.name for s in reliable], ["Reliable CSV"])

        collected = collect_from_registered_sources(
            manager=self.manager,
            min_reliability=0.5,
            persist_to_properties_csv=True,
            target_csv_path=target_csv,
        )
        self.assertEqual(len(collected), 1)
        self.assertEqual(collected[0]["property_id"], "PROP2001")
        self.assertEqual(tuple(collected[0].keys()), PROPERTY_CSV_FIELDS)

        raw = fetch_raw_collected_data(csv_path=target_csv)
        self.assertEqual(len(raw), 1)
        self.assertEqual(raw[0]["property_id"], "PROP2001")

    # Verify mock batches match Member 2/4's 7-column schema and use registered URLs.
    def test_generate_mock_collected_properties_matches_member2_schema(self) -> None:
        self.manager.add_source(
            name="AmberStudent",
            source_type="web_scraper",
            location="https://amberstudent.com/places/search/leicester-1811058253133",
            reliability_score=0.95,
        )
        mock_batch = generate_mock_collected_properties(count=3, manager=self.manager)
        self.assertEqual(len(mock_batch), 3)
        for item in mock_batch:
            self.assertEqual(tuple(item.keys()), PROPERTY_CSV_FIELDS)
            self.assertEqual(
                item["listing_url"],
                "https://amberstudent.com/places/search/leicester-1811058253133",
            )

    # Acceptance Criterion 2: Verify automatic extraction from JSON API, HTML JSON-LD, and CSV payloads.
    def test_extract_property_records_from_json_html_and_csv(self) -> None:
        json_payload = """
        {
          "properties": [
            {
              "id": "API_101",
              "type": "apartment",
              "address": {"streetAddress": "10 High St", "addressLocality": "London"},
              "asking_price": "£450,000",
              "beds": 2,
              "baths": 1,
              "url": "https://api.example.com/101"
            }
          ]
        }
        """
        api_records = extract_property_records(json_payload)
        self.assertEqual(len(api_records), 1)
        self.assertEqual(api_records[0]["property_id"], "API_101")
        self.assertEqual(api_records[0]["location"], "10 High St, London")
        self.assertEqual(api_records[0]["price"], "450000")

        html_payload = """
        <html>
          <script type="application/ld+json">
            [{"property_id": "HTML_201", "property_type": "studio", "location": "Leicester LE1",
              "price": "135", "bedrooms": "1", "bathrooms": "1",
              "listing_url": "https://amberstudent.com/places/201"}]
          </script>
          <div data-property-id="HTML_202" data-property-type="ensuite"
               data-location="Leeds LS6" data-price="140" data-bedrooms="1"
               data-bathrooms="1" data-listing-url="https://amberstudent.com/places/202"></div>
        </html>
        """
        html_records = extract_property_records(html_payload)
        self.assertEqual([r["property_id"] for r in html_records], ["HTML_201", "HTML_202"])

    # Acceptance Criterion 3: Verify duplicate prevention by property_id and explicit listing_url.
    def test_deduplicate_property_records_avoids_duplicates(self) -> None:
        existing = [
            {
                "property_id": "PROP100",
                "property_type": "house",
                "location": "Manchester",
                "price": "300000",
                "bedrooms": "3",
                "bathrooms": "2",
                "listing_url": "https://example.com/prop100",
            }
        ]
        incoming = [
            # Duplicate by ID
            {
                "property_id": "prop100",
                "property_type": "house",
                "location": "Manchester",
                "price": "300000",
                "bedrooms": "3",
                "bathrooms": "2",
                "listing_url": "https://other.example.com/prop100",
            },
            # Duplicate by explicit URL
            {
                "property_id": "PROP_NEW_ID",
                "property_type": "house",
                "location": "Manchester",
                "price": "300000",
                "bedrooms": "3",
                "bathrooms": "2",
                "listing_url": "https://example.com/prop100",
            },
            # Unique property
            {
                "property_id": "PROP101",
                "property_type": "flat",
                "location": "Bristol",
                "price": "220000",
                "bedrooms": "2",
                "bathrooms": "1",
                "listing_url": "https://example.com/prop101",
            },
        ]
        unique, skipped = deduplicate_property_records(incoming, existing_records=existing)
        self.assertEqual(skipped, 2)
        self.assertEqual([r["property_id"] for r in unique], ["PROP101"])

    # Acceptance Criteria 1-4: Collect across configured sources, deduplicate across runs, and report.
    def test_run_automated_collection_multi_source_dedup_and_report(self) -> None:
        feed_csv = self.tmp / "feed.csv"
        target_csv = self.tmp / "Data" / "properties.csv"

        append_properties_csv(
            [
                {
                    "property_id": "PROP3001",
                    "property_type": "apartment",
                    "location": "London E1",
                    "price": "410000",
                    "bedrooms": "2",
                    "bathrooms": "1",
                    "listing_url": "https://csv.example.com/3001",
                },
                {
                    "property_id": "PROP3002",
                    "property_type": "studio",
                    "location": "Leicester LE1",
                    "price": "125",
                    "bedrooms": "1",
                    "bathrooms": "1",
                    "listing_url": "https://csv.example.com/3002",
                },
            ],
            feed_csv,
        )

        # Source 1: Local CSV feed
        self.manager.add_source(
            name="Partner CSV Feed",
            source_type="csv_feed",
            location=str(feed_csv),
            reliability_score=0.95,
        )
        # Source 2: API endpoint with one duplicate (PROP3002) and one new record (PROP3003)
        self.manager.add_source(
            name="Metro API",
            source_type="api",
            location="https://api.metro.example.com/listings",
            reliability_score=0.9,
        )
        # Source 3: Unreliable source (should be skipped in report)
        self.manager.add_source(
            name="Low Trust Scraper",
            source_type="web_scraper",
            location="https://lowtrust.example.com",
            reliability_score=0.2,
        )
        # Source 4: Failing source (error should be captured in report without aborting run)
        self.manager.add_source(
            name="Broken MLS",
            source_type="mls",
            location="https://broken.mls.example.com",
            reliability_score=0.85,
        )

        def fake_fetch(source):
            if source.name == "Metro API":
                return {
                    "results": [
                        {
                            "id": "PROP3002",
                            "type": "studio",
                            "location": "Leicester LE1",
                            "price": "125",
                            "bedrooms": 1,
                            "bathrooms": 1,
                            "url": "https://csv.example.com/3002",
                        },
                        {
                            "id": "PROP3003",
                            "type": "house",
                            "location": "Manchester M1",
                            "price": "350000",
                            "bedrooms": 3,
                            "bathrooms": 2,
                            "url": "https://api.metro.example.com/3003",
                        },
                    ]
                }
            raise OSError("Simulated connection timeout")

        # First run: collects 3 unique records (skips 1 duplicate across CSV + API)
        result = run_automated_collection(
            manager=self.manager,
            min_reliability=0.5,
            target_csv_path=target_csv,
            fetch_fn=lambda src: (
                fake_fetch(src)
                if src.source_type.value != "csv_feed"
                else feed_csv.read_text(encoding="utf-8")
            ),
        )
        self.assertEqual(result.sources_evaluated, 4)
        self.assertEqual(result.sources_processed, 3)
        self.assertEqual(result.sources_succeeded, 2)
        self.assertEqual(result.sources_failed, 1)
        self.assertEqual(result.total_extracted, 4)
        self.assertEqual(result.duplicates_skipped, 1)
        self.assertEqual(result.new_records_collected, 3)
        self.assertEqual(result.records_persisted, 3)

        report = format_collection_report(result)
        self.assertIn("AUTOMATED PROPERTY COLLECTION REPORT", report)
        self.assertIn("Partner CSV Feed", report)
        self.assertIn("Metro API", report)
        self.assertIn("[SKIPPED] Low Trust Scraper", report)
        self.assertIn("[ERROR]   Broken MLS", report)

        # Second run: all 3 records already exist in target_csv, so 0 new records persisted
        second_run = run_automated_collection(
            manager=self.manager,
            min_reliability=0.5,
            target_csv_path=target_csv,
            fetch_fn=lambda src: (
                fake_fetch(src)
                if src.source_type.value != "csv_feed"
                else feed_csv.read_text(encoding="utf-8")
            ),
        )
        self.assertEqual(second_run.new_records_collected, 0)
        self.assertEqual(second_run.records_persisted, 0)
        self.assertEqual(second_run.duplicates_skipped, 4)

    # Verify automated extraction cleans shorthand prices (k/m/pw/pcm) via price_extractor.
    def test_extract_property_records_normalizes_shorthand_prices(self) -> None:
        payload = [
            {
                "id": "API_P1",
                "type": "house",
                "location": "Manchester",
                "asking_price": "£275k",
                "beds": 3,
                "baths": 2,
                "url": "https://example.com/api_p1",
            },
            {
                "id": "API_P2",
                "type": "studio",
                "location": "Leicester",
                "description": "Modern room from £140 pw all inclusive",
                "beds": 1,
                "baths": 1,
                "url": "https://example.com/api_p2",
            },
        ]
        extracted = extract_property_records(payload)
        self.assertEqual(extracted[0]["price"], "275000")
        self.assertEqual(extracted[1]["price"], "140")

    # Verify automated extraction resolves split location components and postcodes cleanly.
    def test_extract_property_records_normalizes_location_details(self) -> None:
        payload = [
            {
                "id": "API_L1",
                "type": "apartment",
                "area": "Edgbaston",
                "city": "B'ham",
                "postcode": "b15 2tt",
                "price": "225000",
                "beds": 2,
                "baths": 1,
                "url": "https://example.com/api_l1",
            },
            {
                "id": "API_L2",
                "type": "house",
                "location": "",
                "description": "Victorian terrace in Headingley, Leeds LS6 3AA",
                "price": "390000",
                "beds": 3,
                "baths": 2,
                "url": "https://example.com/api_l2",
            },
        ]
        extracted = extract_property_records(payload)
        self.assertEqual(extracted[0]["location"], "Edgbaston, Birmingham B15 2TT")
        self.assertIn("Leeds", extracted[1]["location"])
        self.assertIn("LS6 3AA", extracted[1]["location"])

    # Verify automated extraction resolves bedrooms, bathrooms, and canonical property_type.
    def test_extract_property_records_normalizes_specifications(self) -> None:
        payload = [
            {
                "id": "API_S1",
                "type": "Semi Detached",
                "location": "Oxford OX1",
                "price": "410000",
                "beds": "3 beds",
                "baths": "1.5 baths",
                "url": "https://example.com/api_s1",
            },
            {
                "id": "API_S2",
                "location": "London NW1",
                "description": "Bright two bedroom studio flat with 1 bathroom",
                "price": "260000",
                "url": "https://example.com/api_s2",
            },
        ]
        extracted = extract_property_records(payload)
        self.assertEqual(extracted[0]["property_type"], "semi-detached")
        self.assertEqual(extracted[0]["bedrooms"], "3")
        self.assertEqual(extracted[0]["bathrooms"], "1.5")
        self.assertEqual(extracted[1]["property_type"], "studio")
        self.assertEqual(extracted[1]["bedrooms"], "2")
        self.assertEqual(extracted[1]["bathrooms"], "1")

    # Verify automated extraction, CSV sources, and mock generation handle area_sqm / floor_area.
    def test_extract_and_mock_preserve_area_sqm_and_floor_area(self) -> None:
        json_recs = extract_property_records(
            [
                {
                    "id": "API_A1",
                    "type": "apartment",
                    "location": "London E1",
                    "price": "450000",
                    "beds": 2,
                    "baths": 1,
                    "area_sqm": "72.5 sqm",
                    "url": "https://example.com/api_a1",
                }
            ]
        )
        self.assertEqual(json_recs[0]["area_sqm"], "72.5")
        self.assertEqual(json_recs[0]["floor_area"], "72.5")

        html_recs = extract_property_records(
            '<div data-property-id="HTML_A1" data-property-type="studio" '
            'data-location="Leeds LS1" data-price="145" data-bedrooms="1" '
            'data-bathrooms="1" data-area-sqm="24.0" data-floor-area="24.0" '
            'data-listing-url="https://example.com/html_a1"></div>'
        )
        self.assertEqual(html_recs[0]["area_sqm"], "24.0")
        self.assertEqual(html_recs[0]["floor_area"], "24.0")

        csv_text = (
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url,area_sqm,floor_area\n"
            "CSV_A1,house,Manchester,320000,3,2,https://example.com/csv_a1,110.0,110.0\n"
        )
        csv_recs = extract_property_records(csv_text)
        self.assertEqual(csv_recs[0]["area_sqm"], "110.0")
        self.assertEqual(csv_recs[0]["floor_area"], "110.0")

        mock_with_area = generate_mock_collected_properties(count=2, include_area_fields=True)
        for rec in mock_with_area:
            self.assertIn("area_sqm", rec)
            self.assertIn("floor_area", rec)
            self.assertGreater(float(rec["area_sqm"]), 0)

    # Verify JSON-LD @graph/ItemList, Next.js __NEXT_DATA__, microdata, local JSON, HTTP gzip, and seeding.
    def test_enhanced_html_local_json_http_gzip_and_seed_sources(self) -> None:
        import gzip
        from http.server import BaseHTTPRequestHandler, HTTPServer
        import threading

        # 1. HTML with JSON-LD @graph + ItemList + offers, __NEXT_DATA__, and microdata
        html_doc = """
        <html><head>
        <script type="application/ld+json">
        {
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "ItemList",
              "itemListElement": [
                {
                  "@type": "ListItem",
                  "item": {
                    "@type": "Apartment",
                    "name": "LD Flat 1",
                    "address": {"streetAddress": "5 King St", "addressLocality": "Manchester", "postalCode": "M2 4WU"},
                    "offers": {"price": "325000", "priceCurrency": "GBP", "url": "https://example.com/ld1"},
                    "numberOfBedrooms": 2,
                    "floorSize": {"value": 74}
                  }
                }
              ]
            }
          ]
        }
        </script>
        <script id="__NEXT_DATA__" type="application/json">
        {"props": {"pageProps": {"listings": [
          {"id": "NEXT_1", "property_type": "studio", "location": "Leeds LS2", "price": "155", "beds": 1, "baths": 1, "url": "https://example.com/next1"}
        ]}}}
        </script>
        </head><body>
        <div itemscope itemtype="https://schema.org/Residence">
          <span itemprop="name">MICRO_1</span>
          <span itemprop="streetAddress">12 High St, Bristol BS1</span>
          <meta itemprop="price" content="280000" />
          <a itemprop="url" href="https://example.com/micro1">View</a>
        </div>
        </body></html>
        """
        parsed_html = extract_property_records(html_doc)
        ids = [r["property_id"] for r in parsed_html]
        self.assertIn("LD Flat 1", ids)
        self.assertIn("NEXT_1", ids)
        self.assertIn("MICRO_1", ids)
        ld_rec = next(r for r in parsed_html if r["property_id"] == "LD Flat 1")
        self.assertEqual(ld_rec["price"], "325000")
        self.assertEqual(ld_rec["area_sqm"], "74")
        self.assertEqual(ld_rec["floor_area"], "74")

        # 2. Local JSON source + seed_default_sources
        seed_dir = self.tmp / "seed_data"
        seed_dir.mkdir()
        (seed_dir / "sample_properties.csv").write_text(
            "property_id,property_type,location,price,bedrooms,bathrooms,listing_url\n"
            "SEED_CSV_1,house,York YO1,290000,3,2,https://example.com/seed_csv\n",
            encoding="utf-8",
        )
        (seed_dir / "student_accommodations.json").write_text(
            '[{"property_id":"SEED_JSON_1","property_type":"ensuite","location":"Leicester LE1","price":120,"bedrooms":1,"bathrooms":1,"listing_url":"https://example.com/seed_json"}]',
            encoding="utf-8",
        )
        seeded = seed_default_sources(self.manager, data_dir=seed_dir)
        self.assertEqual(len(seeded), 2)
        self.assertEqual(seed_default_sources(self.manager, data_dir=seed_dir), [])

        # 3. Live localhost HTTP server returning gzipped HTML JSON-LD
        gz_body = gzip.compress(html_doc.encode("utf-8"))

        class _Handler(BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Encoding", "gzip")
                self.send_header("Content-Length", str(len(gz_body)))
                self.end_headers()
                self.wfile.write(gz_body)

            def log_message(self, format: str, *args: object) -> None:
                return

        server = HTTPServer(("127.0.0.1", 0), _Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            port = server.server_address[1]
            self.manager.add_source(
                name="Localhost Gzip HTML",
                source_type="web_scraper",
                location=f"http://127.0.0.1:{port}/listings",
                reliability_score=0.95,
            )
            target_csv = self.tmp / "out_all.csv"
            res = run_automated_collection(
                manager=self.manager,
                target_csv_path=target_csv,
                persist_to_properties_csv=True,
            )
            self.assertEqual(res.sources_succeeded, 3)
            self.assertEqual(res.sources_failed, 0)
            self.assertEqual(res.new_records_collected, 5)
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
