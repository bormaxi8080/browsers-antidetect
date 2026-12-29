import unittest

from scripts import catalog, portal


class InAppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.apps = {r["details"]["hostApp"]: r for r in portal.dataset()["records"]
                    if r["group"] == "in-app-browsers"}

    def test_host_sources_and_marks(self):
        self.assertTrue({"Facebook", "Instagram", "X"} <= self.apps.keys())
        for app in self.apps.values():
            self.assertEqual(app["icon"]["artwork"], "host")
            self.assertIn(app["website"], app["details"]["sources"])
            self.assertIn("implementation", app["details"])
        self.assertEqual(self.apps["Facebook"]["details"]["variants"][0]["engine"], "Chromium")
        self.assertIsNone(self.apps["X"]["engine"])

    def test_partial_implementation_is_invalid(self):
        details = self.apps["Instagram"]["details"]
        for field in ("sources", "variants", "hostApp", "implementation"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                catalog.check_details({k: v for k, v in details.items() if k != field}, "in-app")

    def test_first_group_and_source_boundaries(self):
        self.assertTrue({"TikTok", "Telegram", "WeChat", "VK"} <= self.apps.keys())
        tg = self.apps["Telegram"]["details"]
        self.assertIn("unresolved", tg["linkHistory"])
        self.assertTrue(any("BrowserHistory.java" in url for url in tg["sources"]))
        self.assertIn("30 days", self.apps["Instagram"]["details"]["linkHistory"])
        self.assertIn("MicroMessenger", self.apps["WeChat"]["details"]["userAgent"])
        self.assertIsNone(self.apps["VK"]["engine"])
        self.assertEqual(self.apps["VK"]["details"]["variants"][0]["platforms"], ["Android"])

    def test_dated_social_app_observations(self):
        for host in ("LinkedIn", "Messenger"):
            app = self.apps[host]
            self.assertIn("16 January 2024", app["details"]["implementation"])
            self.assertIsNone(app["engine"])
        self.assertIn("SFSafariViewController", self.apps["Reddit"]["details"]["implementation"])
        self.assertEqual(self.apps["Snapchat"]["details"]["variants"][0]["platforms"], ["iOS"])
