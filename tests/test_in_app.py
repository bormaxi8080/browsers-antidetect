import unittest

from scripts import catalog, portal


class InAppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.apps = {r["id"].removesuffix("-in-app-browser"): r for r in portal.dataset()["records"]
                    if r["group"] == "in-app-browsers"}

    def test_host_sources_and_marks(self):
        self.assertTrue({"facebook", "instagram", "x"} <= self.apps.keys())
        for app in self.apps.values():
            self.assertEqual(app["icon"]["artwork"], "host")
            self.assertIn(app["website"], app["details"]["sources"])
            self.assertIn("implementation", app["details"])
            self.assertTrue(app["details"]["hostApp"])
        self.assertEqual(self.apps["facebook"]["details"]["variants"][0]["engine"], "Chromium")
        self.assertIsNone(self.apps["x"]["engine"])

    def test_partial_implementation_is_invalid(self):
        details = self.apps["instagram"]["details"]
        for field in ("sources", "variants", "hostApp", "implementation"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                catalog.check_details({k: v for k, v in details.items() if k != field}, "in-app")

    def test_first_group_and_source_boundaries(self):
        self.assertTrue({"tiktok", "telegram", "wechat", "vk"} <= self.apps.keys())
        tg = self.apps["telegram"]["details"]
        self.assertIn("unresolved", tg["linkHistory"])
        self.assertTrue(any("BrowserHistory.java" in url for url in tg["sources"]))
        self.assertIn("30 days", self.apps["instagram"]["details"]["linkHistory"])
        self.assertIn("MicroMessenger", self.apps["wechat"]["details"]["userAgent"])
        self.assertIsNone(self.apps["vk"]["engine"])
        self.assertEqual(self.apps["vk"]["details"]["variants"][0]["platforms"], ["Android"])

    def test_dated_social_app_observations(self):
        for host in ("linkedin", "messenger"):
            app = self.apps[host]
            self.assertIn("16 January 2024", app["details"]["implementation"])
            self.assertIsNone(app["engine"])
        self.assertIn("SFSafariViewController", self.apps["reddit"]["details"]["implementation"])
        self.assertEqual(self.apps["snapchat"]["details"]["variants"][0]["platforms"], ["iOS"])

    def test_two_line_contexts_share_only_the_host_identity(self):
        line, liff = self.apps["line"], self.apps["liff"]
        self.assertEqual([r["details"]["hostApp"] for r in (line, liff)], ["LINE", "LINE"])
        self.assertNotEqual(line["website"], liff["website"])
        self.assertIsNone(line["engine"])
        self.assertEqual({v["engine"] for v in liff["details"]["variants"]}, {"Android WebView", "WebKit"})
        logos = catalog.read_yaml("data/icons.yaml")["logos"]
        self.assertEqual(logos[line["id"]]["sha256"], logos[liff["id"]]["sha256"])
        self.assertIn("KAKAOTALK", self.apps["kakaotalk"]["details"]["userAgent"])
        self.assertIn("OpenURLType", self.apps["viber"]["details"]["externalBrowser"])

    def test_google_apps_keep_platform_evidence_separate(self):
        search, mail = (self.apps[k]["details"] for k in ("google", "gmail"))
        self.assertEqual([v["platforms"] for v in search["variants"]], [["Android"], ["iOS"]])
        self.assertEqual([v["platforms"] for v in mail["variants"]], [["Android"]])
        self.assertIn("Open web links in Gmail", mail["externalBrowser"])
        self.assertNotEqual(search["hostApp"], mail["hostApp"])
        self.assertTrue(all(v["engine"] is None for d in (search, mail) for v in d["variants"]))

    def test_third_group_evidence_scope(self):
        discord, slack, bluesky = (self.apps[k]["details"] for k in ("discord", "slack", "bluesky"))
        self.assertEqual([v["platforms"] for v in discord["variants"]], [["Android"]])
        self.assertEqual([v["platforms"] for v in slack["variants"]], [["iOS"]])
        self.assertIn("22.05.20", slack["implementation"])
        self.assertIn("6 April 2026", discord["implementation"])
        self.assertIn("openBrowserAsync", bluesky["implementation"])
        self.assertRegex(bluesky["sources"][0], r"/blob/[0-9a-f]{40}/src/lib/hooks/useOpenLink.ts$")
        self.assertIn("openInAppBrowser=0", self.apps["line"]["details"]["externalBrowser"])
        self.assertNotIn("openInAppBrowser=0", self.apps["liff"]["details"]["externalBrowser"])
