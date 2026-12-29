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

    def test_host_views_do_not_inherit_sdk_engines(self):
        for app in ("taobao", "alipay"):
            row = self.rows[app + "-in-app-browser"]
            self.assertEqual(row["icon"]["artwork"], "host")
            self.assertEqual(row["group"], "in-app-browsers")
            self.assertIsNone(row["engine"])
            self.assertTrue(all(v["engine"] is None for v in row["details"]["variants"]))
        self.assertIn("2015", self.rows["taobao-in-app-browser"]["details"]["implementation"])
        self.assertIn("10.1.68", self.rows["uc-kernel"]["details"]["summary"])
        self.assertIn("Chromium", self.rows["mpaas-kernel"]["engine"])

    def test_component_artwork_calls_out_provider_scope(self):
        for key in ("arkweb", "mpaas-kernel", "uc-kernel", "alipay-ampe", "taobao-windvane"):
            self.assertEqual(self.rows[key]["icon"]["artwork"], "provider")
            self.assertEqual(self.rows[key]["category"], "Engine documentation")
        self.assertNotIn("artwork", self.rows["tencent-x5"]["icon"])
