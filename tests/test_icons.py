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
