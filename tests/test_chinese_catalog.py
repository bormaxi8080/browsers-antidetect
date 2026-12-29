import unittest

from scripts import portal


class ChineseCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {r["id"]: r for r in portal.dataset()["records"]}

    def test_browser_editions_have_distinct_local_artwork(self):
        ids = ("lenovo-browser", "huawei-browser", "qq-browser", "quark-browser",
               "mi-browser", "360-extreme-browser", "360-secure-browser")
        self.assertEqual(len({self.rows[k]["icon"]["src"] for k in ids}), len(ids))
        for key in ids:
            self.assertEqual(self.rows[key]["details"]["countryCode"], "cn")
        self.assertIsNone(self.rows["quark-browser"]["engine"])
        self.assertIsNone(self.rows["360-secure-browser"]["engine"])
        self.assertEqual(self.rows["lenovo-browser"]["details"]["variants"][0]["engine"], "Chromium")
        self.assertTrue(all(v["engine"] is None for v in self.rows["qq-browser"]["details"]["variants"]))
