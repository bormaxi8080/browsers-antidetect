"""Validate product metadata independently of rendering."""

import unittest

from scripts.catalog import check_details, load_catalog


class DetailTests(unittest.TestCase):
    def test_platforms_are_bound_to_their_engines(self):
        _, records = load_catalog()
        variants = records["duckduckgo"]["details"]["variants"]
        self.assertEqual(next(v["engine"] for v in variants if "Android" in v["platforms"]), "Android WebView")
        self.assertFalse(any("Android" in v["platforms"] and v["engine"] == "WebKit" for v in variants))

    def test_missing_evidence_can_remain_unknown(self):
        check_details({"variants": [{"platforms": ["macOS"], "engine": None, "javascript": None}]}, "item")

    def test_reject_malformed_metadata(self):
        variant = {"platforms": ["Windows"], "engine": "Blink", "javascript": "V8"}
        for details in ({"model": "Maybe"}, {"channels": ["Stable", "Stable"]}, {"storage": "Local"},
                        {"variants": [variant, variant]}, {"variants": [variant | {"platforms": ["Desktop"]}]},
                        {"publisher": ""}, {"sources": ["file:///test"]}, {"releases": "https://user@example.org"},
                        {"unknown": "value"}):
            with self.subTest(details=details), self.assertRaises(ValueError):
                check_details(details, "item")

    def test_published_summaries_and_sources(self):
        from scripts.maintenance import citations

        _, records = load_catalog()
        sources = citations()
        for key, record in records.items():
            info = record["details"]
            self.assertTrue(info["summary"].strip(), key)
            if "variants" in info:
                self.assertTrue(info["sources"], key)
            for url in [*info.get("sources", []), info.get("releases")]:
                if url:
                    self.assertTrue(any(p.startswith("data/") for p in sources[url.split("#")[0]]), key)
