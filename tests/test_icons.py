"""Icon references are local, verified and independent of display order."""
import copy
import unittest

from scripts import catalog, icons, portal


class IconTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = portal.dataset()["records"]
        cls.registry = catalog.read_yaml("data/icons.yaml")

    def test_consistent_paths_and_symbols(self):
        for row in self.rows:
            icon = row["icon"]
            self.assertTrue(icon["symbol"])
            if row["id"] in self.registry["logos"]:
                self.assertTrue(icon["src"].startswith(f'assets/marks/{row["group"]}/{row["id"]}.'))
            else:
                self.assertNotIn("src", icon)

    def test_invalid_registrations(self):
        for data in [{"format": "../png"}, {"source": "javascript:void(0)"},
                     {"sha256": "0" * 64}, {"plate": "red"}]:
            registry = copy.deepcopy(self.registry)
            registry["logos"]["brave"].update(data)
            with self.subTest(data=data), self.assertRaises(ValueError):
                icons.assign(self.rows, registry)

    def test_unknown_id_or_symbol(self):
        registry = copy.deepcopy(self.registry)
        registry["topics"]["no-such-id"] = "cloud"
        with self.assertRaisesRegex(ValueError, "Unknown catalog"):
            icons.assign(self.rows, registry)
        registry["topics"] = {}
        registry["defaults"]["browsers"] = "missing-symbol"
        with self.assertRaisesRegex(ValueError, "Unknown pictogram"):
            icons.assign(self.rows, registry)

    def test_browser_groups_have_product_artwork(self):
        for row in self.rows:
            if row["group"] in {"browsers", "antidetect", "cloud-browsers"}:
                self.assertIn("src", row["icon"], row["id"])

    def test_no_active_content_in_sourced_vectors(self):
        for fragment in ['<script/>', '<path onclick="bad"/>', '<image href="x"/>',
                         '<style>@import "bad"</style>', '<path fill="url(https://example.org/a)"/>']:
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">{fragment}</svg>'
            with self.subTest(fragment=fragment), self.assertRaises(ValueError):
                icons.check_svg(svg.encode(), "test")

    def test_reference_topics_are_stable_across_builds(self):
        icons_by_id = {row["id"]: row["icon"] for row in self.rows}
        self.assertEqual(icons_by_id["firefox-release-calendar"], {"symbol": "calendar"})
        self.assertEqual(icons_by_id["webdriver-bidi"], {"symbol": "arrow-left-right"})
        self.assertTrue(all("src" not in r["icon"] for r in self.rows if r["group"] == "publications"))
        self.assertNotEqual(icons_by_id["arc"]["src"], icons_by_id["dia"]["src"])
